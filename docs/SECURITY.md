# Sécurité

## Objectifs
Protéger les comptes, les contenus privés, les invitations, les propositions de collaboration et les fichiers téléversés.

## Authentification
- Hacher les mots de passe avec Argon2id ou un mécanisme maintenu et correctement paramétré.
- Ne jamais stocker les mots de passe en clair.
- Prévoir vérification d'e-mail et réinitialisation sécurisée.
- Choisir explicitement le mécanisme de session avant le développement : cookies sécurisés avec protection CSRF, ou jetons correctement gérés. Éviter de stocker des jetons sensibles dans `localStorage`.
- Ajouter limitation de débit aux routes sensibles.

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
- Liste blanche des types autorisés.
- Vérification du type réel, de la taille et des dimensions si image.
- Nom de fichier généré côté serveur.
- Stockage hors répertoire exécutable.
- Pas de SVG arbitraire ou de fichiers exécutables dans le MVP.

## Exploitation locale
- `.env` non versionné.
- Secrets aléatoires et uniques.
- PostgreSQL non exposé inutilement sur le réseau.
- Sauvegardes locales et procédure de restauration documentées.
- Dépendances maintenues et mises à jour.
- Dépendances analysées dans le pipeline CI.

## Références
- OWASP ASVS : https://owasp.org/www-project-application-security-verification-standard/
- OWASP Cheat Sheet Series : https://cheatsheetseries.owasp.org/
- FastAPI Security : https://fastapi.tiangolo.com/tutorial/security/
