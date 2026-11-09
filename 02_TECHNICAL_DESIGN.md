# IdeaBoard — Technical Design

**Version :** 2.6 | **Date :** 2026-11-08 | **Statut :** règles métier principales validées ; initialisation du MVP autorisée après remplacement du pack documentaire.

Ce document regroupe architecture, base de données, API, sécurité et standards. Les propositions techniques sont des bases de conception, pas une autorisation de commencer le développement. Les versions exactes seront choisies après vérification de compatibilité.

# Architecture technique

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

Les versions exactes seront figées lors de l’initialisation, après vérification de leur compatibilité.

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
- application installée et exécutée sur l’ordinateur Windows de développement ;
- frontend et API accessibles sur `localhost` par défaut ;
- PostgreSQL via Docker Compose ;
- stockage des fichiers sur volume local ;
- accès depuis d’autres appareils du réseau local envisageable ultérieurement, mais non activé par défaut.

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

# Contrat API — proposition

Base : `/api/v1`. Format : JSON. Authentification requise sauf mention contraire. La documentation OpenAPI sera générée par FastAPI.

## Authentification
| Méthode | Route | Accès |
|---|---|---|
| POST | `/auth/register` | Public |
| POST | `/auth/login` | Public |
| POST | `/auth/logout` | Authentifié |
| POST | `/auth/verify-email` | Jeton de vérification |
| POST | `/auth/forgot-password` | Public |
| POST | `/auth/reset-password` | Jeton de réinitialisation |

## Profils
| Méthode | Route | Accès |
|---|---|---|
| GET | `/users/me` | Authentifié |
| PATCH | `/users/me` | Authentifié |
| GET | `/users/{username}` | Public, champs publics uniquement ; profils visibles par tous les visiteurs |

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

# Sécurité

## Objectifs
Protéger les comptes, les contenus privés, les invitations, les propositions de collaboration et les fichiers téléversés.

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
- PostgreSQL non exposé inutilement sur le réseau.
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