# IdeaBoard — ChatGPT Project Context & Handover

**Version :** 3.7 — premier socle de persistance Identité et Profils réalisé | **Date :** 2026-12-15 | **Langue de travail :** français.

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

## 3. Règles de collaboration obligatoires — méthode accélérée (ADR-037)

- Travailler exclusivement étape par étape.
- Donner des instructions simples et précises adaptées à Ubuntu Linux, système actuellement utilisé pour le développement. Distinguer l’environnement de développement actuel de la cible Windows prévue par l’ADR-023.
- Avancer par lots fonctionnels courts, en donnant une seule étape PC à la fois lorsque l’utilisateur doit agir.
- Ne pas attendre une validation après chaque micro-étape : demander le retour utilisateur uniquement aux points où une action locale ou un résultat est nécessaire.
- Ne jamais commencer le premier lot de code sans autorisation explicite. Une autorisation par module ou lot fonctionnel couvre ensuite les fichiers, tests, corrections et ajustements techniques nécessaires dans ce périmètre ; ne pas redemander l’autorisation pour chaque fichier.
- Priorité au code fonctionnel et aux tests. La documentation doit être suffisante pour guider le développement, pas exhaustive avant de commencer.
- Ne pas déclarer une tâche terminée sans confirmation ou preuve.
- Ne pas inventer de décisions, de fichiers, de résultats de tests ou d'état du dépôt.
- Distinguer clairement : validé, proposé, à décider, en cours, terminé et bloqué.
- Expliquer les risques importants et les informations réellement bloquantes sans surcharger.
- Pour les détails secondaires ou réversibles, choisir une valeur par défaut raisonnable, l’indiquer brièvement et avancer. Ne poser une question que si le choix change sensiblement le produit, la sécurité, l’architecture ou entraîne un coût difficilement réversible.
- Regrouper les décisions en un seul lot ; éviter les longues séries de validations documentaires.
- Ne pas changer une décision validée sans demander l'accord de l'utilisateur.
- Ne pas reconstruire systématiquement les cinq fichiers ou un ZIP après chaque petite décision. Mettre à jour uniquement les sections concernées, puis synchroniser le pack à un jalon utile (fin de module, livraison ou demande de l’utilisateur).
- Maintenir les cinq documents cohérents, mais limiter les révisions documentaires aux décisions structurantes et aux jalons de développement.

## 4. Procédure de reprise d'une nouvelle conversation

Au début d'une nouvelle conversation dans le projet IdeaBoard :
1. Lire les cinq documents disponibles dans les sources du projet.
2. Résumer brièvement l'état actuel et les décisions importantes.
3. Identifier la prochaine tâche depuis `04_PROJECT_TRACKER.md`.
4. Signaler toute information manquante ou contradiction.
5. Vérifier les autorisations de développement déjà accordées. Si le lot concerné est couvert par une autorisation existante, poursuivre sans demander une nouvelle autorisation ; sinon, demander une autorisation explicite avant de coder.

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

## 7. État actuel du projet — 2026-12-15

### Phase actuelle

- Phase 1 — Initialisation technique : terminée.
- Phase 2 — Identité et Profils : développement autorisé et en cours.
- L'utilisateur a explicitement autorisé le développement du module Identité et Profils. Cette autorisation couvre le code, les tests, les corrections et les ajustements techniques nécessaires dans ce périmètre.
- Le premier socle de persistance du module a été réalisé le 2026-12-15.
- Les parcours fonctionnels d'inscription, de vérification e-mail, d'authentification et de gestion du profil restent à développer.

### Socles techniques

- Frontend : React 19, React DOM 19, TypeScript, Vite, Vitest, Testing Library et Prettier.
- Backend : Python, FastAPI, SQLAlchemy, Alembic, Pytest et Ruff.
- PostgreSQL 16 via Docker Compose : service `db`, base `ideaboard`, port hôte `127.0.0.1:5432`, volume `ideaboard-postgres-data`.
- `.env` local non versionné ; `.env.example` contient des valeurs fictives.
- Les ressources Docker IdeaBoard sont isolées des autres projets.

### Persistance Identité et Profils

- Modèles SQLAlchemy `User` et `Profile` créés.
- Énumérations `UserRole` et `UserStatus` créées.
- Migration Alembic `163e90e99337` (`create_users_and_profiles`) générée et appliquée à la base `ideaboard`.
- Tables `users` et `profiles` créées avec contraintes d'intégrité, index uniques insensibles à la casse et relation avec suppression en cascade.
- Base de test dédiée `ideaboard_test` créée et configurée pour les tests.
- Les tests vérifient notamment l'unicité des e-mails et noms d'utilisateur sans distinction de casse, l'intégrité de la relation profil-utilisateur et la suppression en cascade.

### Vérifications locales confirmées le 2026-12-15

Backend :
- Six tests Pytest réussis.
- `ruff check app tests migrations` : aucun problème.
- `alembic current` : `163e90e99337 (head)`.

Frontend :
- Un test Vitest réussi lors des contrôles précédents.
- `npx prettier --check .` et `npm run build` réussis lors des contrôles précédents.

### Git et GitHub

- Branche : `main`.
- Dernier commit confirmé : `b7de6c9 ci: update GitHub Actions versions`.
- Push vers `origin/main` confirmé pour ce commit.
- Les modifications actuelles ne sont pas commitées ni poussées.
- CI GitHub Actions confirmée après la mise à jour des actions.
- Aucun commit ni push sans autorisation explicite distincte.

### Documentation et décisions

- Le pack documentaire version 3.7 est actualisé pour les fichiers 01, 02, 04 et 05.
- Les fichiers 01, 02 et 04 ont été actualisés pour refléter le premier socle de persistance.
- Le présent fichier 05 est en cours d'actualisation.
- Le fichier 03 conserve la version 3.6 : aucune exigence fonctionnelle n'a changé et aucune fonctionnalité métier n'est encore considérée comme implémentée.
- ADR-001 à ADR-037 sont conservées ; ADR-036 regroupe les décisions ID-01 à ID-13 validées le 2026-12-15.
- Les décisions existantes sur les profils, rôles, sécurité et sessions restent applicables.
- Les sessions expirent après 1 heure d'inactivité et 12 heures au maximum.
- Le mécanisme « Se souvenir de moi » est exclu du MVP.
- Les profils publics sont visibles par tous les visiteurs.
- Les champs facultatifs du profil peuvent être masqués individuellement ; l'e-mail reste privé par défaut.
- Les photos de profil respectent les règles de l'ADR-032.
- ADR-037 fixe notamment les valeurs par défaut d'implémentation et les routes de propositions de compétences.

### Prochaine tâche

Commencer le parcours d'inscription et de vérification de l'adresse e-mail, en respectant les exigences FR-AUTH-01 et FR-AUTH-04 ainsi que les décisions ADR-036 et ADR-037.

L'autorisation de développement du module Identité et Profils est déjà accordée. Ne pas la redemander pour les tâches appartenant à ce module.

Ne pas recommencer les contrôles de la Phase 1 sauf si un problème apparaît. Ne jamais committer ni pousser sans autorisation explicite.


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
- Module Identité et Profils : règles métier et périmètre dans le fichier 01 si une décision générale est modifiée ; conception technique, tables, sécurité et API dans le fichier 02 ; exigences et parcours utilisateurs dans le fichier 03 ; décisions ouvertes, ADR et avancement dans le fichier 04 ; état de reprise et prochaine tâche dans le fichier 05.
- Les décisions ID-01 à ID-13 sont validées ; les détails d’implémentation explicitement signalés comme restant à préciser ne doivent pas être présentés comme déjà définis.

## 9. Continuité documentaire et technique — 2026-12-15

- Pack documentaire actualisé : fichiers 01, 02, 04 et 05 en version 3.7.
- Le fichier 03 reste en version 3.6, car aucune modification des exigences fonctionnelles n'est nécessaire à ce jalon.
- Le fichier 03 conserve ses exigences fonctionnelles de référence : aucune modification fonctionnelle n'est nécessaire pour le seul ajout des modèles de persistance.
- Les décisions ADR-001 à ADR-037 restent conservées dans le tracker.
- Le premier socle de persistance Identité et Profils est réalisé : modèles `User` et `Profile`, énumérations de rôles et d'états, migration `163e90e99337` appliquée.
- La base de test `ideaboard_test` est configurée et protégée.
- Six tests backend Pytest réussis ; Ruff sans erreur ; migration confirmée au niveau `head`.
- Les parcours fonctionnels d'inscription, de vérification e-mail, de connexion, de sessions et de gestion du profil restent à développer.
- L'autorisation de développement du module Identité et Profils a déjà été accordée. Elle couvre le code, les tests et les corrections nécessaires dans ce périmètre.
- Prochaine tâche : parcours d'inscription et de vérification de l'adresse e-mail, selon FR-AUTH-01, FR-AUTH-04, ADR-036 et ADR-037.
- Ne jamais committer ni pousser sans autorisation explicite distincte.