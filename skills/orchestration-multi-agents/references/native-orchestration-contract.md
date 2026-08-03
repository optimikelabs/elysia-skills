# Contrat d'orchestration native

Ouvrir cette référence avant toute délégation native, toute escalade Terra/Max ou toute revue Sol/High.

## Rôles ÉLYSIA

- `cadreur_mission` : prépare objectif, périmètre, autorité, contraintes, inconnues et définition de terminé.
- `collecteur_preuves` : rassemble notes, sources, threads, fichiers, tests et résultats runtime avec provenance.
- `auditeur_contrat` : compare une livraison à la demande, aux canons, au diff, aux tests et aux gates.
- `auditeur_pilotage` : confronte portefeuille, tâches et next actions à la réalité et propose une action pivot.
- `worker` : exécute une mission bornée ; il n'est pas un rôle durable supplémentaire.

## Contrat de délégation

Toute mission doit préciser : objectif observable, périmètre possédé et hors-périmètre, interfaces et contraintes, gates, vérifications attendues, puis forme de restitution avec preuves et réserves.

- Donner une responsabilité distincte à chaque agent et éviter les recherches ou modifications qui se recouvrent.
- Pour du code, attribuer explicitement les fichiers ou modules possédés et rappeler que d'autres agents peuvent intervenir dans le dépôt.
- Demander aux feuilles d'exécuter leur mission sans créer de sous-agents.
- Pour une mission sensible, séparer exécution et audit.

## Contexte, modèle et effort

- Utiliser un contexte neuf pour une mission autonome ; répéter sécurité, périmètre, interfaces et validations.
- Hériter du contexte seulement lorsque les décisions antérieures sont indispensables.
- Utiliser Terra/High comme défaut natif.
- Réserver Terra/Max à une difficulté d'exécution exceptionnelle dans une architecture déjà décidée ; expliciter cette escalade dans la restitution.
- Pour une revue finale importante, utiliser `auditeur_contrat` en contexte frais avec Sol/High seulement si l'override est exposé et prouvé. Sinon, signaler la limite sans revendiquer une revue Sol.
- Ne pas épingler les modèles dans les agents ÉLYSIA quand le réglage runtime global et la preuve du rollout suffisent.

## Coordination et intégration

1. Réutiliser un rôle déjà ouvert avant d'en créer un autre.
2. Paralléliser seulement les missions réellement indépendantes.
3. Transmettre les découvertes utiles lorsqu'une dépendance apparaît.
4. Suivre le chemin critique sans dupliquer localement le travail confié.
5. Interrompre rapidement une lane devenue inutile.

Le parent vérifie les fichiers, diff, syntaxe, tests, sorties runtime ou sources primaires selon le risque. Il résout les contradictions, produit une synthèse unique et conserve les décisions, validations et actions sensibles. Une validation structurelle, un usage réel et une promotion canonique restent trois preuves distinctes.
