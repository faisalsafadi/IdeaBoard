# IdeaBoard — Technical Design

**Version :** 3.7 — premier socle de persistance Identité et Profils réalisé | **Date :** 2026-12-15 | **Statut :** conception de référence ; modèles SQLAlchemy et migration initiale appliqués ; parcours métier en cours de développement.


Ce document regroupe architecture, base de données, API, sécurité et standards. Les règles marquées comme validées, notamment ID-01 à ID-13 (ADR-036), constituent la conception de référence. Le développement du module Identité et Profils est autorisé conformément à l'accord explicite de l'utilisateur ; cette autorisation ne s'étend pas aux autres modules.

# Architecture technique

## Continuité technique — 2026-12-14

- Frontend initialisé avec React 19, React DOM 19, TypeScript, Vite, Vitest, Testing Library, Prettier et une structure frontend de départ.
- Backend initialisé avec Python, FastAPI, SQLAlchemy, Alembic, Pytest et Ruff. Les routes `/` et `/health`, la configuration initiale et un modèle de base sont présents.
- PostgreSQL 16 et Docker Compose sont configurés et ont été testés. Les ressources Docker IdeaBoard restent isolées des ressources des autres projets.
- Résultats locaux rapportés antérieurement : 2 tests backend Pytest réussis, `ruff check app tests` réussi, 1 test frontend Vitest réussi, Prettier réussi et `npm run build` réussi. Ces résultats locaux sont distincts de l'exécution GitHub Actions ci-dessous.
- `.env` est présent localement sans être versionné ; `.env.example` contient des valeurs fictives.
- Le workflow `.github/workflows/ci.yml` a été exécuté avec succès sur GitHub Actions : run **48777280731**, commit `a564ba3080d82907db14d3620ded5cf7e1e56ecb` (`a564ba3`), branche `main`, message `docs: reconcile project documentation v3.2`, durée totale 22 secondes.
- Les deux jobs affichés ont réussi : `Backend - tests and lint` et `Frontend - tests and build`. Le résumé frontend indique 1 fichier de test réussi et 1 test réussi. La capture consultée ne donne pas le nombre de tests backend exécutés dans ce run ; ne pas le déduire.
- Ce run historique a affiché deux avertissements liés à la dépréciation de Node.js 20 pour `actions/checkout@v4` et `actions/setup-python@v5`. Ils n'ont pas empêché son succès.
- Les actions ont ensuite été mises à jour vers `actions/checkout@v7` et `actions/setup-python@v7`, puis poussées sur `main` dans le commit `b7de6c9` (`ci: update GitHub Actions versions`). L'utilisateur a confirmé la réussite de l'exécution GitHub Actions associée ; son identifiant et sa durée ne sont pas consignés ici.
- Premier socle de persistance Identité et Profils réalisé le 2026-12-15 : modèles SQLAlchemy `User` et `Profile`, énumérations `UserRole` et `UserStatus`, migration Alembic `163e90e99337` (`create_users_and_profiles`) appliquée à la base PostgreSQL `ideaboard`.
- La migration crée les tables `users` et `profiles`, les contraintes de rôles et d'états de compte, les index uniques insensibles à la casse pour l'e-mail et le nom d'utilisateur, ainsi que la clé étrangère `profiles.user_id` avec suppression en cascade.
- Configuration des tests backend : base dédiée `ideaboard_test`, sélectionnée automatiquement par `backend/tests/conftest.py` et protégée par une vérification du nom de base. Les tests de modèles utilisent des transactions annulées après chaque test.
- Vérifications rapportées le 2026-12-15 : `alembic current` confirme `163e90e99337 (head)` ; six tests Pytest réussis ; `ruff check app tests migrations` réussi.
- Les routes métier et les parcours d'inscription, de vérification e-mail, de connexion, de session et de gestion des profils restent à implémenter.

## 1. Décision

Architecture de monolithe modulaire avec séparation frontend / backend / base de données. Les microservices sont exclus du MVP afin de réduire la complexité opérationnelle.

## 2. Stack envisagée

| Domaine | Choix |
|---|---|
| Frontend | React + TypeScript |
| Build | Vite |
| UI | Tailwind CSS |
| Routage | React Router |
| Gestion des appels API | TanStack Query |
| Formulaires | React Hook Form + Zod |
| Backend | Python + FastAPI |
| Validation backend | Pydantic |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Base | PostgreSQL |
| Tests backend | Pytest |
| Tests frontend | Vitest + Testing Library |
| Tests E2E | Playwright |
| Local | Docker Compose |

Les versions effectivement installées sont consignées dans `04_PROJECT_TRACKER.md`. Elles restent à contrôler et figer dans le fichier de dépendances lors de la phase de stabilisation, sans remettre en cause les choix de stack.

## 3. Vue logique

```mermaid
flowchart TD
    Browser[Browser]
    Frontend[React + TypeScript]
    API[FastAPI /api/v1]
    Auth[AuthN / AuthZ]
    Services[Domain services]
    DB[(PostgreSQL)]
    Storage[Local media storage]

    Browser --> Frontend
    Frontend --> API
    API --> Auth
    Auth --> Services
    Services --> DB
    Services --> Storage
```

## 4. Couches backend

- `api/` : routes HTTP et dépendances.
- `core/` : configuration, sécurité, journalisation.
- `models/` : modèles ORM.
- `schemas/` : schémas d'entrée et sortie.
- `repositories/` : accès aux données.
- `services/` : règles métier et transactions.
- `tests/` : tests unitaires et d'intégration.

Les routes HTTP ne doivent pas contenir toute la logique métier.

## 5. Frontend par fonctionnalité

Organiser le frontend par domaines : `auth`, `ideas`, `comments`, `suggestions`, `contributions`, `notifications`, `profile`, `admin`.

Les composants génériques restent dans `components/`. Les appels réseau sont centralisés dans `services/` ou dans les modules de fonctionnalités.

### 5.1 Routage frontend — décision validée le 2026-11-22

React Router est retenu dans la stack. La liste des routes et leur classification d'accès ci-dessous a été validée par l'utilisateur. Il s'agit de la navigation frontend ; elle ne remplace jamais les autorisations vérifiées par le backend.

| Route frontend | Accès / règle |
|---|---|
| `/` | Public — accueil / fil |
| `/explorer` | Public |
| `/ideas/new` | Membre connecté |
| `/ideas/:id` | Public si l'idée est publique ; authentification et autorisation requises si elle est privée |
| `/ideas/:id/edit` | Membre connecté ; le backend vérifie que l'utilisateur peut modifier l'idée (notamment son créateur) |
| `/login` | Public |
| `/register` | Public |
| `/projects` | Membre connecté |
| `/contributions` | Membre connecté |
| `/favorites` | Membre connecté |
| `/notifications` | Membre connecté |
| `/profile/:username` | Public, conformément à la visibilité des profils validée |
| `/settings` | Membre connecté |
| `/invitations` | Membre connecté ; les données sont limitées aux invitations qui le concernent |
| `/moderation` | Modérateur ou administrateur |

Les routes membres peuvent rediriger un visiteur non authentifié vers `/login`, en conservant si nécessaire la destination initiale pour le retour après connexion. Une route de modération doit vérifier le rôle côté serveur et côté interface ; le contrôle d'interface est uniquement ergonomique.

**Protection des données :** les contrôles backend restent obligatoires pour les idées privées, les invitations, les notifications, les favoris, les contributions et les fonctions de modération. Le frontend ne doit pas exposer les données privées dans les réponses, caches, journaux ou états partagés d'un utilisateur non autorisé.

**Périmètre :** cette décision valide les routes et leur catégorie d'accès. Elle ne valide pas encore les composants de layout, les éléments de navigation, les stratégies de chargement, ni l'implémentation du routage.

### Organisation technique du routeur frontend

Le routage frontend repose sur un routeur central React Router et des routes imbriquées.

Le routeur associe les routes à trois layouts :

- `PublicLayout` : pages accessibles aux visiteurs et aux membres.
- `MemberLayout` : pages réservées aux membres connectés.
- `ModerationLayout` : espace réservé aux modérateurs et administrateurs autorisés.

Les routes membres sont regroupées sous un mécanisme de protection `RequireAuth`. La route de modération utilise un mécanisme `RequireRole` permettant de vérifier le rôle de l'utilisateur.

La gestion de l'état d'authentification est centralisée. Elle distingue la vérification en cours, l'absence de session et une session valide. Les routes protégées ne sont affichées qu'après vérification de l'état de la session.

Les pages d'erreur 403, 404 et 500 sont intégrées au système de routage. Elles conservent le layout adapté lorsque cela est possible.

La route `/ideas/:id` reste commune aux idées publiques et privées. Le frontend adapte l'affichage selon la réponse du backend, mais ne décide jamais seul des autorisations d'accès.

Les layouts, les guards et le routage frontend ne constituent pas une sécurité. Les contrôles d'identité, de confidentialité et de permissions sont obligatoirement effectués côté backend.

Cette organisation définit la conception technique du routage. Elle ne constitue pas une autorisation de commencer son implémentation.


### Service API frontend — conception retenue

Le frontend communique avec le backend FastAPI à travers un client HTTP centralisé, utilisant l'API native `fetch`.

Le client API est responsable de la configuration de l'adresse de base, du préfixe `/api/v1`, des échanges JSON, de l'envoi des cookies de session, de la protection CSRF applicable et de la normalisation des erreurs HTTP.

Les appels réseau ne sont pas directement dispersés dans les composants React. Ils sont organisés dans le dossier `services/` ou dans les modules de fonctionnalités concernés.

TanStack Query est utilisé pour gérer les données provenant du serveur : chargement, cache, actualisation, mutations et invalidation des données obsolètes.

Les erreurs HTTP sont converties en comportements frontend cohérents. Les messages techniques internes du backend ne sont jamais exposés directement à l'utilisateur.

Les données privées ou personnelles présentes dans le cache doivent être isolées par utilisateur. Le cache sensible est nettoyé lors de la déconnexion, de l'expiration de session ou d'un changement de compte.

Les endpoints détaillés, les contrats de réponse, les règles de cache et le mécanisme précis CSRF seront définis dans les sections correspondantes de la conception API et de l'authentification.

Cette décision définit l'architecture de communication frontend/backend. Elle ne constitue pas une autorisation de commencer son implémentation.

### 5.2 Layouts et navigation frontend — décisions validées le 2026-11-23

#### Organisation des layouts

L'interface frontend est organisée autour de trois catégories de layouts :

1. **Layout public** : structure commune aux pages accessibles aux visiteurs non connectés.
2. **Layout membre** : reprend la structure publique et ajoute la navigation réservée aux membres connectés.
3. **Layout modération** : structure de l'espace de modération, accessible uniquement aux modérateurs et administrateurs autorisés.

Les layouts organisent l'interface et la navigation. Ils ne remplacent jamais les contrôles d'accès effectués par le backend.

#### Menu public

Le menu public comprend :

- Logo IdeaBoard, avec un lien vers l'accueil `/`.
- Lien « Explorer » vers `/explorer`.
- Lien « Connexion » vers `/login`.
- Lien « Inscription » vers `/register`.

Les fonctionnalités réservées aux membres ne sont pas affichées dans ce menu.

#### Menu membre

Le menu membre comprend :

- Logo IdeaBoard, avec un lien vers l'accueil `/`.
- Lien « Explorer ».
- Lien « Publier une idée ».

Les éléments personnels sont regroupés dans un menu « Mon compte » :

- Mes projets (`/projects`).
- Contributions (`/contributions`).
- Favoris (`/favorites`).
- Notifications (`/notifications`).
- Invitations (`/invitations`).
- Paramètres (`/settings`).
- Déconnexion.

Ce menu est affiché uniquement lorsque le membre est connecté.

#### Accès à la modération

Un lien « Modération » vers `/moderation` est affiché uniquement aux modérateurs et administrateurs autorisés.

L'accès à la route et aux données de modération reste contrôlé côté backend.

#### Redirection après connexion

- Lorsqu'un visiteur non connecté tente d'accéder à une route réservée aux membres, il est redirigé vers `/login`.
- Après une connexion réussie, il revient à la page qu'il souhaitait consulter.
- Lorsqu'il se connecte directement depuis le menu public, sans destination préalable, il est redirigé vers l'accueil `/`.

#### Déconnexion

- La déconnexion invalide la session côté backend.
- Le membre est redirigé vers l'accueil `/`.
- Un message discret confirme : « Vous êtes déconnecté. »
- Une session expirée ne permet pas de continuer à accéder aux pages réservées aux membres.

#### Pages et erreurs d'accès

Les pages d'erreur prévues sont :

| Situation | Comportement |
|---|---|
| Page inexistante | Page 404 — « Page introuvable » |
| Accès interdit | Page 403 — « Accès refusé » |
| Erreur serveur | Page 500 — « Une erreur est survenue » |
| Session expirée | Redirection vers `/login` avec un message explicatif |

Les pages d'erreur conservent le layout adapté et proposent un lien vers l'accueil.

Ces décisions définissent le comportement attendu de la navigation. Elles ne constituent pas une autorisation de commencer leur implémentation.

## 6. Confidentialité des idées privées

Les contrôles d'accès sont appliqués côté backend, au niveau des services et requêtes de données. Masquer un bouton dans l'interface n'est pas une protection.

Pour toute lecture ou mutation d'une idée privée, vérifier :
- utilisateur authentifié ;
- propriétaire ou invitation active ;
- droit correspondant à l'action ;
- invitation non expirée et non révoquée.

Les listes, compteurs, recherches, notifications et erreurs ne doivent pas révéler l'existence ou les métadonnées d'idées privées à un utilisateur non autorisé.

## 7. Fichiers

Le MVP utilise un stockage local pour les images. Les fichiers sont renommés avec des identifiants générés, contrôlés en taille et type, et servis sans exécution. Le stockage sera abstrait pour permettre une évolution ultérieure.

## 8. Hébergement

MVP local uniquement :
- environnement principal de développement : Ubuntu Linux ;
- cible d’exploitation locale du MVP : Windows, maintenue conformément à l’ADR-023 ;
- frontend et API accessibles sur `localhost` par défaut ;
- PostgreSQL 16 via Docker Compose ;
- stockage des fichiers sur volume local ;
- accès depuis d’autres appareils du réseau local envisageable ultérieurement, mais non activé par défaut.

### Configuration PostgreSQL validée — ADR-035

La configuration de conception retenue pour IdeaBoard est la suivante :
- service Docker Compose : `db` ;
- image PostgreSQL : `postgres:16` ;
- nom de la base : `ideaboard` ;
- publication du port hôte limitée à `127.0.0.1:5432` ;
- volume Docker dédié : `ideaboard-postgres-data` ;
- instance, service et volume propres à IdeaBoard, sans réutiliser les conteneurs, réseaux ou volumes des autres projets présents sur la machine.

Cette configuration a été créée et testée au 7 décembre 2026. Les paramètres opérationnels sont présents dans `docker-compose.yml`, les secrets locaux sont stockés dans `.env` non versionné et `.env.example` fournit des valeurs fictives. Les identifiants réels ne sont jamais inscrits en clair dans le dépôt.

Aucun accès public sur Internet ni déploiement public n’est prévu pour le MVP. Les paramètres de sécurité doivent néanmoins éviter les secrets par défaut et les configurations permissives.

---

# Modèle de données

## Principes
- Clés primaires UUID.
- Horodatages stockés en UTC.
- Contraintes et index en base, pas uniquement dans le code.
- La suppression et la conservation sont définies par type de ressource : appliquer les règles métier validées ci-dessous ; ne pas conserver systématiquement toutes les données.
- Les contenus privés doivent être protégés par les requêtes et contrôles d'accès.

## Tables proposées

| Table | Champs principaux |
|---|---|
| users | id, email, password_hash, email_verified_at, status, created_at |
| profiles | user_id, username, display_name, bio, location, avatar_path, display_name_visibility, bio_visibility, skills_visibility, interests_visibility, location_visibility |
| skills | id, name, slug |
| user_skills | user_id, skill_id, level |
| categories | id, name_fr, name_en, slug |
| ideas | id, creator_id, category_id, title, summary, description, visibility, status, created_at, updated_at |
| idea_tags | idea_id, tag_id |
| tags | id, name, slug |
| idea_needs | id, idea_id, contribution_type, description, status |
| idea_invitations | id, idea_id, invited_user_id, invited_by, status, expires_at, created_at |
| comments | id, idea_id nullable, project_update_id nullable, author_id, parent_id nullable, body, created_at, updated_at |
| idea_likes | idea_id, user_id, created_at |
| idea_bookmarks | idea_id, user_id, created_at |
| suggestions | id, idea_id, author_id, title, description, status, reviewed_at |
| contributions | id, idea_id, need_id nullable, contributor_id, description, compensation_type, amount_min, amount_max, currency, status |
| contribution_events | id, contribution_id, actor_id, old_status, new_status, note, created_at |
| project_updates | id, idea_id, author_id, title, body, created_at, updated_at |
| notifications | id, recipient_id, type, payload, read_at, created_at |
| reports | id, reporter_id, target_type, target_id, reason, details, status, created_at |
| moderation_actions | id, actor_id, target_type, target_id, action, reason, expires_at, lifted_at, created_at |
| audit_logs | id, actor_id, actor_role_at_time, target_type, target_id, action, reason, created_at |

Règles métier de `audit_logs` : le journal enregistre les actions sensibles réalisées par les modérateurs et les administrateurs, ainsi que les accès exceptionnels aux idées privées autorisés dans le cadre d’un signalement. `actor_id` identifie l’utilisateur à l’origine de l’action et `actor_role_at_time` conserve son rôle au moment où elle a été réalisée. `target_type` et `target_id` identifient la ressource concernée ; `action` décrit l’opération ; `reason` contient le motif lorsqu’il est requis par la règle métier. `created_at` indique la date et l’heure de l’événement. Le journal doit être protégé contre les modifications non autorisées et son accès réservé aux personnes habilitées. Les journaux d’audit sont consultables uniquement par les administrateurs. Ils sont conservés 12 mois à compter de leur création, puis purgés, sauf incident en cours ou obligation de conservation applicable.

Règles métier de `project_updates` : le créateur de l’idée publie une mise à jour avec un titre et un texte ; seul son auteur (qui doit être le créateur de l’idée) peut la modifier ou la supprimer. Les mises à jour sont présentées par date de création décroissante. Toute lecture, modification ou suppression applique côté serveur les contrôles d’accès de l’idée associée ; aucune mise à jour d’une idée privée ne doit être exposée à un utilisateur non autorisé. Lorsqu’une mise à jour est publiée sur une idée privée, une notification interne est créée pour chaque membre dont l’invitation est acceptée et non révoquée ; les idées publiques ne génèrent pas de notification d’invité.

Règles métier de `comments` : un commentaire est rattaché soit à une idée (`idea_id` renseigné), soit à une mise à jour de projet (`project_update_id` renseigné), jamais aux deux à la fois. Une contrainte d’intégrité doit garantir qu’exactement une de ces deux références est renseignée. Un commentaire sur une mise à jour hérite des droits d’accès de l’idée à laquelle cette mise à jour appartient. Une réponse (`parent_id`) doit viser un commentaire appartenant au même objet cible (la même idée ou la même mise à jour) ; elle ne peut pas déplacer une discussion d’un objet à l’autre. Les contrôles d’accès sont vérifiés côté serveur à la lecture et à l’écriture.

## Invitations aux idées privées — règles métier validées
- Seuls les comptes déjà inscrits peuvent être invités. L’invitation est nominative et liée au compte du destinataire.
- Le destinataire reçoit une notification interne et peut accepter ou refuser.
- Le créateur peut révoquer l’invitation.
- Une invitation en attente expire après 7 jours sans réponse ; une invitation expirée peut être renvoyée.
- L’expiration de 7 jours concerne la période de réponse : une invitation acceptée donne accès jusqu’à sa révocation. L’accès privé doit vérifier l’acceptation et l’absence de révocation.
- Le modèle doit permettre de réinviter le même compte après expiration sans créer de doublon actif.

## Contributions et besoins — règles métier validées
- Une proposition de contribution peut être liée à un besoin publié (`need_id` renseigné) ou être spontanée (`need_id` nul), tout en restant liée à une idée.
- Un besoin peut recevoir plusieurs propositions de contribution. Son état doit permettre de distinguer un besoin encore ouvert d’un besoin fermé.
- Le créateur peut accepter une proposition et fermer le besoin s’il ne recherche plus d’aide. La fermeture du besoin est une action du créateur, et n’est pas automatique du seul fait de l’acceptation d’une proposition.
- Les règles de statut des propositions et des besoins doivent être appliquées par les services métier et conservées dans l’historique pertinent.

## Profils, réactions et favoris — règles métier validées
- Le profil public expose par défaut le nom d’affichage, la biographie, les compétences, les intérêts et la localisation ; le membre peut masquer ces champs facultatifs individuellement. L’adresse e-mail reste privée par défaut. La photo de profil peut être modifiée ou supprimée par son propriétaire.
- Les profils publics sont visibles par tous les visiteurs, sans authentification préalable.
- Une seule réaction simple est possible par membre et par idée ; elle peut être ajoutée ou retirée. Le compteur est visible sur les idées publiques. Les réactions liées à une idée privée ne doivent produire aucune fuite d’information vers les personnes non autorisées.
- Les favoris sont privés et consultables uniquement par leur propriétaire. Ajouter ou retirer un favori ne notifie pas le créateur et n’entre pas dans le compteur de réactions.

## Identité, authentification et profils — conception détaillée

**Statut :** conception détaillée validée pour le MVP le 2026-12-15 (ID-01 à ID-13, ADR-036). Les règles déjà validées dans les ADR antérieures restent applicables. Les valeurs par défaut d’implémentation sont fixées par ADR-037 ; elles pourront être ajustées si un problème réel apparaît.

### 1. Principes généraux

- L'authentification est gérée exclusivement par le backend.
- Le frontend ne décide jamais seul si un utilisateur est authentifié, actif ou autorisé.
- L'identité de l'utilisateur est déterminée à partir de la session serveur.
- Les rôles et permissions sont vérifiés côté backend à chaque requête protégée.
- Les données personnelles ne sont exposées que lorsque cela est nécessaire et autorisé.
- Les opérations sensibles doivent être protégées contre les tentatives répétées et les accès non autorisés.

### 2. Inscription

Parcours retenu :

1. Le visiteur ouvre le formulaire d'inscription.
2. Il saisit les informations demandées.
3. Le frontend effectue une première validation des champs.
4. Le backend valide à nouveau toutes les données.
5. Le backend vérifie que l'adresse e-mail n'est pas déjà utilisée.
6. Le mot de passe est haché avec Argon2id.
7. Le compte et le profil initial sont créés.
8. Un jeton de vérification est généré.
9. Un e-mail de vérification est envoyé par l'infrastructure locale de test.
10. Le membre confirme son adresse e-mail.
11. Après vérification, le compte passe à l’état `active` ; le membre termine la configuration initiale de son profil (nom d’utilisateur et nom d’affichage) avant d’accéder aux fonctionnalités réservées aux membres.

Champs du formulaire initial :
- Adresse e-mail.
- Mot de passe et confirmation du mot de passe.

Après vérification de l'adresse e-mail, le membre complète obligatoirement la configuration initiale de son profil en choisissant son nom d'utilisateur (`username`) et son nom d'affichage (`display_name`). Le profil initial existe donc avant cette étape, mais le nom d'utilisateur public n'est attribué qu'après vérification. Le nom d'utilisateur doit être unique.

**Règles validées (ID-01 à ID-05) :**
- Le nom d'utilisateur est demandé après vérification de l'adresse e-mail, lors de la configuration initiale du profil.
- Le mot de passe comporte de 12 à 128 caractères. Les espaces et caractères Unicode sont acceptés. Aucune obligation de majuscule, chiffre ou symbole n'est imposée. Le système peut refuser les mots de passe manifestement courants ou compromis si un contrôle local adapté est disponible. Aucun tronquage silencieux n'est autorisé.
- Le mot de passe est haché avec Argon2id.
- Le jeton de vérification est à usage unique et expire après 24 heures. Seule son empreinte est stockée.
- Le renvoi est limité à 3 demandes par heure et par compte et 10 par heure et par IP, avec un délai minimal de 60 secondes entre deux demandes pour un même compte. Chaque nouveau jeton invalide le précédent encore actif.
- Tant que l'adresse n'est pas vérifiée, le compte reste `pending_verification`. Il peut uniquement consulter l'état de vérification, demander un nouveau lien, se déconnecter et, si le parcours est prévu, corriger son adresse. Il ne peut utiliser aucune fonctionnalité réservée aux membres actifs. Les pages publiques restent consultables sans compte.

L'adresse e-mail doit être normalisée avant comparaison et stockage. La contrainte d'unicité doit être garantie en base de données.

### 3. Connexion

Parcours proposé :

1. Le membre saisit son adresse e-mail et son mot de passe.
2. Le backend recherche le compte correspondant.
3. Le backend vérifie le mot de passe avec Argon2id.
4. Le backend vérifie l'état du compte et les conditions d'accès.
5. Si les vérifications réussissent, une session serveur est créée.
6. Le navigateur reçoit un cookie de session sécurisé.
7. Le frontend récupère les informations du membre connecté depuis l'API.

Les réponses d'erreur ne doivent pas révéler si une adresse e-mail existe ou non.

### 4. Déconnexion

- Le frontend demande la déconnexion au backend.
- Le backend invalide la session côté serveur.
- Le cookie de session est expiré.
- Le frontend efface les données privées mises en cache.
- L'utilisateur est redirigé vers une page publique.

Une simple suppression du cookie côté navigateur ne remplace pas l'invalidation de la session côté serveur.

### 5. Sessions

Les règles suivantes sont déjà validées :

- Durée maximale d'inactivité : 1 heure.
- Durée absolue maximale : 12 heures à compter de la connexion.
- Une activité peut renouveler l'expiration d'inactivité, sans dépasser l'échéance absolue.
- Une session expirée ou invalide ne permet plus d'accéder aux routes protégées.
- La déconnexion invalide la session côté serveur.
- Aucun mécanisme « Se souvenir de moi » n'est prévu dans le MVP.

| Champ | Description |
|---|---|
| id | Identifiant interne UUID |
| user_id | Compte associé |
| token_hash | Empreinte du jeton de session |
| created_at | Date de création |
| last_seen_at | Dernière activité |
| idle_expires_at | Échéance d'inactivité |
| absolute_expires_at | Échéance absolue |
| revoked_at | Date d'invalidation, nullable |

Le navigateur reçoit uniquement un identifiant de session opaque et aléatoire. Le serveur conserve une empreinte du secret de session plutôt que le secret brut.

### 6. Vérification de l'adresse e-mail

- Le jeton est généré aléatoirement et associé à un compte.
- Seule son empreinte est conservée en base.
- Le jeton ne peut être utilisé qu'une seule fois.
- Le jeton devient inutilisable après expiration de 24 heures.
- Une vérification réussie renseigne `email_verified_at` et fait passer le compte à `active`.
- Après vérification, le membre doit terminer la configuration initiale du profil avant d’accéder aux fonctionnalités réservées aux membres.
- Un jeton déjà utilisé, expiré ou inconnu est refusé.
- Les réponses ne doivent pas exposer d'informations sensibles sur les comptes.

### 7. Réinitialisation du mot de passe

Parcours proposé :

1. Le membre demande une réinitialisation.
2. Le backend répond avec un message générique, que le compte existe ou non.
3. Si un compte correspondant existe, un jeton temporaire est généré.
4. Le jeton est transmis par e-mail.
5. Le membre ouvre le lien et saisit un nouveau mot de passe.
6. Le backend vérifie le jeton et sa validité.
7. Le nouveau mot de passe est haché avec Argon2id.
8. Le jeton est marqué comme utilisé.
9. Toutes les sessions actives du compte sont invalidées côté serveur.
10. Le membre doit se reconnecter avec son nouveau mot de passe.

**Règles validées (ID-06 à ID-08) :** le jeton de réinitialisation est à usage unique et expire après 1 heure ; seule son empreinte est stockée ; une nouvelle demande invalide le jeton précédent encore actif. Les demandes sont limitées à 3 par heure et par adresse e-mail et 10 par heure et par IP, avec un délai minimal de 60 secondes entre deux demandes pour une même adresse. La réponse ne révèle jamais si l'adresse existe. Après une réinitialisation réussie, toutes les sessions sont invalidées. Cette décision concerne la récupération par e-mail. Pour un changement de mot de passe depuis une session authentifiée, les autres sessions sont invalidées et la session courante est conservée après rotation de son identifiant (ADR-037).

### 8. Modèle de données complémentaire

| Table | Champs principaux | Rôle |
|---|---|---|
| user_sessions | id, user_id, token_hash, created_at, last_seen_at, idle_expires_at, absolute_expires_at, revoked_at | Gestion des sessions |
| email_verification_tokens | id, user_id, token_hash, created_at, expires_at, used_at | Vérification des e-mails |
| password_reset_tokens | id, user_id, token_hash, created_at, expires_at, used_at | Réinitialisation des mots de passe |

Contraintes :
- `users.email` doit être unique après normalisation.
- `profiles.username` doit être unique lorsqu’il est attribué après vérification de l’adresse e-mail ; la configuration initiale du profil doit être terminée avant l’accès aux fonctionnalités membre.
- Un jeton ne doit être utilisable qu'une seule fois.
- Les jetons expirés ou consommés ne doivent plus être acceptés.
- Une session révoquée ne doit jamais être réutilisable.
- Les jetons ne doivent jamais être stockés en clair.

### 9. États du compte

Les rôles globaux existants restent `member`, `moderator` et `admin`.

**Règle validée (ID-09) :**
- `pending_verification` : adresse e-mail non vérifiée ; accès limité au parcours de vérification.
- `active` : compte vérifié et utilisable selon son rôle.
- `suspended` : compte temporairement suspendu ; accès aux fonctions membre bloqué.
- `deletion_pending` : demande de suppression en cours de traitement ; accès membre bloqué.

Les états sont distincts des rôles globaux `member`, `moderator` et `admin`. La vérification fait passer le compte à `active`. La réactivation d’un compte suspendu le remet à `active` si son adresse est vérifiée. Les durées et modalités détaillées de suppression restent régies par la politique de suppression existante et ne sont pas redéfinies ici.

### 10. Profils

| Champ | Règle |
|---|---|
| username | Identifiant public unique |
| display_name | Nom affiché |
| bio | Biographie facultative |
| location | Localisation facultative |
| avatar_path | Chemin interne de la photo |
| skills | Compétences associées |
| interests | Centres d'intérêt associés |

Les règles de visibilité déjà validées restent applicables.

### 11. Compétences et centres d'intérêt

- Les compétences et centres d'intérêt sont gérés à partir de valeurs structurées.
- Une même compétence peut être associée à plusieurs membres.
- Un membre peut posséder plusieurs compétences et centres d'intérêt.
- Les associations sont enregistrées dans des tables de liaison.
- **Règle validée (ID-10) :** un membre peut proposer une nouvelle compétence lorsqu’elle n’existe pas dans le référentiel ; la proposition reste en attente et seul un administrateur peut la valider ou la refuser. Une compétence validée devient disponible dans le référentiel commun. Les membres ne peuvent pas ajouter directement une compétence active.
- **Règle validée (ID-11) :** aucune note ni aucun niveau de maîtrise n’est enregistré dans le MVP ; une compétence est simplement associée ou non au profil. Les centres d’intérêt sont également de simples associations.

### 12. Photo de profil

- Formats autorisés : JPEG, PNG et WebP.
- Taille maximale : 5 Mo.
- Dimensions maximales : 2 560 × 2 560 pixels.
- Stockage local.
- Vérification du type réel du fichier côté backend.
- Génération d'un nom de fichier interne non prévisible.
- Suppression immédiate de l'ancien fichier lors d'un remplacement ou d'une suppression volontaire.

### 13. Autorisations

| Action | Visiteur | Membre | Modérateur | Administrateur |
|---|---:|---:|---:|---:|
| Consulter un profil public | Oui | Oui | Oui | Oui |
| Modifier son profil | Non | Oui | Oui | Oui |
| Consulter son espace personnel | Non | Oui | Oui | Oui |
| Modifier le profil d'un autre membre | Non | Non | Non | Selon les permissions administratives |
| Gérer les rôles | Non | Non | Non | Oui |
| Consulter les journaux d'audit | Non | Non | Non | Oui |

### 14. Sécurité complémentaire

- Utiliser Argon2id pour les mots de passe.
- Utiliser des cookies `HttpOnly`, `Secure` et `SameSite`.
- Appliquer la protection CSRF aux requêtes de mutation.
- Ne jamais placer de jeton sensible dans `localStorage`.
- Limiter les tentatives de connexion.
- Limiter les demandes de vérification et de réinitialisation.
- Ne jamais révéler si un compte existe dans les réponses publiques de récupération.
- Journaliser les opérations sensibles sans enregistrer les mots de passe, jetons ou secrets.

### 15. Tests attendus

- Inscription valide, e-mail ou nom d'utilisateur déjà utilisé, données invalides et tentative répétée.
- Connexion valide, mot de passe incorrect, compte non vérifié ou suspendu.
- Session expirée après inactivité ou après 12 heures, déconnexion et ancien cookie réutilisé.
- Vérification valide ou jeton expiré, déjà utilisé ou inconnu.
- Réinitialisation valide ou invalide, réutilisation consommée et invalidation des sessions.
- Consultation publique, masquage individuel, non-exposition de l'e-mail et modification du profil personnel.
- Téléversement valide ou rejeté, suppression immédiate de l'ancienne photo et contrôles des permissions.

## Statuts d’idée et modération encadrée — règles métier validées
- Le créateur peut choisir librement n’importe lequel des six statuts pour une idée non archivée.
- Une idée archivée peut être restaurée par le créateur en Ouverte ou En cours.
- Un modérateur peut modifier le statut d’une idée uniquement dans le cadre du traitement d’un signalement : motif obligatoire, journalisation dans `audit_logs`, notification du créateur, et uniquement vers En pause ou Archivée. Le créateur peut restaurer le statut selon les règles ci-dessus.
- Toute autre intervention d’un modérateur sur le statut reste hors périmètre tant qu’une décision complémentaire ne l’a pas validée.

## Modération des contenus et des comptes — règles métier validées
- Un modérateur peut masquer temporairement un contenu problématique et suspendre temporairement un compte, dans le cadre de ses permissions de modération.
- Chaque action de masquage ou de suspension exige un motif et produit une entrée dans `audit_logs`.
- Une action temporaire doit avoir une échéance (`expires_at`) et cesser automatiquement à cette échéance. Le modérateur peut également lever une mesure avant son échéance ; cette levée est journalisée.
- Durées autorisées pour le masquage et la suspension : 1, 3, 7, 14 ou 30 jours ; durée par défaut : 7 jours ; maximum : 30 jours par mesure. Les contenus masquables sont : idée, commentaire, mise à jour de projet, suggestion, besoin et proposition de contribution.
- La suspension temporaire par un modérateur ne donne pas à celui-ci les permissions administratives de réactivation, suppression ou changement de rôle d’un compte.

## Gestion des comptes par l’administrateur — règles métier validées
- L’administrateur peut consulter la liste des comptes, suspendre, réactiver, supprimer un compte et modifier son rôle global.
- La suppression d’un compte applique la politique de conservation : désactivation du profil public et suppression ou anonymisation des données personnelles selon les obligations applicables.
- Chaque action administrative est journalisée et n’expose pas de données personnelles superflues.

## Suppression et conservation — règles métier validées
- **Compte :** une demande de suppression entraîne la désactivation du profil public et la suppression ou l’anonymisation des données personnelles selon les obligations applicables. Les modalités techniques exactes et les éventuelles données devant être conservées restent à préciser. La photo de profil du compte supprimé est supprimée immédiatement.
- **Idée :** seul son créateur peut demander sa suppression. L’idée et tous ses contenus associés (commentaires, mises à jour, propositions de contribution, notifications et historiques associés) deviennent immédiatement invisibles aux utilisateurs ; toutes les invitations liées à l’idée sont révoquées. Seules les traces strictement nécessaires peuvent être conservées avec un accès restreint, notamment certains éléments d’audit ou l’historique d’une contribution déjà acceptée. Les autres durées de conservation des données personnelles restent soumises à une vérification des obligations applicables. Les fichiers téléversés associés à l’idée ou à ses contenus deviennent immédiatement inaccessibles aux utilisateurs, sont conservés temporairement pendant 30 jours à compter de la suppression du contenu associé, puis supprimés définitivement, sauf obligation de conservation applicable.
- **Commentaire :** son auteur peut le supprimer. Une indication neutre peut être conservée si elle est nécessaire à la compréhension des réponses.
- **Contribution :** chaque participant peut retirer sa proposition avant son acceptation. Après acceptation, l’historique nécessaire aux parties est préservé ; les modalités de suppression/anonymisation des données personnelles restent soumises aux obligations applicables.
- **Mise à jour de projet :** le créateur de l’idée peut supprimer ses mises à jour ; elles disparaissent de la page de l’idée. Les fichiers téléversés associés à un contenu supprimé suivent la règle de conservation temporaire de 30 jours décrite ci-dessus.
- **Photo de profil :** lorsqu’un membre supprime volontairement sa photo ou la remplace, l’ancien fichier est supprimé immédiatement. La photo du compte est également supprimée immédiatement lorsque le compte est supprimé. La règle des 30 jours applicable aux fichiers associés aux contenus supprimés ne s’applique pas aux photos de profil.
- **Signalement et modération :** conserver un historique à accès restreint aux administrateurs autorisés. Les journaux sont consultables uniquement par les administrateurs, conservés 12 mois à compter de leur création, puis purgés, sauf incident en cours ou obligation de conservation applicable.
- Pour les fichiers téléversés associés à un contenu supprimé, la durée métier validée est de 30 jours à compter de la suppression du contenu, avant suppression définitive, sauf obligation de conservation applicable. La purge est exécutée automatiquement une fois par jour par une tâche planifiée ; aucun traitement de sauvegarde n’est prévu dans le MVP.
- Les durées opérationnelles des journaux, signalements et fichiers sont fixées ci-dessus. Les modalités de suppression/anonymisation des données personnelles d’un compte restent à vérifier avant une exploitation réelle.

## Contraintes importantes
- `users.email` unique, normalisé.
- `profiles.username` unique.
- Les champs facultatifs du profil (nom d’affichage, biographie, compétences, intérêts et localisation) disposent de préférences de visibilité ; l’e-mail reste privé par défaut.
- `idea_likes` clé unique `(idea_id, user_id)` ; une seule réaction simple par membre et par idée.
- `idea_bookmarks` clé unique `(idea_id, user_id)` ; la liste des favoris est accessible uniquement à son propriétaire.
- `idea_invitations` unique par idée et utilisateur invité, avec réinvitation contrôlée.
- Chaque commentaire doit cibler exactement une idée ou une mise à jour (`idea_id` XOR `project_update_id`) ; les deux références ne peuvent être ni toutes deux nulles ni toutes deux renseignées.
- `comments.parent_id`, lorsqu’il est renseigné, doit référencer un commentaire du même objet cible (même idée ou même mise à jour).
- Les montants ne sont requis que pour les contributions rémunérées ; devise explicite.
- Le champ `ideas.status` doit prendre en charge les six statuts validés : `draft` (Brouillon), `open` (Ouverte), `in_progress` (En cours), `paused` (En pause), `completed` (Terminée) et `archived` (Archivée).
- Pour une idée non archivée, le créateur peut librement choisir n’importe lequel des six statuts, sans parcours de transition imposé.
- Une idée au statut `archived` peut être restaurée par son créateur avec le statut `open` ou `in_progress`.
- Le service métier doit appliquer les règles de modification encadrée par les modérateurs (ADR-028) et conserver l’historique des changements de statut.

## Visibilité privée
Une idée privée n’est lisible que par son créateur et les utilisateurs ayant accepté une invitation non révoquée. Une invitation en attente expire après 7 jours sans réponse ; une invitation acceptée reste valable jusqu’à révocation. Toute route qui expose une idée, ses commentaires, suggestions, mises à jour, pièces jointes ou contributions doit appliquer la même règle d'accès.

## Diagramme conceptuel simplifié

```mermaid
erDiagram
    USERS ||--o{ IDEAS : creates
    USERS ||--o{ COMMENTS : writes
    USERS ||--o{ CONTRIBUTIONS : proposes
    USERS ||--o{ SUGGESTIONS : submits
    IDEAS ||--o{ COMMENTS : contains
    IDEAS ||--o{ CONTRIBUTIONS : receives
    IDEAS ||--o{ SUGGESTIONS : receives
    IDEAS ||--o{ IDEA_INVITATIONS : grants
    IDEAS ||--o{ IDEA_NEEDS : defines
    IDEAS ||--o{ PROJECT_UPDATES : tracks
    PROJECT_UPDATES ||--o{ COMMENTS : receives
    USERS ||--o{ NOTIFICATIONS : receives
```

Le schéma SQL détaillé sera produit au début de l'implémentation et versionné avec Alembic.

---

# Contrat API — routes validées (ID-13)

Base : `/api/v1`. Format : JSON. Authentification requise sauf mention contraire. La documentation OpenAPI sera générée par FastAPI.

## Authentification
| Méthode | Route | Accès | Fonction |
|---|---|---|---|
| POST | `/auth/register` | Public | Créer un compte et un profil initial sans nom d’utilisateur |
| POST | `/auth/login` | Public | Ouvrir une session |
| POST | `/auth/logout` | Authentifié | Invalider la session courante |
| GET | `/auth/me` | Authentifié | Récupérer le membre connecté |
| POST | `/auth/verify-email` | Jeton de vérification | Confirmer l'adresse e-mail |
| POST | `/auth/resend-verification` | Public | Demander un nouvel e-mail de vérification |
| POST | `/auth/forgot-password` | Public | Demander une réinitialisation |
| POST | `/auth/reset-password` | Jeton de réinitialisation | Définir un nouveau mot de passe |
| POST | `/auth/change-password` | Authentifié | Modifier le mot de passe courant |
| GET | `/auth/csrf` | Public / session courante si présente | Obtenir le jeton CSRF synchronisé à la session |

La liste des routes d’authentification et de profil ci-dessus est validée (ID-13). Routes de propositions de compétences (ADR-037) : `POST /users/me/skill-proposals` pour soumettre, `GET /users/me/skill-proposals` pour consulter ses propositions, `GET /admin/skill-proposals` pour la file de modération, `POST /admin/skill-proposals/{proposal_id}/approve` pour approuver et `POST /admin/skill-proposals/{proposal_id}/reject` pour refuser. L’accès aux routes `/admin` est réservé aux administrateurs. Seules les propositions `pending` sont décidables ; un motif de refus est obligatoire. Une compétence approuvée rejoint le référentiel commun ; un membre ne peut pas l’activer directement.

## Profils
| Méthode | Route | Accès | Fonction |
|---|---|---|---|
| GET | `/users/me` | Authentifié | Consulter son profil complet |
| PATCH | `/users/me` | Authentifié | Modifier les champs de son profil |
| GET | `/users/{username}` | Public | Consulter uniquement les champs publics |
| POST | `/users/me/avatar` | Authentifié | Ajouter ou remplacer sa photo |
| DELETE | `/users/me/avatar` | Authentifié | Supprimer sa photo |
| GET | `/users/me/skills` | Authentifié | Consulter ses compétences |
| PUT | `/users/me/skills` | Authentifié | Remplacer ses compétences |
| GET | `/users/me/interests` | Authentifié | Consulter ses centres d'intérêt |
| PUT | `/users/me/interests` | Authentifié | Remplacer ses centres d'intérêt |

## Idées
| Méthode | Route | Accès |
|---|---|---|
| GET | `/ideas` | Public, idées publiques seulement |
| POST | `/ideas` | Authentifié |
| GET | `/ideas/{idea_id}` | Public si publique ; sinon créateur/invité |
| PATCH | `/ideas/{idea_id}` | Créateur |
| DELETE | `/ideas/{idea_id}` | Créateur |
| POST | `/ideas/{idea_id}/invitations` | Créateur |
| DELETE | `/ideas/{idea_id}/invitations/{invitation_id}` | Créateur, révocation |
| POST | `/invitations/{invitation_id}/accept` | Destinataire invité |
| POST | `/invitations/{invitation_id}/decline` | Destinataire invité |

## Interactions
| Méthode | Route | Accès |
|---|---|---|
| GET | `/ideas/{idea_id}/comments` | Utilisateur autorisé à voir l'idée (commentaires rattachés à l'idée) |
| POST | `/ideas/{idea_id}/comments` | Authentifié et autorisé à commenter l'idée |
| GET | `/project-updates/{update_id}/comments` | Utilisateur autorisé à consulter l'idée associée à la mise à jour |
| POST | `/project-updates/{update_id}/comments` | Authentifié et autorisé à consulter l'idée associée |
| PATCH | `/comments/{comment_id}` | Auteur du commentaire |
| DELETE | `/comments/{comment_id}` | Auteur du commentaire ; une indication neutre peut être conservée si nécessaire à la compréhension du fil |
| POST | `/ideas/{idea_id}/likes` | Authentifié et autorisé |
| DELETE | `/ideas/{idea_id}/likes/me` | Authentifié |
| POST | `/ideas/{idea_id}/bookmarks` | Authentifié et autorisé |
| DELETE | `/ideas/{idea_id}/bookmarks/me` | Authentifié |
| GET | `/users/me/bookmarks` | Authentifié, propriétaire uniquement |

## Besoins, suggestions et contributions
| Méthode | Route | Accès |
|---|---|---|
| POST | `/ideas/{idea_id}/suggestions` | Authentifié et autorisé |
| PATCH | `/suggestions/{suggestion_id}` | Auteur pour modifier sa suggestion ; créateur de l’idée pour l’examiner, l’accepter ou la refuser |
| POST | `/ideas/{idea_id}/needs` | Créateur |
| PATCH | `/needs/{need_id}` | Créateur, notamment pour fermer le besoin |
| POST | `/ideas/{idea_id}/contributions` | Authentifié et autorisé ; `need_id` facultatif pour une proposition spontanée |
| PATCH | `/contributions/{contribution_id}` | Proposant pour modifier ou retirer sa proposition avant acceptation ; créateur de l’idée pour accepter, refuser ou demander des précisions |
| GET | `/users/me/contributions` | Authentifié |

## Mises à jour de projet
| Méthode | Route | Accès |
|---|---|---|
| POST | `/ideas/{idea_id}/updates` | Créateur ; notifie les invités acceptés si idée privée |
| PATCH | `/updates/{update_id}` | Auteur/créateur de l’idée |
| DELETE | `/updates/{update_id}` | Auteur/créateur de l’idée |

## Notifications, rôles et modération
Les permissions globales sont réparties en trois niveaux : membre, modérateur et administrateur. Les capacités de créateur et de contributeur sont contextuelles.

### Mesures temporaires

Les mesures temporaires sont représentées par `moderation_actions`. `target_type` et `target_id` désignent le contenu ou le compte visé ; `action` distingue au minimum le masquage d’un contenu de la suspension d’un compte ; `reason` conserve le motif ; `expires_at` porte l’échéance ; `lifted_at` permet d’enregistrer une levée anticipée. `actor_id` identifie le modérateur à l’origine de la mesure. Les créations, levées et expirations doivent être traçables dans `audit_logs`. Les contraintes empêchent qu’une mesure soit appliquée à une cible incompatible avec son type d’action.

L’expiration automatique doit rendre le contenu de nouveau visible ou le compte de nouveau actif, sauf si une autre mesure valide s’applique. Une tâche planifiée vérifie les échéances au moins une fois par minute. Les durées autorisées sont 1, 3, 7, 14 ou 30 jours (7 jours par défaut, 30 jours maximum par mesure). Les types de contenus éligibles sont `idea`, `comment`, `project_update`, `suggestion`, `need` et `contribution` ; le backend rejette toute autre valeur.

- Membre : publier, commenter, proposer des contributions et signaler un contenu ou un compte.
- Modérateur : consulter les signalements, masquer temporairement un contenu problématique, suspendre temporairement un compte, et modifier un statut d’idée dans le cadre encadré du traitement d’un signalement (motif obligatoire, journalisation, notification du créateur, statuts cibles En pause ou Archivée).
- Administrateur : toutes les permissions du modérateur, gestion complète des comptes (consultation, suspension, réactivation, suppression, changement de rôle), nomination et retrait des modérateurs, et actions administratives.
- Le créateur conserve la gestion de ses propres idées.
- Aucun accès général ou automatique aux idées privées n'est accordé aux modérateurs.
- Lorsqu'un signalement concerne une idée privée, le modérateur chargé de son examen peut accéder exceptionnellement aux seules informations nécessaires au traitement du signalement. Cet accès ne constitue pas une permission générale de parcourir les idées privées.
- Chaque accès exceptionnel doit produire une entrée dans `audit_logs`. Les journaux sont consultables uniquement par les administrateurs et conservés 12 mois à compter de leur création, puis purgés, sauf incident en cours ou obligation de conservation applicable.

| Méthode | Route | Accès |
|---|---|---|
| GET | `/notifications` | Authentifié |
| PATCH | `/notifications/{id}/read` | Destinataire |
| POST | `/reports` | Authentifié |
| GET | `/admin/reports` | Modérateur ou administrateur |
| PATCH | `/admin/reports/{id}` | Modérateur ou administrateur |
| POST | `/moderation/contents/{content_type}/{content_id}/hide` | Modérateur ou administrateur ; motif et échéance requis |
| POST | `/moderation/users/{user_id}/suspend` | Modérateur ou administrateur ; motif et échéance requis |
| POST | `/moderation/actions/{action_id}/lift` | Modérateur ou administrateur habilité ; levée anticipée journalisée |
| GET | `/admin/users` | Administrateur |
| PATCH | `/admin/users/{id}/status` | Administrateur, suspension/réactivation administrative |
| DELETE | `/admin/users/{id}` | Administrateur, suppression encadrée |
| PATCH | `/admin/users/{id}/role` | Administrateur, changement de rôle |

Les routes de modération ne remplacent pas les routes administratives réservées à l’administrateur. Les requêtes de création d’une mesure transmettent un motif et une échéance ; les règles de validation des échéances (durées minimales/maximales et paliers) restent à décider. La liste des valeurs admises pour `content_type` reste également à valider. Toute opération vérifie côté serveur le rôle de l’acteur, l’existence et le type de la cible, et enregistre l’événement dans `audit_logs`.

## Conventions
- Pagination : `page` et `page_size`, avec une valeur maximale de `page_size` fixée à 50.
- Filtres et tri explicitement documentés.
- Codes : 200, 201, 204, 400, 401, 403, 404, 409, 422, 429, 500.
- Une ressource privée inaccessible doit retourner une réponse qui ne révèle pas son existence à un non-autorisé.
- Les erreurs suivent un format JSON cohérent avec code stable et message localisable côté interface.
- Les routes de mutation doivent être protégées contre les requêtes forgées selon le mécanisme de session retenu.

---

### Structure générale des réponses API — convention validée le 2026-11-27
Les conventions générales suivantes sont validées :

- Les réponses réussies retournent directement le JSON de la ressource, sans enveloppe générique.
- `200 OK` correspond à une réponse réussie avec contenu.
- `201 Created` correspond à une création réussie et retourne la ressource créée.
- `204 No Content` correspond à une opération réussie sans contenu.
- Les listes paginées utilisent les champs `items`, `page`, `page_size` et `total`.
- La taille maximale d'une page est fixée à 50 éléments.
- Le format commun des erreurs utilise `error.code`, `error.message` et `error.details` facultatif.
- Les codes d'erreur sont stables et destinés au traitement frontend.
- Les messages exposés restent généraux et sûrs ; les détails techniques internes et les informations sensibles ne sont jamais retournés.
Les schémas précis des ressources et les contrats propres à chaque endpoint seront définis séparément.

Cette décision valide uniquement la convention générale. Elle ne valide pas les endpoints métier ni leur implémentation.


### Convention d’utilisation des codes HTTP
Les codes HTTP suivants sont retenus comme convention générale de l’API :

| Code | Signification | Utilisation |
|---|---|---|
| `200` | Succès avec contenu | Requête traitée avec une réponse contenant des données |
| `201` | Ressource créée | Création réussie d’une ressource, avec retour de la ressource créée |
| `204` | Succès sans contenu | Opération réussie sans corps de réponse |
| `400` | Requête incorrecte | Requête mal formée ou paramètres incohérents |
| `401` | Non authentifié | Authentification absente, invalide ou expirée |
| `403` | Accès interdit | Utilisateur authentifié, mais non autorisé |
| `404` | Ressource introuvable | Ressource inexistante ou volontairement masquée pour préserver la confidentialité |
| `409` | Conflit | Conflit avec l’état actuel de la ressource ou une règle métier |
| `422` | Données invalides | Données reçues, mais invalides selon le schéma ou les règles de validation |
| `429` | Trop de requêtes | Limite de fréquence dépassée |
| `500` | Erreur interne | Erreur inattendue du serveur, sans exposition des détails techniques |

### Comportement général du frontend

- Une réponse `401` sur une requête protégée déclenche le comportement prévu pour une session expirée.
- Une réponse `403` affiche un message d’accès refusé.
- Une réponse `404` affiche un message de ressource introuvable, sans révéler si une ressource privée existe.
- Une réponse `429` peut contenir l’en-tête `Retry-After`.
- Une réponse `500` affiche un message générique. Les détails techniques restent dans les journaux backend, sans secrets ni données privées inutiles.

Cette convention est générale. Les contrats d’erreur propres à chaque endpoint seront définis séparément.


### Pagination, filtres et tri — conventions validées le 2026-11-27

#### Pagination

Les endpoints de liste utilisent les paramètres de pagination suivants :

- `page` : numéro de page, commençant à 1.
- `page_size` : nombre d'éléments par page.
- La valeur par défaut de `page_size` est fixée à 20.
- La valeur maximale de `page_size` est fixée à 50.

Les paramètres doivent être des entiers positifs. Une valeur invalide ou supérieure à la limite autorisée entraîne une erreur `422 Unprocessable Entity`. Le backend ne corrige pas silencieusement les paramètres invalides.

Une page sans résultat retourne une liste `items` vide.

Le champ `total` représente le nombre total d'éléments correspondant aux filtres appliqués, avant pagination.

#### Filtres

Chaque endpoint de liste définit explicitement les filtres qu'il accepte.

Les filtres sont validés côté backend. Les champs non documentés ne sont pas acceptés.

Les filtres de visibilité et d'autorisation sont appliqués avant le calcul du total et avant la pagination. Aucune donnée privée ne doit être révélée par les résultats, les compteurs ou le nombre de pages.

#### Tri

Chaque endpoint de liste documente :

- les champs autorisés pour le tri ;
- le sens du tri (`asc` ou `desc`) ;
- le tri appliqué par défaut.

Le backend n'accepte pas de champ de tri arbitraire.

Un ordre secondaire stable est ajouté lorsque nécessaire afin de garantir une pagination cohérente lorsque plusieurs éléments possèdent la même valeur de tri.

Ces conventions définissent le comportement commun des listes API. Les filtres et les champs de tri restent spécifiques à chaque endpoint.

### Validation des données d'entrée — convention validée le 2026-11-27

Toutes les données reçues par l'API sont validées côté backend à l'aide des schémas Pydantic.

La validation porte notamment sur :

- la présence des champs obligatoires ;
- les types de données ;
- les formats attendus ;
- les longueurs et limites autorisées ;
- les valeurs admises pour les champs à choix limité ;
- les paramètres de pagination, de filtrage et de tri.

Les champs non prévus par le schéma d'entrée sont rejetés, afin d'éviter que des données inattendues soient acceptées silencieusement.

#### Codes HTTP

- `422 Unprocessable Entity` : données absentes, mal formées ou ne respectant pas le schéma attendu.
- `409 Conflict` : données valides en elles-mêmes, mais incompatibles avec l'état actuel de la ressource ou une règle métier.
- `404 Not Found` : ressource inexistante ou volontairement masquée pour respecter la confidentialité.

#### Erreurs de validation

Les erreurs de validation utilisent le format d'erreur API commun.

Le code technique est stable et permet au frontend de traiter l'erreur. Les détails peuvent identifier le champ concerné et la nature de l'erreur, sans exposer de données sensibles ni de détails internes du backend.

Les messages affichés à l'utilisateur sont localisés par le frontend en français ou en anglais.

Cette convention définit le comportement général de validation. Les contraintes précises de chaque champ sont documentées dans les schémas d'entrée des endpoints concernés.

### Authentification, sessions et protection CSRF — règles validées et propositions

#### Session serveur
- Le backend crée, vérifie et invalide les sessions. L'identité et les rôles fournis par le navigateur ne sont jamais considérés comme fiables.
- Durée d'inactivité : **1 heure**. Durée absolue : **12 heures à compter de la connexion**. Une activité peut renouveler l'expiration d'inactivité, jamais dépasser l'échéance absolue.
- Expiration ou session invalide : `401 Unauthorized`. Déconnexion : `POST /api/v1/auth/logout`, invalidation serveur et expiration du cookie.
- Le frontend efface le cache privé au logout, à l'expiration et au changement de compte ; expiration redirige vers `/login` avec message. Aucun « remember me » dans le MVP.

#### Cookie et CSRF
- Cookie de session : `HttpOnly`, `Secure` en contexte HTTPS, `SameSite=Lax`, chemin `/`, sans jeton de session dans `localStorage`. Pour l'environnement local HTTP, l'exception de configuration doit rester limitée à `localhost` et ne pas être réutilisée en déploiement.
- Jeton CSRF synchronisé à la session : route de lecture `GET /api/v1/auth/csrf`, jeton conservé uniquement en mémoire frontend, envoyé via `X-CSRF-Token` pour `POST`, `PUT`, `PATCH` et `DELETE`. Vérification backend avant mutation ; jeton absent/invalide = `403` avec code d'erreur stable. Le jeton est renouvelé avec la session.
- Vérification de l'en-tête `Origin` pour les mutations lorsque présent ; `GET`, `HEAD` et `OPTIONS` ne modifient pas l'état métier. `SameSite` constitue une défense complémentaire, pas un remplacement du CSRF.

#### Jetons e-mail — règles validées (ADR-036)
- Jeton de vérification e-mail à usage unique valable 24 heures.
- Jeton de réinitialisation du mot de passe à usage unique valable 1 heure.
- Après une réinitialisation par e-mail, toutes les sessions actives du compte sont invalidées. Après un changement de mot de passe depuis une session authentifiée, toutes les autres sessions sont invalidées ; la session courante est conservée avec rotation de son identifiant de session (ADR-037).
- Stocker uniquement une empreinte des jetons ; ne jamais les écrire dans les logs. Une nouvelle demande invalide le jeton précédent encore actif. Les réponses de demande de réinitialisation ne révèlent pas si l'adresse existe.

### Limitation de débit — seuils validés pour le MVP (ADR-036)

Les seuils ci-dessous sont validés (ID-12) comme valeurs initiales du MVP. La limitation est appliquée côté backend, par combinaison IP et identifiant normalisé lorsqu'il existe. Les compteurs restent locaux au service ; aucune dépendance externe ou service cloud n'est proposée.

| Route / famille | Limite validée | Réponse |
|---|---:|---|
| Connexion | 5 échecs / 15 min par IP + identifiant | 429, `Retry-After` ; pas de verrouillage permanent du compte |
| Demande de réinitialisation | 3 / heure par adresse ; 10 / heure par IP ; délai minimal 60 s par adresse | 429 ou réponse générique anti-enumeration selon le contexte |
| Renvoi de vérification e-mail | 3 / heure par compte ; 10 / heure par IP ; délai minimal 60 s par compte | 429 |
| Inscription | 5 / heure par IP | 429 |
| API authentifiée générale | 120 requêtes / minute / compte et IP | 429 |
| Création de signalement | 10 / heure / compte | 429 |

La règle générale validée est de retourner le format d'erreur commun et, si connu, `Retry-After` lorsque la limite est dépassée (`429 Too Many Requests`). Les comptes ne sont pas verrouillés définitivement après des échecs de connexion. Les réponses publiques de vérification et de récupération ne révèlent pas l’existence d’un compte. Les validations de jetons e-mail sont limitées à 5 échecs invalides par IP sur une fenêtre glissante de 15 minutes. Le dépassement renvoie `429` avec `Retry-After` si disponible. Un échec ne consomme pas et n’invalide pas le jeton valide du destinataire ; un jeton reste à usage unique et soumis à son expiration. Cette valeur est le défaut MVP (ADR-037).

### Taille des requêtes

- Corps JSON : **1 MiB maximum** ; dépassement = `413 Payload Too Large`, rejet avant logique métier.
- Téléversement : limites spécifiques de l'ADR-023 (JPEG/PNG/WebP, 5 Mo, 2 560 × 2 560 pixels) ; la limite de requête multipart doit permettre l'enveloppe multipart sans dépasser une marge documentée.
- Les limites sont vérifiées côté serveur et ne remplacent pas la validation de contenu.

### Journalisation, audit et configuration

- Audit métier/sécurité : actions de modération/administration, changements de rôles, accès exceptionnel aux idées privées et événements de suppression/révocation sensibles. Champs minimaux : horodatage, acteur et rôle au moment de l'action, action, cible, résultat et motif lorsqu'il est obligatoire.
- Journaux d'audit : consultation réservée aux administrateurs ; conservation 12 mois après création, puis purge, sauf incident en cours ou obligation applicable, avec justification et accès restreint. Signalements : 12 mois après clôture (ADR-033).
- Logs techniques distincts des journaux d'audit ; durée de rétention locale de référence : 30 jours, rotation automatique. Ne jamais journaliser mots de passe, cookies, jetons CSRF, jetons de réinitialisation, secrets ni contenu intégral privé.
- Secrets par variables d'environnement et `.env` ignoré par Git ; `.env.example` sans secret. Les secrets compromis sont renouvelés. Les variables exactes seront documentées dans le guide d'installation.
- Le stockage et le format de logs doivent rester simples et locaux ; aucun service de collecte cloud.


# Sécurité

## Objectifs
Protéger les comptes, les contenus privés, les invitations, les propositions de collaboration et les fichiers téléversés.

## Sécurité des comptes — compléments

- Les jetons de vérification et de réinitialisation sont générés avec un générateur cryptographiquement sûr.
- Seule l'empreinte du jeton est conservée en base.
- Les jetons sont à usage unique et expirent.
- Les réponses de récupération de compte ne révèlent pas l'existence d'une adresse e-mail.
- Les sessions sont invalidées côté serveur lors de la déconnexion.
- L'invalidation des sessions existantes après réinitialisation du mot de passe reste à valider.
- Les contrôles d'autorisation sont appliqués côté backend à chaque requête.
- Les champs privés d'un profil ne sont pas transmis dans les réponses publiques.
- Les opérations sensibles sont journalisées sans enregistrer les secrets d'authentification.
- Les durées proposées (24 heures pour la vérification e-mail et 1 heure pour la réinitialisation) et les limites anti-abus proposées dans la section précédente restent à valider avant implémentation.

## Authentification
- Hacher les mots de passe avec Argon2id ; ne jamais stocker les mots de passe en clair.
- Utiliser des cookies de session `HttpOnly`, `Secure` et `SameSite`, avec protection CSRF pour les requêtes de mutation.
- Ne pas stocker de jetons sensibles dans `localStorage`.
- Prévoir vérification d’e-mail et réinitialisation sécurisée par jeton temporaire à usage unique.
- Ajouter une limitation des tentatives de connexion et une limitation de débit sur les routes sensibles.
- Utiliser Mailpit, lancé localement avec Docker, pour intercepter les e-mails de test (vérification et réinitialisation).

## Autorisation
- Appliquer les permissions côté serveur à chaque requête.
- Tester les accès horizontaux entre comptes.
- Protéger toutes les sous-ressources d'une idée privée.
- Révoquer immédiatement une invitation révoquée.
- Ne pas faire confiance aux identifiants ou rôles envoyés par le navigateur.

## Données et API
- Validation stricte des entrées.
- Requêtes paramétrées via ORM.
- CORS limité aux origines locales attendues.
- Limitation de taille des requêtes.
- Journalisation sans secrets ni données privées inutiles.
- Gestion des erreurs sans trace technique exposée en production.

## Téléversements
- Formats d’image autorisés : JPEG, PNG et WebP.
- Taille maximale : 5 Mo par image.
- Dimensions maximales : 2 560 × 2 560 pixels.
- Vérification du type réel, de la taille et des dimensions, sans se fier uniquement à l’extension.
- Nom de fichier généré côté serveur.
- Stockage hors répertoire exécutable.
- Pas de SVG arbitraire ou de fichiers exécutables dans le MVP.

## Exploitation locale
- `.env` non versionné ; secrets aléatoires et uniques, jamais publiés sur GitHub.
- PostgreSQL publié uniquement sur `127.0.0.1:5432` selon ADR-035 ; aucune exposition sur toutes les interfaces réseau.
- Aucun système de sauvegarde/restauration n’est prévu ni développé dans le MVP (ADR-034).
- Dépendances maintenues et mises à jour ; analyse des dépendances dans le pipeline CI.

## Purge et conservation
- Les fichiers associés à un contenu supprimé sont inaccessibles immédiatement et supprimés définitivement 30 jours après la suppression du contenu.
- Une tâche planifiée quotidienne exécute la purge des fichiers arrivés à échéance ; les erreurs sont journalisées et réessayées lors du cycle suivant.
- Les photos de profil supprimées ou remplacées sont supprimées immédiatement.
- Les journaux d’audit sont accessibles uniquement aux administrateurs et conservés 12 mois après leur création.
- Les signalements sont conservés 12 mois après leur clôture.
- Une conservation plus longue n’est possible que pour un incident en cours ou une obligation applicable, avec accès restreint et justification enregistrée.

## Références
- OWASP ASVS : https://owasp.org/www-project-application-security-verification-standard/
- OWASP Cheat Sheet Series : https://cheatsheetseries.owasp.org/
- FastAPI Security : https://fastapi.tiangolo.com/tutorial/security/

---

# Standards de développement

## Principes généraux
- Code lisible, simple et typé.
- Éviter la duplication.
- Fonctions et composants de responsabilité limitée.
- Validation serveur systématique.
- Logique métier isolée des routes HTTP et composants UI.
- Toute règle d'autorisation doit être testée.

## Python
- Type hints.
- Pydantic pour les entrées/sorties.
- SQLAlchemy pour l'accès aux données.
- Ruff pour lint et formatage.
- Pytest pour les tests.
- Secrets et configuration via variables d'environnement.

## TypeScript / React
- TypeScript strict.
- Composants fonctionnels.
- Éviter `any`.
- Types API centralisés ou générés depuis OpenAPI lorsque la stratégie sera décidée.
- État serveur séparé de l'état UI.
- Vitest et Testing Library.
- ESLint et Prettier.

## Git
- Dépôt public sous licence MIT pour le code logiciel uniquement.
- Contributions externes par Pull Request ; chaque contribution est examinée avant intégration dans la branche principale.
- Branches courtes et commits Conventional Commits.
- Ne jamais committer `.env`, secrets, bases locales, fichiers personnels ou données réelles.

## Documentation
Toute modification d'API, de modèle de données, de permissions ou de parcours doit mettre à jour les documents correspondants.