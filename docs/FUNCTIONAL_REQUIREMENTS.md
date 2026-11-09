# Exigences fonctionnelles

## Acteurs
- Visiteur : consulte les contenus publics.
- Membre : agit sur les contenus auxquels il a accès.
- Créateur : gère ses propres idées et invitations.
- Contributeur : propose et suit ses contributions.
- Modérateur : traite les signalements.
- Administrateur : gère les comptes et paramètres opérationnels.

Les capacités créateur et contributeur sont des capacités contextuelles, pas des rôles globaux exclusifs.

## Modules et exigences

### Authentification
- FR-AUTH-01 : inscription avec e-mail et mot de passe.
- FR-AUTH-02 : connexion et déconnexion.
- FR-AUTH-03 : vérification de l'e-mail.
- FR-AUTH-04 : réinitialisation du mot de passe.
- FR-AUTH-05 : limitation des tentatives et protections anti-abus.

### Profils
- FR-PRO-01 : consulter et modifier son profil.
- FR-PRO-02 : définir compétences et intérêts.
- FR-PRO-03 : choisir les champs visibles publiquement.

### Idées et confidentialité
- FR-IDEA-01 : créer, modifier et supprimer ses idées.
- FR-IDEA-02 : définir visibilité publique ou privée.
- FR-IDEA-03 : inviter un utilisateur identifié à une idée privée.
- FR-IDEA-04 : révoquer une invitation.
- FR-IDEA-05 : appliquer les contrôles d'accès côté serveur à chaque lecture et action.
- FR-IDEA-06 : lister et rechercher uniquement les idées publiques pour les visiteurs et membres non invités.

### Communauté
- FR-COM-01 : commenter et répondre.
- FR-COM-02 : réagir à une idée.
- FR-COM-03 : enregistrer une idée en favori.
- FR-COM-04 : signaler un contenu.

### Suggestions et contributions
- FR-SUG-01 : proposer une amélioration.
- FR-SUG-02 : le créateur peut examiner la suggestion.
- FR-CON-01 : publier un besoin de contribution.
- FR-CON-02 : envoyer une proposition d'aide.
- FR-CON-03 : préciser bénévole ou rémunérée.
- FR-CON-04 : accepter, refuser ou demander des précisions.
- FR-CON-05 : suivre le statut et l'historique.

### Internationalisation et préférences
- FR-I18N-01 : interface française et anglaise.
- FR-I18N-02 : changement de langue sans perte du contexte courant.
- FR-UI-01 : thème clair et sombre.
- FR-UI-02 : préférence de thème persistée dans le navigateur ou le profil.

### Administration
- FR-MOD-01 : consulter les signalements.
- FR-MOD-02 : masquer un contenu selon une procédure.
- FR-MOD-03 : suspendre un compte.
- FR-MOD-04 : conserver un journal des actions administratives.

## Priorité
- P0 : confidentialité, authentification, création d'idée, invitation privée, contribution.
- P1 : commentaires, suggestions, recherche, notifications, modération.
- P2 : raffinements UX, statistiques simples et préférences avancées.
