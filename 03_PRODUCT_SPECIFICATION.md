# IdeaBoard — Product Specification

**Version :** 3.3 — harmonisation documentaire sans modification des exigences produit | **Date :** 2026-12-14 | **Statut :** exigences fonctionnelles du MVP consolidées ; aucune fonctionnalité métier implémentée.

Ce document regroupe les exigences, les parcours utilisateurs, l'interface, la stratégie de tests et les règles de confidentialité et de propriété intellectuelle.

## État d’implémentation

Les socles frontend et backend sont initialisés, mais aucune exigence fonctionnelle métier FR-AUTH, FR-PRO, FR-IDEA, FR-UPDATE, FR-COM, FR-SUG, FR-CON, FR-I18N, FR-UI ou FR-ROLE n’est considérée comme implémentée par cette révision. L’existence des socles techniques ne vaut pas réalisation des fonctionnalités produit.

# Exigences fonctionnelles

## Acteurs
- Visiteur : consulte les contenus publics.
- Membre : agit sur les contenus auxquels il a accès.
- Créateur : gère ses propres idées et invitations.
- Contributeur : propose et suit ses contributions.
- Modérateur : traite les signalements.
- Administrateur : gère les comptes, les rôles et paramètres opérationnels.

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
- FR-PRO-04 : le nom d’affichage, la biographie, les compétences, les intérêts et la localisation sont visibles par défaut, mais peuvent être masqués individuellement ; l’adresse e-mail reste privée par défaut.
- FR-PRO-05 : modifier ou supprimer sa photo de profil.
- FR-PRO-06 : les profils publics sont visibles par tous les visiteurs, sans authentification préalable.

### Idées et confidentialité
- FR-IDEA-01 : créer, modifier et supprimer ses idées.
- FR-IDEA-02 : définir visibilité publique ou privée.
- FR-IDEA-03 : inviter un utilisateur identifié à une idée privée.
- FR-IDEA-04 : révoquer une invitation.
- FR-IDEA-05 : appliquer les contrôles d'accès côté serveur à chaque lecture et action.
- FR-IDEA-06 : lister et rechercher uniquement les idées publiques pour les visiteurs et membres non invités.
- FR-IDEA-07 : gérer le statut d’une idée parmi les six statuts validés : Brouillon, Ouverte, En cours, En pause, Terminée et Archivée.
- FR-IDEA-08 : permettre au créateur de choisir librement le statut de sa propre idée parmi les six statuts, sans parcours de transition imposé ; la restauration d’une idée archivée se fait en statut Ouverte ou En cours. Les interventions des modérateurs sont encadrées par FR-ROLE-07.
- FR-IDEA-09 : réserver les invitations privées aux membres inscrits ; chaque invitation est nominative et liée au compte invité.
- FR-IDEA-10 : notifier le destinataire dans l’application et lui permettre d’accepter ou de refuser l’invitation.
- FR-IDEA-11 : permettre au créateur de révoquer une invitation ; une invitation en attente expire après 7 jours sans réponse et peut ensuite être renvoyée. Une invitation acceptée reste valable jusqu’à révocation.

### Mises à jour de projet
- FR-UPDATE-01 : le créateur d’une idée peut publier une mise à jour comportant un titre et un texte (pas de pièce jointe image dans le MVP).
- FR-UPDATE-02 : l’auteur d’une mise à jour peut modifier ou supprimer sa propre publication. Dans le MVP, l’auteur est le créateur de l’idée concernée.
- FR-UPDATE-03 : les mises à jour sont affichées sur la page de l’idée, de la plus récente à la plus ancienne.
- FR-UPDATE-04 : les mises à jour héritent des règles de confidentialité de l’idée ; seules les personnes autorisées à consulter l’idée peuvent consulter ses mises à jour.
- FR-UPDATE-05 : la publication d’une mise à jour sur une idée privée notifie les membres dont l’invitation est acceptée et non révoquée. Les idées publiques ne génèrent pas de notification d’invité.
- FR-UPDATE-06 : les membres autorisés à consulter une idée peuvent commenter directement chacune de ses mises à jour et répondre aux commentaires. Les commentaires et leurs réponses respectent les mêmes règles de confidentialité et d’accès que l’idée et la mise à jour concernées.

### Communauté
- FR-COM-01 : commenter et répondre sur une idée ou directement sur chacune de ses mises à jour, sous réserve des droits d’accès applicables.
- FR-COM-02 : ajouter ou retirer une réaction simple sur une idée, avec une seule réaction par membre et par idée.
- FR-COM-03 : enregistrer ou retirer une idée de ses favoris ; la liste est privée et visible uniquement par son propriétaire.
- FR-COM-05 : afficher le compteur de réactions sur les idées publiques uniquement ; aucune information sur les réactions à une idée privée ne doit être exposée aux personnes non autorisées.
- FR-COM-06 : l’ajout ou le retrait d’un favori ne déclenche aucune notification au créateur et les favoris ne sont pas comptés comme des réactions publiques.
- FR-COM-04 : signaler un contenu.

### Suggestions et contributions
- FR-SUG-01 : proposer une amélioration.
- FR-SUG-02 : le créateur peut examiner la suggestion.
- FR-CON-01 : publier un besoin de contribution.
- FR-CON-02 : envoyer une proposition d'aide.
- FR-CON-03 : préciser bénévole ou rémunérée.
- FR-CON-04 : accepter, refuser ou demander des précisions.
- FR-CON-05 : suivre le statut et l'historique.
- FR-CON-06 : permettre une proposition liée à un besoin publié ou spontanée, sans besoin correspondant ; une proposition spontanée reste rattachée à une idée.
- FR-CON-07 : permettre à un même besoin de recevoir plusieurs propositions.
- FR-CON-08 : permettre au créateur d’accepter une proposition et de fermer le besoin lorsqu’il ne recherche plus d’aide ; l’acceptation ne ferme pas automatiquement le besoin.

### Internationalisation et préférences
- FR-I18N-01 : interface française et anglaise.
- FR-I18N-02 : changement de langue sans perte du contexte courant.
- FR-UI-01 : thème clair et sombre.
- FR-UI-02 : préférence de thème persistée dans le navigateur ou le profil.

### Rôles et administration
- FR-ROLE-01 : un membre peut publier, commenter, proposer des contributions et signaler un contenu ou un compte.
- FR-ROLE-02 : un modérateur peut consulter les signalements, masquer temporairement un contenu problématique et suspendre temporairement un compte.
- FR-ROLE-03 : un administrateur possède les permissions du modérateur et dispose d’une gestion complète des comptes : consultation, suspension, réactivation, suppression et changement de rôle. Il peut nommer ou retirer des modérateurs et effectuer les actions administratives.
- FR-ROLE-04 : le créateur conserve la gestion de ses propres idées.
- FR-ROLE-05 : un modérateur ne dispose d'aucun accès général ou automatique aux idées privées. Lorsqu'un signalement concerne une idée privée, il peut accéder exceptionnellement aux seules informations nécessaires à son examen.
- FR-ROLE-06 : chaque accès exceptionnel à une idée privée, ainsi que les actions de modération et d'administration, est journalisé.
- FR-ROLE-07 : un modérateur peut modifier le statut d’une idée uniquement dans le cadre encadré du traitement d’un signalement : motif obligatoire, journalisation, notification du créateur, et uniquement vers En pause ou Archivée. Le créateur peut restaurer le statut.
- FR-ROLE-08 : l’administrateur peut suspendre, réactiver, supprimer un compte et modifier son rôle global, dans le respect des règles de conservation.

## Priorité
- P0 : confidentialité, authentification, création d'idée, invitation privée, contribution.
- P1 : commentaires, suggestions, recherche, notifications, modération.
- P2 : raffinements UX, statistiques simples et préférences avancées.

---

# User Stories et parcours

## Parcours 1 — Publier une idée publique
En tant que membre, je veux publier une idée publique afin que la communauté puisse la découvrir.
- Le titre, résumé, description et catégorie sont validés.
- L'idée apparaît dans le fil public.
- Le créateur peut la modifier.

## Parcours 2 — Partager une idée privée
En tant que créateur, je veux limiter une idée à des personnes invitées.
- Je choisis la visibilité privée.
- J'invite un compte identifié.
- Le destinataire reçoit une notification interne et peut accepter ou refuser.
- L’invitation en attente expire après 7 jours sans réponse ; elle peut être renvoyée après expiration.
- Une invitation acceptée donne accès au contenu jusqu’à révocation.
- Seuls le créateur et les comptes ayant accepté une invitation non révoquée peuvent accéder au contenu.
- Je peux révoquer l'accès.

## Parcours 3 — Proposer une amélioration
En tant que membre autorisé, je veux proposer une amélioration.
- Je décris la suggestion.
- Le créateur est notifié.
- Le créateur peut l'étudier, l'accepter ou la refuser.
- L'auteur de la suggestion reste identifiable.

## Parcours 4 — Proposer mon aide
En tant que membre, je veux offrir une compétence ou une ressource.
- Je peux répondre à un besoin publié ou proposer spontanément mon aide sur une idée sans besoin correspondant.
- Je sélectionne un type d'aide.
- Je précise si elle est bénévole ou rémunérée.
- Je décris les conditions éventuelles.
- Un besoin peut recevoir plusieurs propositions.
- Le créateur accepte, refuse ou demande des précisions.
- Après acceptation, le créateur peut fermer le besoin s’il ne recherche plus d’aide ; cette fermeture n’est pas automatique.
- Le statut de la proposition est visible par les parties autorisées.

## Parcours 5 — Signaler un abus
En tant qu'utilisateur, je veux signaler un contenu inapproprié.
- Je choisis un motif.
- Le signalement est transmis aux modérateurs.
- Le contenu n'est pas automatiquement supprimé par le seul signalement.
- Une décision de modération est journalisée.
- Si le signalement concerne une idée privée, le modérateur accède exceptionnellement aux seules informations nécessaires ; l’accès est journalisé.
- Le modérateur peut, dans ce cadre encadré, modifier le statut de l’idée vers En pause ou Archivée, avec motif obligatoire ; le créateur est notifié.

## Parcours 6 — Changer la langue et le thème
En tant qu'utilisateur, je veux choisir français ou anglais et le thème clair ou sombre.
- Le changement est disponible depuis l'interface.
- Les textes d'interface suivent la langue choisie.
- La préférence de thème est conservée.

## Scénario E2E prioritaire
1. Alice crée un compte et publie une idée publique.
2. Bob consulte l'idée et propose une amélioration.
3. Bob propose une aide bénévole.
4. Alice accepte la proposition.
5. Les deux voient le statut mis à jour.
6. Alice crée une autre idée privée et invite Bob.
7. Un troisième compte non invité tente d'accéder à l'idée privée : l'accès est refusé.
8. Alice publie une mise à jour sur l'idée privée ; Bob reçoit une notification interne.

---

# UI / UX — IdeaBoard

## Direction
Interface moderne, accueillante et lisible, orientée découverte et collaboration. Éviter de reproduire inutilement l'apparence d'un réseau social existant.

## Navigation principale
- Accueil / fil
- Explorer
- Publier une idée
- Mes projets
- Mes contributions
- Favoris
- Notifications
- Profil
- Préférences

## Écrans MVP
1. Landing page.
2. Inscription / connexion.
3. Fil communautaire.
4. Explorer avec filtres.
5. Formulaire de création / édition d'idée.
6. Détail d'idée avec onglets ou sections.
7. Gestion des invitations privées.
8. Liste et détail des propositions de contribution.
9. Profil public et profil personnel.
10. Notifications.
11. Modération élémentaire.
12. Préférences langue et thème.

## Statuts des idées

Les six statuts retenus pour le MVP sont :

| Statut | Signification |
|---|---|
| Brouillon | Idée enregistrée, non publiée |
| Ouverte | Idée publiée, ouverte aux contributions |
| En cours | Projet en réalisation |
| En pause | Projet temporairement suspendu |
| Terminée | Projet achevé |
| Archivée | Idée retirée de l’activité courante |

Pour une idée non archivée, le créateur peut librement choisir n’importe lequel des six statuts, sans parcours de transition imposé. Il peut restaurer une idée archivée en choisissant le statut Ouverte ou En cours. Les modérateurs peuvent intervenir dans le cadre encadré défini par FR-ROLE-07 : modification du statut uniquement lors du traitement d’un signalement, motif obligatoire, journalisation, notification du créateur, statuts cibles En pause ou Archivée. Ils n’ont aucun accès général aux idées privées.

## Carte d'idée
Afficher au minimum : titre, résumé, auteur, catégorie, tags, statut, besoins recherchés, date et actions disponibles. Ne jamais afficher les métadonnées d'une idée privée dans un contexte public.

## Langues
- Français et anglais dès le MVP.
- Tous les textes d'interface passent par un système de traduction.
- Éviter les textes utilisateur codés en dur dans les composants.
- Le contenu écrit par les membres n'est pas traduit automatiquement dans le MVP.

## Thèmes
- Thème clair et sombre.
- Contrastes accessibles.
- Préférence persistée localement, avec option système si simple à ajouter.
- Couleurs sémantiques cohérentes pour les états (succès, avertissement, erreur).

## Responsive et accessibilité
- Mobile-first.
- Navigation clavier.
- Focus visible.
- Libellés de formulaires.
- Messages d'erreur associés aux champs.
- États chargement, vide et erreur pour chaque écran de données.

---

# Stratégie de tests

## Backend — Pytest
- Tests unitaires des règles métier et transitions de statut.
- Tests d'intégration API avec base de test isolée.
- Tests d'autorisation pour chaque ressource.
- Tests de confidentialité des idées privées.
- Tests des invitations expirées et révoquées.
- Tests de validation et de contraintes de base.
- Tests de signalement et modération.
- Tests de modification encadrée du statut par un modérateur (motif, journalisation, notification, statuts cibles).
- Tests de gestion des comptes par l’administrateur.
- Tests de notification des invités sur mise à jour d’une idée privée.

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
11. Notification d’un invité à la publication d’une mise à jour sur une idée privée.

## Qualité
- Lancer les tests automatiquement dans GitHub Actions.
- Échouer le pipeline en cas de tests critiques en échec.
- Ajouter formatage et linting.
- Ne pas utiliser de données réelles dans les tests.
- Les tests de permissions privées sont bloquants avant toute version.

---

# Confidentialité, propriété intellectuelle et règles de collaboration

## 1. Principe de propriété

Le créateur conserve les droits qu'il détient sur son idée et sur les contenus qu'il publie. La publication sur IdeaBoard ne transfère pas automatiquement ces droits à la plateforme ni aux autres membres.

Une idée abstraite, un texte, une illustration, un logiciel, une invention et un secret d'affaires peuvent relever de régimes juridiques différents. La plateforme ne doit pas promettre qu'une simple publication protège une invention ou crée un droit exclusif.

## 2. Contenu public et privé

- Public : visible par les visiteurs et membres selon les règles de la plateforme.
- Privé : accessible uniquement au créateur et aux comptes invités.
- Le caractère privé est une restriction d'accès technique, pas une garantie absolue de secret ou de confidentialité professionnelle.
- Les utilisateurs doivent éviter de publier des secrets industriels, données personnelles de tiers ou informations sensibles sans base légale et autorisation appropriées.

## 3. Suggestions et contributions

- Une suggestion ne donne pas automatiquement à son auteur une part du projet.
- Une contribution ne crée pas automatiquement une copropriété.
- Une proposition rémunérée n'est pas un contrat.
- Les parties doivent formaliser séparément les conditions, livrables, rémunération, délais, confidentialité et propriété intellectuelle.
- L'attribution et les droits sur les créations apportées doivent être convenus explicitement.

## 4. Licence du logiciel

La licence MIT s'applique au code source IdeaBoard publié dans ce dépôt. Elle ne s'applique pas par défaut :
- aux idées et contenus des membres ;
- aux documents téléversés ;
- aux marques, logos ou contenus de tiers ;
- aux données personnelles.

## 5. Données personnelles

Avant toute mise en service réelle, définir :
- responsable du traitement et coordonnées ;
- finalités et bases juridiques ;
- durées de conservation ;
- droits des personnes et procédure de demande ;
- sous-traitants éventuels ;
- mesures de sécurité ;
- gestion des incidents ;
- politique de cookies et traceurs, si nécessaire.

Le MVP local doit utiliser des données de test fictives. Ne pas importer de données personnelles réelles sans nécessité et cadre approprié.

## 6. Suppression et conservation des contenus
- Un membre peut demander la suppression de son compte. Le profil public est désactivé et les données personnelles sont supprimées ou anonymisées selon les obligations applicables.
- Seul le créateur peut supprimer son idée. L’idée et tous ses contenus associés (commentaires, mises à jour, propositions de contribution, notifications et historiques associés) deviennent immédiatement invisibles aux utilisateurs ; toutes les invitations liées à l’idée sont révoquées. Seules les traces strictement nécessaires peuvent être conservées avec un accès restreint, notamment certains éléments d’audit ou l’historique d’une contribution déjà acceptée. Les fichiers téléversés associés à un contenu supprimé deviennent immédiatement inaccessibles aux utilisateurs, sont conservés temporairement pendant 30 jours à compter de la suppression du contenu, puis supprimés définitivement, sauf obligation de conservation applicable.
- L’auteur d’un commentaire peut le supprimer. Une indication neutre peut être conservée si elle est nécessaire pour préserver la compréhension des réponses.
- Les participants peuvent retirer une proposition de contribution tant qu’elle n’est pas acceptée. Après acceptation, l’historique nécessaire aux parties est préservé.
- Le créateur peut supprimer les mises à jour de son idée ; elles disparaissent de sa page.
- La photo de profil suit une règle distincte : si le membre la supprime volontairement, la remplace ou supprime son compte, le fichier de photo concerné est supprimé immédiatement, sans délai de conservation de 30 jours.
- Les signalements et actions de modération sont conservés dans un historique réservé aux administrateurs autorisés.
- Pour les fichiers téléversés associés à un contenu supprimé, la durée de conservation temporaire est fixée à 30 jours à compter de la suppression du contenu, avant suppression définitive, sauf obligation de conservation applicable. Les journaux d’audit sont réservés aux administrateurs et conservés 12 mois après leur création. Les signalements sont conservés 12 mois après leur clôture. Une conservation plus longue est limitée aux incidents en cours ou aux obligations applicables, avec justification et accès restreint.

## 7. Modération et contestation

Les décisions de modération doivent être proportionnées et tracées. Les pouvoirs déjà définis pour les modérateurs et les administrateurs restent ceux décrits dans les exigences FR-ROLE-01 à FR-ROLE-08 et dans les décisions validées, notamment ADR-019, ADR-020, ADR-026 et ADR-028. Cette section ne modifie pas ces pouvoirs.

Les procédures opérationnelles suivantes restent à préciser dans un document d'exploitation avant l'ouverture du service à des utilisateurs réels :

- la liste exacte des motifs de signalement et les étapes de traitement ;
- le modèle de décision et les modalités de retrait ou de masquage ;
- les informations et notifications communiquées aux personnes concernées par une décision ;
- la procédure de contestation d’une décision et les modalités de son réexamen.

Règles opérationnelles validées par ADR-033 : masquage temporaire d’un contenu et suspension temporaire d’un compte pour 1, 3, 7, 14 ou 30 jours (7 jours par défaut, 30 jours maximum par mesure). Les contenus masquables sont les idées, commentaires, mises à jour, suggestions, besoins et propositions de contribution. Seuls les administrateurs peuvent consulter les journaux d’audit ; ceux-ci sont conservés 12 mois après leur création. Les signalements sont conservés 12 mois après leur clôture. Une conservation plus longue est limitée aux incidents en cours ou obligations applicables, avec justification et accès restreint. La modification encadrée du statut d’une idée par un modérateur reste définie par ADR-028.

## 8. Validation juridique

Ce document est une base de conception et ne constitue pas un avis juridique. Avant une ouverture à des utilisateurs réels, faire vérifier les conditions d'utilisation, la politique de confidentialité, les règles de propriété intellectuelle et les obligations applicables, notamment selon le droit marocain et les pays ciblés.