[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')]
    [string]$ThreadId,

    [string]$SessionsDir = (Join-Path $env:USERPROFILE '.codex\sessions')
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $SessionsDir -PathType Container)) {
    throw "Sessions directory not found: $SessionsDir"
}

$matches = @(Get-ChildItem -LiteralPath $SessionsDir -Recurse -File -Filter "*-$ThreadId.jsonl")
if ($matches.Count -ne 1) {
    throw "Expected exactly one rollout for $ThreadId, found $($matches.Count)."
}

$sessionMeta = $null
$contexts = [System.Collections.Generic.List[object]]::new()
$stream = [IO.File]::Open($matches[0].FullName, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
$reader = [IO.StreamReader]::new($stream, [Text.UTF8Encoding]::new($false, $true), $true)

try {
    while (-not $reader.EndOfStream) {
        $line = $reader.ReadLine()
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        try { $entry = $line | ConvertFrom-Json -Depth 30 } catch { continue }
        if ($entry.type -eq 'session_meta') { $sessionMeta = $entry.payload }
        if ($entry.type -eq 'turn_context') { $contexts.Add($entry.payload) }
    }
}
finally {
    $reader.Dispose()
    $stream.Dispose()
}

if (-not $sessionMeta -or $contexts.Count -eq 0) {
    throw "Missing session_meta or turn_context for $ThreadId."
}

$models = @($contexts | ForEach-Object { $_.model } | Where-Object { $_ } | Sort-Object -Unique)
$efforts = @($contexts | ForEach-Object { $_.effort } | Where-Object { $_ } | Sort-Object -Unique)
if ($models.Count -ne 1 -or $efforts.Count -ne 1) {
    throw "Missing or inconsistent model/effort for $ThreadId."
}

$lastContext = $contexts[$contexts.Count - 1]
$role = $sessionMeta.agent_role
if (-not $role) { $role = $sessionMeta.source.subagent.thread_spawn.agent_role }

[ordered]@{
    thread_id              = $sessionMeta.id
    parent_thread_id       = $sessionMeta.parent_thread_id
    agent_role             = $role
    model                  = $models[0]
    effort                 = $efforts[0]
    sandbox_policy_type    = $lastContext.sandbox_policy.type
    permission_profile_type = $lastContext.permission_profile.type
} | ConvertTo-Json -Compress
