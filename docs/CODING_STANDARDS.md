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
- Branches courtes.
- Pull requests décrivant le changement et les tests.
- Commits Conventional Commits.
- Ne jamais committer `.env`, secrets, bases locales ou fichiers utilisateurs.

## Documentation
Toute modification d'API, de modèle de données, de permissions ou de parcours doit mettre à jour les documents correspondants.
