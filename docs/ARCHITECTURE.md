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

Les versions exactes seront figées lors de l'initialisation, après vérification de leur compatibilité.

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
- frontend sur `localhost`;
- API sur `localhost`;
- PostgreSQL via Docker Compose;
- stockage des fichiers sur volume local.

Aucun déploiement public n'est prévu pour cette version. Les paramètres de sécurité doivent néanmoins éviter les secrets par défaut et les configurations permissives.
