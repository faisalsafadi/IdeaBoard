# Arborescence cible du dépôt

Cette arborescence prépare l'organisation des sources. Les répertoires sont volontairement vides : aucun code applicatif n'a été commencé avant validation.

```text
ideaboard/
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── features/
│   │   │   ├── auth/
│   │   │   ├── ideas/
│   │   │   ├── comments/
│   │   │   ├── suggestions/
│   │   │   ├── contributions/
│   │   │   ├── notifications/
│   │   │   ├── profile/
│   │   │   └── admin/
│   │   ├── hooks/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── services/
│   │   └── types/
│   └── tests/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── repositories/
│   │   └── services/
│   ├── migrations/
│   └── tests/
├── docs/
├── screenshots/
├── .github/workflows/
├── .env.example
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── TREE.md
└── docker-compose.yml (à créer après validation)
```

Les fichiers de configuration d'application, Docker et CI seront ajoutés pendant la phase d'initialisation, après validation de cette conception.
