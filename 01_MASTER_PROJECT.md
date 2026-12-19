# IdeaBoard — Master Project Document

**Version :** 3.7 — Phase 1 technique terminée, premier socle de persistance Identité et Profils réalisé
**Date :** 2026-12-15
**État :** conception produit consolidée ; socles techniques vérifiés ; première implémentation de persistance du module Identité et Profils réalisée ; parcours métier non encore implémentés.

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

Stack validée : React, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query, React Hook Form et Zod ; Python, FastAPI, Pydantic, SQLAlchemy et Alembic ; PostgreSQL ; Pytest, Vitest, React Testing Library et Playwright ; Docker Compose pour l'environnement local. Les versions installées sont consignées dans le tracker à titre de versions observées, pas de matrice de compatibilité définitive.

## 7. Décisions métier complémentaires validées

- **Statuts d’idée :** Brouillon, Ouverte, En cours, En pause, Terminée et Archivée. Le créateur peut choisir librement le statut d’une idée non archivée. Une idée archivée peut être restaurée en choisissant Ouverte ou En cours.
- **Mises à jour :** MVP limité au titre et au texte (aucune image attachée à une mise à jour dans le périmètre validé) ; le créateur publie des mises à jour avec titre et texte, peut les modifier ou supprimer, et elles sont affichées de la plus récente à la plus ancienne. Elles héritent de la confidentialité de l’idée. Sur une idée privée, leur publication notifie les membres dont l’invitation est acceptée et non révoquée. Les membres autorisés peuvent commenter chaque mise à jour et répondre aux commentaires dans le même fil, sous réserve des droits d’accès à l’idée (ADR-029).
- **Modération :** rôles globaux membre, modérateur et administrateur. Un accès exceptionnel à une idée privée n’est possible que pour examiner un signalement portant sur cette idée, limité aux informations nécessaires et journalisé. Un modérateur peut modifier le statut d’une idée uniquement dans le cadre encadré du traitement d’un signalement, avec motif obligatoire et journalisation (voir ADR-028). L’administrateur dispose d’une gestion complète des comptes (consultation, suspension, réactivation, suppression, changement de rôle) dans le respect des règles de conservation.
- **Profils, réactions et favoris :** nom d’affichage, biographie, compétences, intérêts et localisation visibles par défaut et masquables individuellement ; e-mail privé par défaut ; photo modifiable/supprimable. Les profils publics sont visibles par tous les visiteurs. Une réaction simple par membre et par idée, ajoutable/retirable. Favoris privés, sans notification au créateur.
- **Sécurité et environnement :** sessions par cookies HttpOnly, Secure et SameSite avec protection CSRF ; mots de passe Argon2id ; Mailpit pour les e-mails de test ; images JPEG/PNG/WebP limitées à 5 Mo et 2 560 × 2 560 pixels ; pagination `page`/`page_size` plafonnée à 50 ; développement sur Ubuntu Linux ; cible d’exploitation locale du MVP maintenue sur Windows conformément à l’ADR-023 ; application accessible sur localhost ; PostgreSQL 16 via Docker Compose (service `db`, base `ideaboard`, port hôte `127.0.0.1:5432`, volume dédié `ideaboard-postgres-data`) ; accès LAN éventuellement plus tard, aucun accès Internet public pour le MVP ; aucun système de sauvegarde intégré au MVP ; dépôt public MIT avec contributions par Pull Request examinées avant intégration.

- **Modération temporaire (ADR-033) :** masquage d’un contenu et suspension d’un compte pour une durée choisie parmi 1, 3, 7, 14 ou 30 jours ; durée par défaut de 7 jours ; maximum de 30 jours par mesure. Les contenus masquables sont les idées, commentaires, mises à jour, suggestions, besoins et propositions de contribution. L’administrateur est seul habilité à consulter les journaux d’audit ; conservation pendant 12 mois, puis purge, sauf incident ou obligation de conservation applicable. Les signalements clôturés sont conservés 12 mois après leur clôture.
- **Fichiers supprimés :** les fichiers liés à un contenu supprimé sont purgés automatiquement après le délai de 30 jours (contrôle quotidien). Les photos de profil restent supprimées immédiatement selon ADR-032.
- **Sauvegardes (ADR-034) :** aucun mécanisme de sauvegarde/restauration n’est prévu ni développé dans le MVP.

- **Identité et profils (ADR-036, 2026-12-15) :** inscription initiale par e-mail et mot de passe, puis définition du nom d’utilisateur après vérification de l’e-mail ; mot de passe de 12 à 128 caractères, sans règle de composition obligatoire ; vérification e-mail 24 h et réinitialisation 1 h, jetons à usage unique ; comptes non vérifiés limités au parcours de vérification ; états de compte `pending_verification`, `active`, `suspended` et `deletion_pending`, distincts des rôles ; toutes les sessions sont invalidées après réinitialisation par e-mail ; compétences proposées par les membres et validées par un administrateur, sans niveau de maîtrise dans le MVP ; seuils anti-abus et routes d’authentification/profil définis dans le document technique.

## 8. Critères de réussite du MVP

Le MVP doit permettre de consulter les idées publiques, gérer un compte et un profil, publier une idée publique ou privée, autoriser uniquement les invités à consulter une idée privée, commenter les idées et leurs mises à jour, répondre aux commentaires, proposer des améliorations, proposer et traiter des contributions, recevoir des notifications, signaler des contenus, utiliser FR/EN et les deux thèmes, et installer/démarrer l'application localement avec des tests couvrant les parcours critiques.

## 9. Propriété intellectuelle et limites juridiques

Le code est prévu sous MIT. Les contenus des membres restent soumis aux droits détenus par leurs auteurs. Une idée abstraite, un texte, une illustration, un logiciel, une invention et un secret d'affaires peuvent relever de régimes différents : la plateforme ne doit pas promettre qu'une publication protège une invention ou crée un droit exclusif. Les conditions d'utilisation devront définir les autorisations techniques nécessaires à l'hébergement et à l'affichage.

## 10. État du projet

La vision, le périmètre MVP et les décisions ADR-001 à ADR-037 sont intégrés. Les socles frontend React/TypeScript/Vite et backend Python/FastAPI ont été initialisés. PostgreSQL 16 et Docker Compose sont configurés et testés avec le service `db`, la base `ideaboard`, le port local `127.0.0.1:5432` et le volume `ideaboard-postgres-data` ; `.env` est non versionné et `.env.example` contient des valeurs fictives. Selon les résultats rapportés par l’utilisateur, les deux tests backend Pytest, le contrôle Ruff, le test frontend Vitest, le contrôle Prettier et le build de production ont réussi. Ces résultats restent des éléments du compte rendu utilisateur, pas une vérification indépendante effectuée par cette révision documentaire.

Un workflow GitHub Actions minimal existe dans `.github/workflows/ci.yml`. Son exécution sur GitHub est confirmée par le run **48777280731**, déclenché par un push sur `main`, associé au commit `a564ba3080d82907db14d3620ded5cf7e1e56ecb` (`a564ba3`), message `docs: reconcile project documentation v3.2`. Le workflow `ci.yml` a terminé avec le statut **Success** en 22 secondes ; les jobs `Backend - tests and lint` et `Frontend - tests and build` ont tous deux réussi. Le résumé frontend indique 1 fichier de test et 1 test réussis. GitHub a également signalé deux avertissements de dépréciation Node.js 20 concernant `actions/checkout@v4` et `actions/setup-python@v5` ; ils n’ont pas fait échouer cette exécution. Cette confirmation ne prouve pas à elle seule l’état actuel du dépôt local.

La Phase 1 — Initialisation technique est terminée. La Phase 2 — Identité et Profils est en cours. La conception est validée (ADR-036 et ADR-037) et l'utilisateur a explicitement autorisé le développement de ce module.

Le premier socle de persistance est réalisé : modèles SQLAlchemy `User` et `Profile`, énumérations des rôles et états de compte, migration Alembic `163e90e99337` appliquée à PostgreSQL, configuration d'une base de test dédiée `ideaboard_test` et quatre tests d'intégrité supplémentaires. Les six tests backend réussissent et Ruff ne signale aucune erreur.

Les parcours métier ne sont pas encore implémentés : inscription, vérification e-mail, authentification, sessions, réinitialisation du mot de passe, gestion fonctionnelle des profils et propositions de compétences restent à développer.

Les documents restent la référence. Les choix secondaires sont fixés par défaut et documentés aux jalons utiles. Les préalables opérationnels et juridiques à une ouverture réelle ne bloquent pas le développement local du MVP.

---

## 11. Gouvernance documentaire

Les cinq fichiers Markdown du pack constituent la référence de travail. Le fichier 04 tient le journal des décisions ADR-001 à ADR-037 et l’état d’avancement. Appliquer la méthode de travail allégée ADR-037 : coder par lots fonctionnels, choisir des valeurs par défaut pour les détails secondaires, mettre à jour les documents aux jalons utiles et éviter les révisions documentaires complètes sans nécessité. Les versions anciennes ou les copies historiques ne sont pas normatives.
