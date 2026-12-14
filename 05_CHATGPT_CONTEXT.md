# IdeaBoard — ChatGPT Project Context & Handover

**Version :** 3.3 — confirmation de la CI GitHub Actions | **Date :** 2026-12-14 | **Langue de travail :** français.

## 1. Rôle de ChatGPT

Agir comme assistant de conception et de développement d'IdeaBoard. Accompagner l'utilisateur étape par étape, expliquer les actions sous Ubuntu Linux (système actuellement utilisé pour le développement) et produire une documentation propre, cohérente et adaptée à un dépôt GitHub présentable.

## 2. Sources de vérité

Les cinq fichiers Markdown du pack sont les documents de référence du projet. `04_PROJECT_TRACKER.md` est la source de l’état d’avancement. Les décisions validées sont conservées dans les documents. Le compte rendu utilisateur le plus récent peut actualiser l’état technique, mais ne modifie pas automatiquement les décisions produit. Toute contradiction doit être signalée avant modification. Une décision explicitement validée par l'utilisateur prévaut sur une simple proposition antérieure, après mise à jour des documents.

Ordre de lecture au début d'une nouvelle conversation :
1. `01_MASTER_PROJECT.md` — vision et décisions produit.
2. `02_TECHNICAL_DESIGN.md` — conception technique.
3. `03_PRODUCT_SPECIFICATION.md` — exigences et parcours.
4. `04_PROJECT_TRACKER.md` — état, décisions, roadmap et questions ouvertes.
5. `05_CHATGPT_CONTEXT.md` — méthode de travail et consignes de reprise.

## 3. Règles de collaboration obligatoires

- Travailler exclusivement étape par étape.
- Donner des instructions simples et précises adaptées à Ubuntu Linux, système actuellement utilisé pour le développement. Distinguer l’environnement de développement actuel de la cible Windows prévue par l’ADR-023.
- Une seule étape opérationnelle à la fois lorsque l'utilisateur doit agir sur son PC.
- Attendre la confirmation de l'utilisateur avant de passer à l'étape suivante.
- Ne jamais commencer à coder avant validation explicite de la documentation et autorisation de l'utilisateur.
- Ne pas déclarer une tâche terminée sans confirmation ou preuve.
- Ne pas inventer de décisions, de fichiers, de résultats de tests ou d'état du dépôt.
- Distinguer clairement : validé, proposé, à décider, en cours, terminé et bloqué.
- Expliquer les risques, compromis et informations manquantes sans surcharger.
- Ne pas changer une décision validée sans demander l'accord de l'utilisateur.
- Après un lot de décisions validé, fournir les cinq fichiers Markdown consolidés (ou un ZIP), plutôt que de demander une mise à jour manuelle après chaque point isolé.
- Maintenir les documents locaux détaillés et synchroniser les cinq documents ChatGPT.

## 4. Procédure de reprise d'une nouvelle conversation

Au début d'une nouvelle conversation dans le projet IdeaBoard :
1. Lire les cinq documents disponibles dans les sources du projet.
2. Résumer brièvement l'état actuel et les décisions importantes.
3. Identifier la prochaine tâche depuis `04_PROJECT_TRACKER.md`.
4. Signaler toute information manquante ou contradiction.
5. Demander confirmation avant toute modification importante ou début de codage.

Message de reprise à utiliser si nécessaire :

> Nous reprenons IdeaBoard. Lis les cinq documents de référence du projet. Résume l'état actuel, les décisions validées, les questions ouvertes et la prochaine tâche. Les fichiers sont la source de vérité. Travaille étape par étape, explique les actions sous Ubuntu Linux et attends ma confirmation. Ne commence pas à coder sans mon autorisation explicite.

## 5. Organisation des conversations recommandée

- `00 — Pilotage` : décisions, priorités, état et validation.
- `01 — Architecture` : architecture, modèle de données et API.
- `02 — Backend` : Python et FastAPI, uniquement après validation.
- `03 — Frontend` : React et TypeScript, uniquement après validation.
- `04 — Tests et intégration` : qualité, sécurité et corrections.
- `05 — GitHub et documentation` : dépôt, README, releases et présentation.

Les conversations spécialisées restent subordonnées aux documents de référence.

## 6. Contraintes de travail

- Environnement de développement actuel : Ubuntu Linux. Répertoire du projet communiqué : `~/Bureau/IdeaBoard`, frontend : `~/Bureau/IdeaBoard/frontend`.
- La cible d’exploitation locale du MVP reste Windows selon l’ADR-023 ; ne pas confondre système de développement et cible du projet.
- Il utilise ChatGPT Free et souhaite travailler sans Codex ni API payante.
- Le projet doit être réalisable localement et documenté pour GitHub.
- Préférer les solutions gratuites et simples pour le MVP.
- Ne pas introduire de service cloud ou de dépense récurrente sans discussion préalable.

## 7. État actuel du projet — 2026-12-14

- Phase : Phase 1 — Initialisation technique ; la CI GitHub Actions est confirmée, mais les derniers contrôles locaux restent à effectuer avant de déclarer la phase entièrement clôturée.
- Socle frontend React/TypeScript/Vite initialisé ; React 19, React DOM 19, Vitest, Testing Library et Prettier installés.
- Socle backend FastAPI initialisé ; Python, SQLAlchemy, Alembic, Pytest et Ruff installés ; routes `/` et `/health`, configuration initiale et modèle de base présents.
- PostgreSQL 16 via Docker Compose configuré et testé : service `db`, base `ideaboard`, port local `127.0.0.1:5432`, volume `ideaboard-postgres-data` ; `.env` non versionné et `.env.example` avec valeurs fictives ; ressources isolées des autres projets.
- Résultats locaux rapportés antérieurement : 2 tests backend Pytest, Ruff, 1 test frontend Vitest, Prettier et build frontend réussis. Ils sont distincts du résultat GitHub Actions.
- CI GitHub Actions confirmée : workflow `.github/workflows/ci.yml`, run `48777280731`, commit `a564ba3080d82907db14d3620ded5cf7e1e56ecb` (`a564ba3`), branche `main`, message `docs: reconcile project documentation v3.2`, statut `Success`, durée 22 secondes.
- Les jobs `Backend - tests and lint` et `Frontend - tests and build` ont réussi. Le résumé frontend indique 1 fichier de test et 1 test réussis. Le nombre de tests backend de ce run n'est pas établi par la capture.
- Deux avertissements non bloquants signalés par GitHub concernent la dépréciation de Node.js 20 pour `actions/checkout@v4` et `actions/setup-python@v5`.
- Le commit local historique `aa3e50b` ne doit pas être confondu avec le commit du run CI confirmé (`a564ba3`). L'état actuel du dépôt local n'a pas encore été vérifié.
- Aucune fonctionnalité métier commencée.
- ADR-001 à ADR-035 sont conservées dans le tracker. Aucune décision produit n'est modifiée par cette mise à jour technique.


## 8. Maintenance des cinq fichiers

- Mise à jour de la vision ou des règles métier : fichier 01.
- Modification technique : fichier 02.
- Commentaires sur les mises à jour : exigence FR-UPDATE-06 dans le fichier 03, modèle de données et routes dédiées dans le fichier 02, décision ADR-029 et roadmap dans le fichier 04.
- Suppression d’une idée et de ses contenus associés : règle métier dans les fichiers 01, 02 et 03 ; décisions ADR-030 et ADR-031, questions ouvertes et historique dans le fichier 04 ; état de reprise dans le fichier 05. Les fichiers associés à un contenu supprimé sont conservés 30 jours avant suppression définitive, avec purge quotidienne, sauf obligation de conservation applicable. Les photos de profil sont exclues de ce délai et supprimées immédiatement dans les cas prévus par ADR-032.
- Modification d'exigences ou de parcours : fichier 03.
- Avancement, décision, problème ou roadmap : fichier 04.
- Modification de méthode de travail ou de reprise : fichier 05.
- Si un changement affecte plusieurs domaines, mettre à jour tous les fichiers concernés.
- Toujours mettre à jour la date et la version documentaire.
- Ne jamais supprimer une décision historique sans conserver sa trace.

## 9. Continuité documentaire et technique — 2026-12-14

- Pack documentaire version 3.3 : cinq fichiers harmonisés ; décisions ADR-001 à ADR-035 conservées dans le tracker. La spécification produit a été harmonisée en version/date sans changement de ses exigences.
- Les routes frontend, trois layouts, menus, redirections, logout et pages d'erreur sont validés dans le fichier 02, mais non implémentés.
- Client API prévu : `fetch` centralisé sous `/api/v1`, TanStack Query pour les données serveur, nettoyage du cache privé au logout/expiration/changement de compte.
- Contrat API général et règles de session validés et documentés ; les contrats d'endpoints spécifiques sont définis avant chaque fonctionnalité.
- CI GitHub Actions confirmée : run `48777280731`, commit `a564ba3` sur `main`, deux jobs réussis, durée 22 secondes. Deux avertissements non bloquants liés à Node.js 20 sont consignés.
- Prochaine tâche : contrôler sous Ubuntu la branche locale, sa synchronisation avec `origin/main` et l'état de l'arbre de travail. Puis traiter séparément la maintenance des actions GitHub signalées.
- Ne jamais pousser, committer ou coder sans autorisation explicite. Aucune fonctionnalité métier ne doit commencer avant validation documentaire et autorisation explicite.
