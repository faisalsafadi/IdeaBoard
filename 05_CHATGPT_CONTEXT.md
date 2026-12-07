# IdeaBoard — ChatGPT Project Context & Handover

**Version :** 3.1 — environnement de développement et configuration PostgreSQL validés | **Date :** 2026-11-29 | **Langue de travail :** français.

## 1. Rôle de ChatGPT

Agir comme assistant de conception et de développement d'IdeaBoard. Accompagner l'utilisateur étape par étape, expliquer les actions sous Ubuntu Linux (système actuellement utilisé pour le développement) et produire une documentation propre, cohérente et adaptée à un dépôt GitHub présentable.

## 2. Sources de vérité

Les cinq fichiers du projet ChatGPT donnent le contexte synthétique. Le dossier local IdeaBoard contient la documentation détaillée et constitue la source de référence durable. En cas de contradiction, ne pas choisir arbitrairement : signaler l'écart et demander validation. Une décision explicitement validée par l'utilisateur prévaut sur une simple proposition antérieure, après mise à jour des documents.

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

## 7. État actuel du projet — 2026-11-28

- Phase : initialisation technique du MVP.
- Socle backend FastAPI : initialisé selon les comptes rendus utilisateur ; routes `/` et `/health`, Swagger, deux tests Pytest et Ruff rapportés réussis. `python -m pytest -v` est la commande fiable ; `pytest -v` seul avait un problème de résolution du package.
- Socle frontend : React/TypeScript/Vite initialisé selon le compte rendu du 2026-11-20 ; un test, build, Prettier et installation rapportés réussis. Ces résultats frontend ne sont pas vérifiés indépendamment dans le dépôt par cette révision.
- Les fichiers `.gitkeep` des répertoires `features/` sont suivis par Git selon le compte rendu ; ne pas les recréer.
- Aucun développement de fonctionnalité métier n'a commencé.
- ADR-001 à ADR-035 sont consignées dans le tracker. Les décisions API générales du 27 novembre et sessions du 28 novembre sont intégrées au fichier 02.
- Les mises à jour de projet MVP contiennent titre + texte seulement, sans image ; le créateur est l'auteur et les commentaires suivent ADR-029.
- L’environnement principal de développement est Ubuntu Linux ; la cible d’exploitation locale du MVP reste Windows (ADR-023 et ADR-035). La configuration PostgreSQL validée est PostgreSQL 16 via Docker Compose, service `db`, base `ideaboard`, port hôte `127.0.0.1:5432`, volume `ideaboard-postgres-data`. Elle n’est pas encore créée ni démarrée. Adapter les commandes à Ubuntu pour le travail courant et ne pas confondre l’environnement de développement avec la cible d’exploitation.
- La révision documentaire 3.1 harmonise les cinq fichiers. Les points pré-ouverture restent listés dans le tracker ; aucune autorisation de coder une fonctionnalité métier n'est implicite.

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

## 9. Continuité documentaire et technique — 2026-11-28

- Pack documentaire version 3.1 : cinq fichiers harmonisés, décisions ADR-001 à ADR-035 reprises dans le tracker.
- Les routes frontend, trois layouts, menus, redirections, logout et pages d'erreur sont validés dans le fichier 02, mais non implémentés.
- Client API prévu : `fetch` centralisé sous `/api/v1`, TanStack Query pour les données serveur, nettoyage du cache privé au logout/expiration/changement de compte.
- Contrat API général et règles de session validés et documentés ; les contrats d'endpoints spécifiques sont définis avant chaque fonctionnalité.
- Phase en cours : initialisation technique. Aucune fonctionnalité métier commencée.
- Prochaine tâche : préparer la configuration PostgreSQL/Docker Compose validée par ADR-035, une étape à la fois. Aucun conteneur n’est encore démarré. Attendre l’autorisation explicite avant toute modification de code ou de configuration.
