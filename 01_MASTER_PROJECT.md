# IdeaBoard — Master Project Document

**Version :** 2.5
**Date :** 2026-11-08
**État :** conception et validation documentaire — aucun code applicatif commencé.

## 1. Identité et vision

IdeaBoard est une plateforme communautaire où chacun peut publier une idée, découvrir celles des autres, recevoir des retours et rencontrer des personnes prêtes à contribuer à leur réalisation. Sa promesse : **permettre à une idée de rencontrer les personnes et les ressources capables de l'aider à devenir un projet réel.**

Les contributions peuvent prendre la forme de compétences techniques, développement, design, conseils, expertise juridique, matériel, ressources, marketing, accompagnement ou soutien financier proposé entre les personnes. Elles peuvent être bénévoles ou rémunérées.

## 2. Public cible

Tout le monde : particuliers, étudiants, développeurs, designers, entrepreneurs, professionnels, associations, organisations, porteurs d'idées et personnes souhaitant partager leurs compétences ou ressources. Un membre peut être à la fois créateur et contributeur.

## 3. Principes fondamentaux validés

- **Propriété :** le créateur conserve les droits qu'il détient sur son idée et ses contenus, sous réserve des lois applicables. Publier ne constitue pas une cession automatique.
- **Collaboration :** les aides bénévoles et rémunérées sont possibles.
- **Visibilité :** les idées peuvent être publiques ou privées, accessibles sur invitation.
- **Contrôle :** le créateur gère son idée et ses invitations. Les accès privés sont vérifiés côté serveur.
- **Langues :** français et anglais pour le MVP.
- **Thèmes :** clair et sombre.
- **Licence :** MIT pour le code logiciel uniquement ; elle ne s'applique pas automatiquement aux contenus des utilisateurs.
- **Hébergement :** local uniquement pour le MVP.
- **Paiements :** aucun paiement intégré dans le MVP.
- **Architecture :** monolithe modulaire ; pas de microservices pour le MVP.

## 4. Objectif du MVP

Livrer une application web Full Stack responsive, bilingue et utilisable localement qui couvre le cycle essentiel : créer un compte, publier une idée, la faire découvrir ou la partager en privé, échanger, proposer une amélioration et organiser une contribution.

### Fonctionnalités incluses

1. Inscription, connexion, déconnexion et profils.
2. Création, consultation, modification et suppression d'idées.
3. Titres, résumés, descriptions, catégories, tags et statuts.
4. Visibilité publique ou privée.
5. Invitations nominatives aux idées privées, réservées aux membres inscrits, révocables et expirantes après 7 jours sans réponse.
6. Fil public, exploration, catégories, tags, recherche et pagination.
7. Commentaires, réponses, réactions et favoris.
8. Suggestions d'amélioration avec suivi de leur statut.
9. Besoins et propositions de contributions bénévoles ou rémunérées, liées à un besoin ou spontanées ; un besoin peut recevoir plusieurs propositions.
10. Acceptation, refus et demande de précisions, avec historique.
11. Notifications internes.
12. Signalements et modération élémentaire.
13. Mises à jour de projet publiées par le créateur, modifiables et supprimables par leur auteur, affichées de la plus récente à la plus ancienne.
14. Commentaires et réponses directement rattachés à chaque mise à jour de projet, accessibles uniquement aux membres autorisés à consulter l’idée concernée.
15. Interface FR/EN, thèmes clair/sombre et affichage responsive.

### Hors périmètre MVP

Paiements intégrés, crowdfunding, escrow, signature électronique, génération de contrats, messagerie temps réel, appels vidéo, application native, IA de recommandation, vérification officielle d'identité ou de diplômes, gestion avancée des tâches et gestion documentaire complète. Ces sujets pourront être réévalués après le MVP.

## 5. Règles métier centrales

- Chaque idée appartient à un créateur identifié. Seul le créateur peut modifier les informations principales, selon les règles de la plateforme.
- Une idée privée ne doit apparaître ni dans les fils publics, ni dans les recherches, compteurs ou notifications accessibles aux personnes non autorisées.
- Un accès privé exige une invitation nominative acceptée et non révoquée ; l’URL ou la connaissance d’un identifiant ne suffit jamais. Les invitations sont réservées aux membres inscrits, déclenchent une notification interne, peuvent être acceptées ou refusées, expirent après 7 jours sans réponse et peuvent être renvoyées après expiration.
- Une suggestion est distincte d'un commentaire et possède un état de traitement.
- Une proposition de contribution peut répondre à un besoin publié ou être spontanée. Un besoin peut recevoir plusieurs propositions ; le créateur peut accepter une proposition puis fermer le besoin s’il ne recherche plus d’aide. Une proposition indique sa nature bénévole ou rémunérée. Une acceptation sur la plateforme n’est pas automatiquement un contrat.
- Le créateur peut publier des mises à jour sur son idée avec un titre et un texte ; il peut modifier ou supprimer ses propres mises à jour. Elles sont affichées de la plus récente à la plus ancienne et suivent les mêmes règles d’accès que l’idée. Lorsqu’une mise à jour est publiée sur une idée privée, les membres ayant une invitation acceptée et non révoquée reçoivent une notification interne.
- Les membres autorisés à consulter une idée peuvent commenter directement chacune de ses mises à jour. Les réponses à un commentaire restent rattachées à la même mise à jour. Les commentaires et leurs réponses respectent les droits d’accès de l’idée ; aucun membre non autorisé ne peut les consulter ou y participer.
- Les conditions de rémunération, confidentialité, responsabilité et propriété intellectuelle sont convenues séparément par les parties.
- Les adresses électroniques et autres informations privées ne sont pas publiques par défaut.
- Les règles de suppression et de conservation distinguent la disparition visible d’un contenu et la conservation limitée d’un historique nécessaire : suppression de compte sur demande avec désactivation du profil public et suppression ou anonymisation des données personnelles selon les obligations applicables ; suppression d’une idée par son créateur avec retrait immédiat des espaces accessibles aux utilisateurs ; suppression des commentaires par leur auteur, avec conservation éventuelle d’une indication neutre si nécessaire au contexte des réponses ; retrait des propositions de contribution par leurs participants avant acceptation, puis préservation de l’historique nécessaire après acceptation ; suppression des mises à jour par le créateur ; conservation à accès restreint de l’historique des signalements et actions de modération. Les autres durées de conservation restent à déterminer après examen des obligations applicables. Lorsqu’une idée est supprimée, tous ses contenus associés (notamment commentaires, mises à jour, propositions de contribution, notifications et historiques associés) deviennent immédiatement invisibles aux utilisateurs et ses invitations sont révoquées. Seules les traces strictement nécessaires peuvent être conservées avec un accès restreint, notamment certains éléments d’audit ou l’historique d’une contribution déjà acceptée. Les fichiers téléversés associés à un contenu supprimé deviennent immédiatement inaccessibles aux utilisateurs, mais sont conservés temporairement pendant 30 jours à compter de la suppression du contenu, puis supprimés définitivement, sauf obligation de conservation applicable. La photo de profil suit une règle distincte : lorsqu’un membre la supprime volontairement, la remplace ou supprime son compte, le fichier de photo concerné est supprimé immédiatement, sans délai de conservation de 30 jours.

## 6. Direction technique

Stack cible proposée : React, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query, React Hook Form, Zod ; Python, FastAPI, Pydantic, SQLAlchemy, Alembic ; PostgreSQL ; Pytest, Vitest, React Testing Library et Playwright ; Docker Compose pour l'environnement local. Les choix généraux sont inscrits dans le journal des décisions ; versions exactes et détails d'implémentation restent à confirmer avant initialisation.

## 7. Décisions métier complémentaires validées

- **Statuts d’idée :** Brouillon, Ouverte, En cours, En pause, Terminée et Archivée. Le créateur peut choisir librement le statut d’une idée non archivée. Une idée archivée peut être restaurée en choisissant Ouverte ou En cours.
- **Mises à jour :** le créateur publie des mises à jour avec titre et texte, peut les modifier ou supprimer, et elles sont affichées de la plus récente à la plus ancienne. Elles héritent de la confidentialité de l’idée. Sur une idée privée, leur publication notifie les membres dont l’invitation est acceptée et non révoquée. Les membres autorisés peuvent commenter chaque mise à jour et répondre aux commentaires dans le même fil, sous réserve des droits d’accès à l’idée (ADR-029).
- **Modération :** rôles globaux membre, modérateur et administrateur. Un accès exceptionnel à une idée privée n’est possible que pour examiner un signalement portant sur cette idée, limité aux informations nécessaires et journalisé. Un modérateur peut modifier le statut d’une idée uniquement dans le cadre encadré du traitement d’un signalement, avec motif obligatoire et journalisation (voir ADR-028). L’administrateur dispose d’une gestion complète des comptes (consultation, suspension, réactivation, suppression, changement de rôle) dans le respect des règles de conservation.
- **Profils, réactions et favoris :** nom d’affichage, biographie, compétences, intérêts et localisation visibles par défaut et masquables individuellement ; e-mail privé par défaut ; photo modifiable/supprimable. Les profils publics sont visibles par tous les visiteurs. Une réaction simple par membre et par idée, ajoutable/retirable. Favoris privés, sans notification au créateur.
- **Sécurité et environnement :** sessions par cookies HttpOnly, Secure et SameSite avec protection CSRF ; mots de passe Argon2id ; Mailpit pour les e-mails de test ; images JPEG/PNG/WebP limitées à 5 Mo et 2 560 × 2 560 pixels ; pagination `page`/`page_size` plafonnée à 50 ; application sur Windows et localhost, PostgreSQL avec Docker, accès LAN éventuellement plus tard, aucun accès Internet public pour le MVP ; aucun système de sauvegarde intégré au MVP ; dépôt public MIT avec contributions par Pull Request examinées avant intégration.

- **Modération temporaire (ADR-033) :** masquage d’un contenu et suspension d’un compte pour une durée choisie parmi 1, 3, 7, 14 ou 30 jours ; durée par défaut de 7 jours ; maximum de 30 jours par mesure. Les contenus masquables sont les idées, commentaires, mises à jour, suggestions, besoins et propositions de contribution. L’administrateur est seul habilité à consulter les journaux d’audit ; conservation pendant 12 mois, puis purge, sauf incident ou obligation de conservation applicable. Les signalements clôturés sont conservés 12 mois après leur clôture.
- **Fichiers supprimés :** les fichiers liés à un contenu supprimé sont purgés automatiquement après le délai de 30 jours (contrôle quotidien). Les photos de profil restent supprimées immédiatement selon ADR-032.
- **Sauvegardes (ADR-034) :** aucun mécanisme de sauvegarde/restauration n’est prévu ni développé dans le MVP.

## 8. Critères de réussite du MVP

Le MVP doit permettre de consulter les idées publiques, gérer un compte et un profil, publier une idée publique ou privée, autoriser uniquement les invités à consulter une idée privée, commenter les idées et leurs mises à jour, répondre aux commentaires, proposer des améliorations, proposer et traiter des contributions, recevoir des notifications, signaler des contenus, utiliser FR/EN et les deux thèmes, et installer/démarrer l'application localement avec des tests couvrant les parcours critiques.

## 9. Propriété intellectuelle et limites juridiques

Le code est prévu sous MIT. Les contenus des membres restent soumis aux droits détenus par leurs auteurs. Une idée abstraite, un texte, une illustration, un logiciel, une invention et un secret d'affaires peuvent relever de régimes différents : la plateforme ne doit pas promettre qu'une publication protège une invention ou crée un droit exclusif. Les conditions d'utilisation devront définir les autorisations techniques nécessaires à l'hébergement et à l'affichage.

## 10. État du projet

La vision, le périmètre fonctionnel principal et les décisions ADR-001 à ADR-029 sont définis. Certains détails opérationnels et juridiques restent à préciser avant ou pendant l’implémentation. **Le développement n'a pas commencé et ne doit pas commencer avant validation explicite de l'utilisateur.**

---

## 11. Archives documentaires — contenu historique non normatif

Les documents reproduits ci-dessous sont conservés à titre d'historique afin de préserver les premières étapes de conception d'IdeaBoard.

**Attention : ces contenus ne constituent plus la référence officielle du projet.** Ils peuvent contenir des règles anciennes, incomplètes ou remplacées par des décisions ultérieures.

En cas de différence ou de contradiction, les sections 1 à 10 du présent document ainsi que les documents de référence actuels prévalent. Les décisions validées sont consignées dans `04_PROJECT_TRACKER.md`.

Aucune règle issue de cette archive ne doit être réutilisée sans vérification et validation préalable.

# Project Overview — IdeaBoard

## 1. Résumé

IdeaBoard est une plateforme communautaire où chacun peut partager une idée, obtenir des retours et rencontrer des personnes qui souhaitent l'aider à avancer. Les contributions possibles incluent le développement, le design, le conseil, l'expertise juridique, le matériel, l'infrastructure, le marketing et le soutien financier.

## 2. Problème

Les porteurs d'idées manquent souvent d'un ou plusieurs éléments : compétences, réseau, financement, équipement, expertise ou temps. Les échanges sont fragmentés entre réseaux sociaux, forums et plateformes spécialisées.

## 3. Proposition de valeur

IdeaBoard rassemble autour de chaque idée :
- une description structurée ;
- des commentaires et suggestions ;
- des besoins explicités ;
- des propositions de contribution ;
- une décision du créateur ;
- un suivi de l'avancement.

## 4. Public

Tout le monde peut rejoindre la plateforme : particuliers, étudiants, professionnels, entrepreneurs, associations et organisations. Un membre peut être créateur sur une idée et contributeur sur une autre.

## 5. Décisions validées

| Sujet | Décision |
|---|---|
| Public cible | Tout le monde |
| Propriété | Le créateur reste propriétaire de son idée et de ses contenus, sous réserve des droits applicables |
| Collaboration | Bénévole et rémunérée |
| Visibilité | Publications publiques et privées sur invitation |
| Langues UI | Français et anglais |
| Thèmes | Clair et sombre |
| Licence du logiciel | MIT |
| Hébergement du MVP | Local uniquement |
| Profils | Nom d’affichage, biographie, compétences, intérêts et localisation visibles par défaut ; champs facultatifs masquables ; e-mail privé par défaut ; photo modifiable/supprimable ; profils publics visibles par tous les visiteurs |
| Réactions | Une réaction simple par membre et par idée, ajoutable/retirable ; compteur public uniquement pour les idées publiques |
| Favoris | Liste privée du propriétaire ; aucune notification au créateur ; distincte des réactions |

## 6. Hors positionnement

IdeaBoard n'est pas, dans son MVP :
- une plateforme de financement participatif ou de paiement ;
- un service de conseil juridique ;
- un service de vérification de l'identité ou des qualifications ;
- un outil de signature de contrats ;
- un réseau social généraliste centré sur le divertissement.

## 7. Indicateur principal

Le signal de valeur principal est le nombre de collaborations qui progressent réellement, et non le nombre de likes ou de vues.

---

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
- Le nom d'affichage, la biographie, les compétences, les intérêts et la localisation sont visibles par défaut ; le membre peut masquer les champs facultatifs individuellement.
- Les profils publics sont visibles par tous les visiteurs.
- Le membre peut modifier ou supprimer sa photo de profil.
- Un compte peut créer plusieurs idées et contribuer à plusieurs projets.

### Idées
- Une idée possède un créateur, un titre, un résumé, une description, une catégorie et un statut.
- Les statuts du MVP sont : Brouillon, Ouverte, En cours, En pause, Terminée et Archivée. Le créateur peut librement choisir n’importe lequel des six statuts pour une idée non archivée, sans parcours de transition imposé. Une idée archivée peut être restaurée en choisissant le statut Ouverte ou En cours.
- Le créateur est le seul à pouvoir modifier les informations principales de son idée, sous réserve du cadre de modération encadré défini par ADR-028.
- La visibilité est `public` ou `private`.
- Une idée privée n'apparaît ni dans le fil public, ni dans les résultats de recherche, ni dans les pages publiques.
- L'accès privé est accordé par invitation nominative à un compte identifié. Les invitations ont une date d'expiration et peuvent être révoquées.
- Une personne non autorisée ne doit pas pouvoir déduire l'existence ou le contenu d'une idée privée via l'API.
- Chaque membre peut ajouter ou retirer une réaction simple sur une idée ; une seule réaction par membre et par idée est autorisée. Le compteur de réactions est visible sur les idées publiques, sans révéler d'information sur les réactions d'une idée privée aux personnes non autorisées.
- Chaque membre peut ajouter ou retirer une idée de ses favoris. La liste des favoris est privée et accessible uniquement à son propriétaire ; l'ajout en favori ne notifie pas le créateur et ne compte pas comme une réaction publique.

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
- La publication d’une mise à jour de projet sur une idée privée notifie les membres dont l’invitation est acceptée et non révoquée.
- Un utilisateur peut marquer une notification comme lue.

### Rôles et modération
- Trois niveaux globaux de permissions sont prévus : membre, modérateur et administrateur. Les capacités de créateur et de contributeur restent contextuelles et ne constituent pas des rôles globaux exclusifs.
- Un membre peut publier, commenter, proposer des contributions et signaler un contenu ou un compte.
- Un modérateur peut consulter les signalements, masquer temporairement un contenu problématique et suspendre temporairement un compte.
- Un modérateur peut modifier le statut d’une idée uniquement dans le cadre encadré du traitement d’un signalement : motif obligatoire, journalisation, notification du créateur et statuts cibles limités à En pause et Archivée (voir ADR-028).
- Un administrateur possède les permissions du modérateur et dispose d’une gestion complète des comptes : consultation, suspension, réactivation, suppression et changement de rôle. Il nomme ou retire les modérateurs et effectue les actions administratives.
- Le créateur conserve la gestion de ses propres idées.
- Les modérateurs ne disposent d'aucun accès général ou automatique aux idées privées. Lorsqu'un signalement concerne une idée privée, un accès exceptionnel est autorisé uniquement pour examiner ce signalement et se limite aux informations nécessaires à son traitement.
- Chaque accès exceptionnel à une idée privée est inscrit dans le journal d'administration.
- Les autres actions de modération et d'administration sont également journalisées.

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