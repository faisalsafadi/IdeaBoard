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
| GET | `/users/{username}` | Public, champs publics uniquement |

## Idées
| Méthode | Route | Accès |
|---|---|---|
| GET | `/ideas` | Public, idées publiques seulement |
| POST | `/ideas` | Authentifié |
| GET | `/ideas/{idea_id}` | Public si publique ; sinon créateur/invité |
| PATCH | `/ideas/{idea_id}` | Créateur |
| DELETE | `/ideas/{idea_id}` | Créateur |
| POST | `/ideas/{idea_id}/invitations` | Créateur |
| DELETE | `/ideas/{idea_id}/invitations/{invitation_id}` | Créateur |

## Interactions
| Méthode | Route | Accès |
|---|---|---|
| GET | `/ideas/{idea_id}/comments` | Utilisateur autorisé à voir l'idée |
| POST | `/ideas/{idea_id}/comments` | Authentifié et autorisé |
| POST | `/ideas/{idea_id}/likes` | Authentifié et autorisé |
| DELETE | `/ideas/{idea_id}/likes/me` | Authentifié |
| POST | `/ideas/{idea_id}/bookmarks` | Authentifié et autorisé |
| DELETE | `/ideas/{idea_id}/bookmarks/me` | Authentifié |

## Suggestions et contributions
| Méthode | Route | Accès |
|---|---|---|
| POST | `/ideas/{idea_id}/suggestions` | Authentifié et autorisé |
| PATCH | `/suggestions/{suggestion_id}` | Auteur ou créateur selon action |
| POST | `/ideas/{idea_id}/contributions` | Authentifié et autorisé |
| PATCH | `/contributions/{contribution_id}` | Proposant ou créateur selon action |
| GET | `/users/me/contributions` | Authentifié |

## Notifications et modération
| Méthode | Route | Accès |
|---|---|---|
| GET | `/notifications` | Authentifié |
| PATCH | `/notifications/{id}/read` | Destinataire |
| POST | `/reports` | Authentifié |
| GET | `/admin/reports` | Modérateur |
| PATCH | `/admin/reports/{id}` | Modérateur |

## Conventions
- Pagination : `limit` et `cursor` ou `page` et `page_size` ; une convention unique sera retenue à l'implémentation.
- Filtres et tri explicitement documentés.
- Codes : 200, 201, 204, 400, 401, 403, 404, 409, 422, 429, 500.
- Une ressource privée inaccessible doit retourner une réponse qui ne révèle pas son existence à un non-autorisé.
- Les erreurs suivent un format JSON cohérent avec code stable et message localisable côté interface.
- Les routes de mutation doivent être protégées contre les requêtes forgées selon le mécanisme de session retenu.
