# Modèle de données

## Principes
- Clés primaires UUID.
- Horodatages stockés en UTC.
- Contraintes et index en base, pas uniquement dans le code.
- Suppression logique uniquement lorsqu'elle est nécessaire à l'audit ou à la modération ; politique à préciser par entité.
- Les contenus privés doivent être protégés par les requêtes et contrôles d'accès.

## Tables proposées

| Table | Champs principaux |
|---|---|
| users | id, email, password_hash, email_verified_at, status, created_at |
| profiles | user_id, username, display_name, bio, location, avatar_path |
| skills | id, name, slug |
| user_skills | user_id, skill_id, level |
| categories | id, name_fr, name_en, slug |
| ideas | id, creator_id, category_id, title, summary, description, visibility, status, created_at, updated_at |
| idea_tags | idea_id, tag_id |
| tags | id, name, slug |
| idea_needs | id, idea_id, contribution_type, description, status |
| idea_invitations | id, idea_id, invited_user_id, invited_by, status, expires_at, created_at |
| comments | id, idea_id, author_id, parent_id, body, created_at, updated_at |
| idea_likes | idea_id, user_id, created_at |
| idea_bookmarks | idea_id, user_id, created_at |
| suggestions | id, idea_id, author_id, title, description, status, reviewed_at |
| contributions | id, idea_id, need_id, contributor_id, description, compensation_type, amount_min, amount_max, currency, status |
| contribution_events | id, contribution_id, actor_id, old_status, new_status, note, created_at |
| project_updates | id, idea_id, author_id, title, body, created_at |
| notifications | id, recipient_id, type, payload, read_at, created_at |
| reports | id, reporter_id, target_type, target_id, reason, details, status, created_at |
| moderation_actions | id, moderator_id, target_type, target_id, action, reason, created_at |

## Contraintes importantes
- `users.email` unique, normalisé.
- `profiles.username` unique.
- `idea_likes` clé unique `(idea_id, user_id)`.
- `idea_bookmarks` clé unique `(idea_id, user_id)`.
- `idea_invitations` unique par idée et utilisateur invité, avec réinvitation contrôlée.
- `comments.parent_id` doit référencer un commentaire de la même idée.
- Les montants ne sont requis que pour les contributions rémunérées ; devise explicite.
- Les transitions de statut sont validées par le service métier.

## Visibilité privée
Une idée privée n'est lisible que par son créateur et les utilisateurs possédant une invitation active. Une invitation doit être révocable et expirable. Toute route qui expose une idée, ses commentaires, suggestions, mises à jour, pièces jointes ou contributions doit appliquer la même règle d'accès.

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
    USERS ||--o{ NOTIFICATIONS : receives
```

Le schéma SQL détaillé sera produit au début de l'implémentation et versionné avec Alembic.
