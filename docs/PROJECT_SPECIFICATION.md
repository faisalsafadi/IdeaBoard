# Spécification produit — IdeaBoard

## 1. Objectif

Construire un MVP web responsive, bilingue et utilisable localement permettant de publier des idées, échanger des suggestions et organiser des propositions de contribution.

## 2. Périmètre MVP

### Inclus
- Création de compte, connexion et déconnexion.
- Profil utilisateur avec biographie, compétences, intérêts et liens facultatifs.
- Création, consultation, modification et suppression d'idées par leur créateur.
- Visibilité publique ou privée.
- Invitations nominatives à une idée privée, révocables par le créateur.
- Fil public et pages de découverte.
- Catégories, tags, recherche et filtres.
- Commentaires et réponses.
- Réactions et favoris.
- Suggestions d'amélioration.
- Déclaration des besoins d'un projet.
- Propositions d'aide bénévoles ou rémunérées.
- Acceptation, refus et demande de précisions.
- Statuts et mises à jour de projet.
- Notifications internes.
- Signalements et modération élémentaire.
- Interface FR/EN et thème clair/sombre.

### Hors MVP
- Messagerie instantanée et chat temps réel.
- Paiement, escrow, collecte ou transfert de fonds.
- Signature électronique et génération de contrats.
- Vérification officielle de diplômes, identité ou statut professionnel.
- Appels vidéo, groupes, application mobile native.
- Recommandation IA.
- Gestion complète de tâches et documents de projet.

## 3. Règles fonctionnelles

### Comptes et profils
- Un utilisateur possède un identifiant unique.
- L'adresse e-mail doit être unique et vérifiée avant les actions sensibles.
- Le profil public ne doit jamais exposer l'adresse e-mail par défaut.
- Un compte peut créer plusieurs idées et contribuer à plusieurs projets.

### Idées
- Une idée possède un créateur, un titre, un résumé, une description, une catégorie et un statut.
- Le créateur est le seul à pouvoir modifier les informations principales de son idée.
- La visibilité est `public` ou `private`.
- Une idée privée n'apparaît ni dans le fil public, ni dans les résultats de recherche, ni dans les pages publiques.
- L'accès privé est accordé par invitation nominative à un compte identifié. Les invitations ont une date d'expiration et peuvent être révoquées.
- Une personne non autorisée ne doit pas pouvoir déduire l'existence ou le contenu d'une idée privée via l'API.

### Commentaires et suggestions
- Les membres autorisés peuvent commenter.
- L'auteur peut modifier ou supprimer son commentaire selon les règles de modération.
- Les suggestions sont distinctes des commentaires et ont un état : en attente, étudiée, acceptée ou refusée.
- Accepter une suggestion ne transfère pas automatiquement les droits sur celle-ci.

### Contributions
- Une contribution indique son type, sa description, sa nature (bénévole ou rémunérée) et éventuellement ses conditions.
- Une contribution rémunérée peut indiquer une fourchette ou un tarif indicatif, sans traitement de paiement dans le MVP.
- Le créateur peut accepter, refuser ou demander des précisions.
- Une acceptation dans l'application n'est pas un contrat, une garantie de paiement ou une vérification de compétence.
- Les parties doivent convenir séparément des conditions contractuelles, de rémunération et de propriété intellectuelle.

### Notifications
- Les événements importants génèrent des notifications internes : commentaire, suggestion, proposition, décision, invitation et mise à jour pertinente.
- Un utilisateur peut marquer une notification comme lue.

### Modération
- Les utilisateurs peuvent signaler un contenu ou un compte.
- Les administrateurs peuvent examiner les signalements, masquer un contenu et suspendre un compte.
- Les actions administratives sont journalisées.

## 4. Exigences non fonctionnelles

- Interface responsive.
- Accessibilité de base : navigation clavier, libellés, contrastes raisonnables.
- API versionnée et documentée.
- Autorisation contrôlée côté serveur.
- Validation côté serveur de toutes les entrées.
- Pagination des listes.
- Tests automatisés des règles critiques.
- Configuration locale reproductible.
- Aucun secret dans Git.
- Journalisation sans mots de passe, jetons ou contenus privés superflus.

## 5. Critères d'acceptation MVP

1. Un visiteur peut consulter les idées publiques sans voir les idées privées.
2. Un utilisateur authentifié peut créer une idée publique.
3. Un créateur peut créer une idée privée et inviter un compte précis.
4. Un utilisateur non invité ne peut pas lire une idée privée, même en appelant directement l'API avec son identifiant.
5. Un utilisateur autorisé peut commenter et proposer une amélioration.
6. Un membre peut proposer une contribution bénévole ou rémunérée.
7. Le créateur peut accepter, refuser ou demander des précisions.
8. Le système enregistre l'évolution de la contribution.
9. Les interfaces sont disponibles en français et anglais.
10. Le thème clair ou sombre peut être sélectionné et conservé localement.
11. Les parcours essentiels sont couverts par des tests.
12. L'application fonctionne sur un environnement local documenté.
