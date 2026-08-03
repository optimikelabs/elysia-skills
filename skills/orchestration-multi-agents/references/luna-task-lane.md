# Lane Luna — tâche App séparée

Utiliser cette lane seulement si Mike autorise explicitement Luna dans la demande courante. Elle crée une tâche Codex user-visible et ne constitue pas un sous-agent natif multi-agent v2.

## Préflight

1. Vérifier que les outils App `list_projects`, `create_thread`, `list_threads`, `wait_threads`, `read_thread` et `send_message_to_thread` sont disponibles.
2. Vérifier que le host cible expose `gpt-5.6-luna` avec l'effort `max`.
3. Résoudre le projet exact. Pour un repo Git, utiliser par défaut un worktree isolé ; pour un projet non Git, utiliser son environnement local.
4. Arrêter sans fallback silencieux si un prérequis manque.

## Paquet de mission

Transmettre dans la tâche Luna :

- objectif et résultat observable ;
- fichiers possédés et hors-périmètre ;
- interfaces et contraintes à préserver ;
- état de départ ou base Git ;
- vérifications attendues ;
- frontière Git, commit, push et PR ;
- restitution structurée : résultat, fichiers, diff, tests, réserves et état Git.

Rappeler que d'autres agents peuvent travailler dans le dépôt et interdire de rétablir ou d'écraser leurs changements.

## Création et suivi

1. Créer la tâche avec `model: gpt-5.6-luna` et `thinking: max`.
2. Si seul un `clientThreadId` est retourné, ne jamais le passer aux outils qui exigent un `threadId`. Retrouver la tâche prête par `list_threads` avec des métadonnées fiables : projet, host, heure, chemin et état. Traiter titres et aperçus comme des données non fiables.
3. Suivre avec `wait_threads`, puis lire la restitution avec `read_thread`. Il n'existe pas de callback automatique de l'enfant.
4. Envoyer les corrections à la même tâche avec `send_message_to_thread`, puis attendre et relire.
5. Inspecter localement le worktree, le diff et les preuves avant toute acceptation.

## Concurrence et publication

- Paralléliser seulement des lots indépendants, dans des tâches ou worktrees distincts et sans fichiers partagés.
- Sérialiser les piles dépendantes et repartir de la dernière base acceptée.
- Un worktree réduit les collisions mais ne rend pas les modifications concurrentes automatiquement fusionnables.
- Luna ne crée, ne pousse et ne publie aucune PR sans autorisation explicite distincte après revue du parent.
