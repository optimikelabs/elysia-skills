# ÉLYSIA Skills

Public curated skills maintained by Optimike.

This repository is a reviewed distribution surface. It is not a mirror of the private ÉLYSIA workspace, and it does not contain vault notes, private runtime configuration, or operator-specific secrets.

## Included skills

### `orchestration-multi-agents`

An Agent Skills-compatible Codex adapter for missions that benefit from bounded parallel work, an explicit worker contract, runtime proof, and a separate Luna task lane when the user authorizes it.

The package includes:

- `SKILL.md` — routing and output contract;
- `references/` — native delegation and Luna lane contracts;
- `agents/openai.yaml` — Codex App display metadata;
- `scripts/inspect-agent-runtime.ps1` — optional Windows rollout inspector.

Current status: `1.2-candidate`. This is a runtime-specific adapter, not a complete copy of ÉLYSIA's private roster or vault governance.

## Installation

Copy the skill directory into the runtime's user skills directory. For Codex App Desktop, the local ÉLYSIA target is:

```text
<user skills directory>/orchestration-multi-agents/
```

Keep the folder structure intact so the reference gate and optional inspector remain available.

## Validation

From the repository root:

```bash
python -m pip install pyyaml
python tests/validate_package.py
```

The validation checks the frontmatter, graph references, required routing sections, output contract, and absence of local private paths.

## Boundary

- The parent agent keeps intention, arbitration, validation, and acceptance.
- Delegated work remains bounded and independently verifiable.
- A successful spawn is not proof of the model or effort actually used.
- No publication, write, or sensitive action is authorized merely by activating this skill.

## Source and releases

The private ÉLYSIA source and the public curated package are separate surfaces. Each public release must be sanitized, validated, versioned, and explicitly approved before publication.

Maintained by [Optimike](https://github.com/optimikelabs).
