---
name: orchestration-multi-agents
description: Orchestrer plusieurs agents Codex lorsqu'une mission comporte au moins deux sous-problèmes indépendants pouvant avancer en parallèle, ou lorsqu'une délégation ciblée améliore matériellement la vitesse, la couverture ou la vérification. Utiliser aussi quand l'utilisateur demande explicitement des sous-agents, une délégation ou un travail parallèle. Ne pas utiliser pour les tâches triviales, strictement séquentielles ou trop couplées.
version: 1.2-candidate
owner: Mike (Optimike)
compatibility: Codex Desktop multi-agent runtime; runtime-specific ELYSIA adapter.
metadata:
  skill_structure: graph
  theme: ai-agents
  subtheme: multi-agent-orchestration
  portability_class: runtime-specific-adapter
  default_runtime_target: .agents/skills
  reference_gate: true
---

# Orchestration multi-agents

## Quand l'utiliser

Déclencher pour une délégation explicite, plusieurs branches indépendantes ou un second regard matériel ; rester en agent unique pour un travail trivial, séquentiel ou fortement couplé.

## Routage rapide

- Sous-agent natif -> ouvrir obligatoirement `references/native-orchestration-contract.md` -> `worker` Terra/High -> vérifier le rollout.
- Difficulté d'exécution exceptionnelle -> `worker` Terra/Max -> vérifier l'override réel dans le rollout.
- Lot autonome explicitement autorisé à Luna -> ouvrir obligatoirement `references/luna-task-lane.md` -> créer une tâche App Luna/Max séparée.
- Revue finale importante -> `auditeur_contrat` frais sur Sol/High si l'override est exposé et prouvé.

## Navigation

- Contrat détaillé de la lane externe : [references/luna-task-lane.md](references/luna-task-lane.md).
- Contrat des délégations natives : [references/native-orchestration-contract.md](references/native-orchestration-contract.md).
- Inspecteur natif Windows : `scripts/inspect-agent-runtime.ps1`.
- Anti-raccourci : ne jamais conclure qu'une lane est correctement routée depuis le seul nom du rôle ou la réussite du spawn.
- Lire seulement `SKILL.md` ne compte pas comme usage complet de la skill lorsqu'une lane native ou Luna est activée.
- Gate fail-closed : sans référence Luna ouverte ou sans preuve runtime native cohérente, rester en cadrage et ne pas lancer ou accepter la lane concernée.

## Principe

Rester disponible pour l'utilisateur tout en déléguant le travail substantiel. Orchestrer seulement quand le gain attendu dépasse le coût de coordination.

Respecter les instructions de niveau supérieur : cette skill ne crée jamais à elle seule une autorisation de déléguer, d'écrire, de publier ou d'effectuer une action sensible.

## Statut candidat

- Version `1.2-candidate` ; usages réels validés : `0/3` ; couverture : cadrage + exécution native Terra, lane Luna séparée, collecte multi-surface, audit de contrat et audit de pilotage.
- Seule une confirmation humaine compte ; après le seuil : `promouvoir`, `corriger_et_retester` ou `retirer`.

## Architecture de vérité

- Le parent Sol ou Terra garde l'intention, l'arbitrage, les validations et l'acceptation finale.
- Le `worker` natif est l'exécutant par défaut des tâches bornées. Il hérite du réglage runtime global ; la cible locale est Terra avec effort `high`.
- Les agents personnalisés ÉLYSIA restent des feuilles de lecture ou de contrôle ; les spécialités métier restent dans les skills.
- Terra avec effort `max` est une escalade exceptionnelle pour une implémentation difficile mais déjà cadrée ; ne pas en faire le défaut.
- Luna avec effort `max` est une lane d'exécution externe : créer une tâche Codex App séparée, user-visible et supervisée, jamais un sous-agent natif.
- Une lane Luna exige une autorisation explicite dans la demande courante ; une activation de skill ou une autorisation passée ne suffit pas.
- `sandbox_mode = "read-only"` exprime une politique demandée. Si le host l'élargit, ne revendiquer qu'un comportement read-only vérifié, jamais une isolation mécanique.
- Le rapport d'un agent est une affirmation à vérifier en proportion du risque, pas une preuve suffisante.

## Décider

- Déléguer si au moins deux branches indépendantes peuvent progresser sans se bloquer.
- Déléguer une vérification bornée lorsqu'un second regard augmente réellement la fiabilité.
- Rester en agent unique si le travail est trivial, séquentiel, fortement couplé ou plus rapide à réaliser directement.
- Confier par défaut au `worker` natif Terra/High toute mission d'exécution claire, bornée et vérifiable.
- Utiliser Terra/Max seulement si la difficulté justifie davantage de raisonnement sans rouvrir l'architecture ; exiger un contexte neuf ou borné et un override réellement exposé par le runtime.
- Utiliser la lane Luna/Max pour un lot autonome, volumineux, économique et vérifiable lorsque Mike l'autorise explicitement dans la demande courante.
- Surcharger vers Sol quand l'ambiguïté, le jugement ou le rayon d'impact impose de reprendre l'architecture plutôt que de prolonger l'exécution.

## Prouver le routage natif

La disponibilité d'un rôle ou la réussite d'un spawn ne prouve pas le modèle réellement utilisé.

1. Au premier appel de chaque lane native dans une nouvelle tâche, inspecter les métadonnées publiques du spawn.
2. Si le modèle ou l'effort n'y apparaît pas, exécuter `scripts/inspect-agent-runtime.ps1` avec l'identifiant exact du sous-agent.
3. Exiger l'accord entre rôle demandé, rôle observé, modèle, effort, sandbox et profil de permission.
4. En cas d'absence, d'incohérence ou de fallback silencieux, arrêter la lane concernée et rapporter le blocage exact.
5. Refaire ce contrôle après un redémarrage, une mise à jour de l'App, un changement de config ou tout override Terra/Max ou Sol/High.

## Utiliser la lane Luna

Avant toute création Luna, lire [references/luna-task-lane.md](references/luna-task-lane.md) et appliquer son contrat complet.

- Enregistrer cette ouverture dans `references_ouvertes` avec `path`, `type`, `raison` et `impact_sur_decision`.
- Si cette référence critique n'est pas ouverte ou si son préflight reste incomplet, limiter la sortie au cadrage et poser `sortie_finale_autorisee: non` ; ne créer aucune tâche Luna.
- Ne jamais appeler `spawn_agent` pour Luna.
- Exiger les outils App de création, suivi, lecture et correction de tâches ainsi que Luna/Max sur le host cible.
- Pour un repo Git, préférer une tâche dans un worktree isolé ; séparer strictement les fichiers possédés entre tâches concurrentes.
- Le parent surveille la tâche, inspecte le diff réel, relance les vérifications et accepte ou corrige le résultat.
- Aucune publication, PR ou action sensible n'est autorisée implicitement par la lane Luna.

## Contrat de sortie

Pour toute orchestration utilisant plusieurs lanes, conserver au minimum :

- `module_route` : lane native Terra/High, escalade Terra/Max, tâche Luna/Max ou revue Sol/High ;
- `etape_pipeline_en_cours` : cadrage, délégation, suivi, intégration ou validation ;
- `references_ouvertes` : obligatoire et enrichi pour la lane Luna ;
- `sortie_finale_autorisee` : `oui` seulement après preuves runtime, vérifications et acceptation du parent.
