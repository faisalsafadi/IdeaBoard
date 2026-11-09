# Stratégie de tests

## Backend — Pytest
- Tests unitaires des règles métier et transitions de statut.
- Tests d'intégration API avec base de test isolée.
- Tests d'autorisation pour chaque ressource.
- Tests de confidentialité des idées privées.
- Tests des invitations expirées et révoquées.
- Tests de validation et de contraintes de base.
- Tests de signalement et modération.

## Frontend — Vitest et Testing Library
- Rendu des composants.
- Formulaires et validations.
- Navigation et états d'erreur.
- Bascule FR/EN.
- Bascule clair/sombre.
- Affichage conditionnel selon les permissions retournées par l'API.

## End-to-end — Playwright
Scénarios critiques :
1. Inscription et connexion.
2. Création et modification d'une idée publique.
3. Création d'une idée privée.
4. Invitation d'un membre.
5. Refus d'accès d'un compte non invité, y compris accès direct à l'URL.
6. Commentaire et suggestion.
7. Proposition bénévole.
8. Proposition rémunérée sans paiement.
9. Acceptation et refus par le créateur.
10. Signalement d'un contenu.

## Qualité
- Lancer les tests automatiquement dans GitHub Actions.
- Échouer le pipeline en cas de tests critiques en échec.
- Ajouter formatage et linting.
- Ne pas utiliser de données réelles dans les tests.
- Les tests de permissions privées sont bloquants avant toute version.
