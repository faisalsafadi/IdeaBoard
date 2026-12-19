# IdeaBoard — Project Tracker

**Version :** 3.7 — premier socle de persistance Identité et Profils réalisé | **Date :** 2026-12-15

## 1. État général

- Phase actuelle : Phase 2 — Identité et Profils ; développement autorisé et en cours.
- Phase 1 — Initialisation technique : terminée selon les contrôles locaux et la confirmation utilisateur de la CI GitHub Actions.
- Premier socle de persistance du module Identité et Profils réalisé le 2026-12-15.
- Modèles SQLAlchemy `User` et `Profile` créés, avec énumérations `UserRole` et `UserStatus`.
- Migration Alembic `163e90e99337` (`create_users_and_profiles`) générée et appliquée à la base PostgreSQL `ideaboard`.
- Base de test dédiée `ideaboard_test` configurée ; les tests utilisent cette base avec une vérification de sécurité.
- Quatre tests supplémentaires couvrent l'unicité insensible à la casse des e-mails et noms d'utilisateur, l'intégrité de la relation profil-utilisateur et la suppression en cascade.
- Vérifications locales confirmées le 2026-12-15 : 6 tests backend Pytest réussis et `ruff check app tests migrations` réussi.
- `alembic current` confirme `163e90e99337 (head)`.
- Aucune route métier ni aucun parcours fonctionnel d'inscription, de vérification e-mail, de connexion ou de gestion du profil n'est encore implémenté.
- Les socles frontend React/TypeScript/Vite et backend FastAPI sont initialisés.
- PostgreSQL 16/Docker Compose configurés et testés : service `db`, base `ideaboard`, port hôte `127.0.0.1:5432`, volume `ideaboard-postgres-data`.
- `.env` local non versionné et `.env.example` avec valeurs fictives ; ressources Docker isolées des autres projets.
- Socle frontend : React, TypeScript, Vite, Tailwind CSS, Vitest, Testing Library et Prettier ; 1 test frontend réussi et build de production réussi selon les contrôles précédents rapportés.
- Dernier commit confirmé : `b7de6c9` (`ci: update GitHub Actions versions`), poussé sur `origin/main`. Les modifications actuelles ne sont pas commitées ni poussées.
- CI GitHub Actions confirmée après la mise à jour des actions ; le détail historique du run `48777280731` est conservé dans le journal.
- Environnement de développement : Ubuntu Linux. Cible d'exploitation locale du MVP : Windows.
- Les décisions ADR-001 à ADR-037 restent conservées. Les décisions ID-01 à ID-13 du module Identité et Profils sont validées.

## 2. Décisions confirmées

# Journal des décisions

| ID | Décision | Statut | Motif |
|---|---|---|---|
| ADR-001 | Application web responsive | Validée | Démontrer le Full Stack sans multiplier les plateformes |
| ADR-002 | React + TypeScript | Validée | Frontend moderne et typé |
| ADR-003 | Python + FastAPI | Validée | API structurée et documentation OpenAPI |
| ADR-004 | PostgreSQL | Validée | Relations et intégrité des données |
| ADR-005 | Monolithe modulaire | Validée | Simplicité du MVP |
| ADR-006 | Public cible : tout le monde | Validée | Plateforme ouverte |
| ADR-007 | Créateur conserve ses droits | Validée | Principe central du produit |
| ADR-008 | Contributions bénévoles et rémunérées ; une proposition peut être liée à un besoin ou spontanée ; un besoin peut recevoir plusieurs propositions ; le créateur peut fermer le besoin lorsqu’il ne recherche plus d’aide après acceptation d’une proposition | Validée | Flexibilité des collaborations et contrôle du créateur |
| ADR-009 | Idées publiques et privées sur invitation nominative ; invitations réservées aux membres inscrits, notifiées en interne, acceptables ou refusables, révocables par le créateur, expirant après 7 jours sans réponse et renvoyables après expiration ; une invitation acceptée reste valable jusqu’à révocation | Validée | Permettre partage et contrôle d’accès |
| ADR-010 | Français et anglais | Validée | Public bilingue et portée internationale |
| ADR-011 | Thèmes clair et sombre | Validée | Préférence utilisateur |
| ADR-012 | Licence MIT pour le logiciel | Validée | Licence simple et permissive |
| ADR-013 | Hébergement local uniquement pour MVP | Validée | Pas de service public à gérer au départ |
| ADR-014 | Pas de paiement dans le MVP | Validée | Réduire risques et complexité |
| ADR-015 | Les idées utilisent six statuts : Brouillon, Ouverte, En cours, En pause, Terminée et Archivée ; le créateur peut modifier le statut de son idée | Validée | Cycle de vie lisible sans multiplier les états |
| ADR-016 | Le créateur peut restaurer une idée archivée en choisissant le statut Ouverte ou En cours | Validée | Permettre de reprendre une idée sans perdre son historique |
| ADR-017 | Le créateur peut librement choisir le statut de son idée parmi les six statuts, sans parcours de transition imposé ; une idée archivée ne peut être restaurée qu’en statut Ouverte ou En cours | Validée | Éviter des transitions artificiellement bloquantes |
| ADR-018 | Le créateur peut publier des mises à jour de son idée avec un titre et un texte ; il peut modifier ou supprimer ses propres mises à jour. Elles sont affichées de la plus récente à la plus ancienne et respectent la confidentialité de l’idée | Validée | Informer les membres de l’avancement tout en protégeant les idées privées |
| ADR-019 | Trois niveaux de permissions : membre, modérateur et administrateur. Le modérateur traite les signalements, masque temporairement un contenu et suspend temporairement un compte. L’administrateur possède ces permissions et gère les rôles ainsi que la nomination et le retrait des modérateurs. Le créateur conserve la gestion de ses idées. Les modérateurs n’ont pas d’accès automatique aux idées privées. | Validée | Définir une modération proportionnée et une séparation claire des responsabilités |
| ADR-020 | Aucun accès général aux idées privées pour les modérateurs. Si un signalement concerne une idée privée, le modérateur chargé du dossier peut accéder exceptionnellement aux seules informations nécessaires à son examen ; chaque accès de ce type est journalisé. | Validée | Permettre le traitement des signalements sans ouvrir les idées privées à la consultation générale |
| ADR-021 | Politique de suppression et conservation : suppression de compte sur demande avec désactivation du profil public et suppression/anonymisation des données personnelles selon les obligations applicables ; suppression d’idée par son créateur avec retrait immédiat des espaces utilisateurs ; suppression des commentaires par leur auteur avec indication neutre éventuellement conservée pour le contexte ; retrait des propositions de contribution avant acceptation, puis préservation de l’historique nécessaire après acceptation ; suppression des mises à jour par le créateur ; historique des signalements et actions de modération conservé avec accès restreint. Les durées restent à définir selon les obligations applicables. | Validée | Préserver les droits des utilisateurs et l’historique nécessaire sans conservation indéfinie arbitraire |
| ADR-022 | Profils : nom d’affichage, biographie, compétences et intérêts visibles par défaut et masquables individuellement ; adresse e-mail privée par défaut ; photo de profil modifiable ou supprimable. Réactions : une réaction simple par membre et par idée, ajoutable/retirable ; compteur visible sur les idées publiques seulement. Favoris : liste privée accessible uniquement à son propriétaire ; aucun avis au créateur ; favoris distincts des réactions. | Validée | Donner le contrôle de la visibilité du profil et garder des interactions simples et privées |
| ADR-023 | Sécurité et exploitation locale : sessions par cookies HttpOnly, Secure et SameSite avec protection CSRF ; pas de jeton sensible dans localStorage ; mots de passe Argon2id ; limitation des tentatives ; réinitialisation par jeton temporaire à usage unique ; Mailpit local avec Docker ; secrets via variables d’environnement non versionnées ; images JPEG/PNG/WebP, 5 Mo et 2 560 × 2 560 pixels maximum ; API `/api/v1`, pagination `page`/`page_size` plafonnée à 50 ; Windows, Docker et PostgreSQL, localhost par défaut, LAN éventuellement plus tard, aucun accès public Internet pour le MVP ; aucun système de sauvegarde/restauration dans le MVP ; dépôt public MIT, contributions par Pull Request examinées avant intégration. | Validée | Sécurité, simplicité locale et contribution ouverte maîtrisée |
| ADR-024 | Champ `location` conservé dans le profil, visible par défaut et masquable individuellement comme les autres champs facultatifs. | Validée | Permettre au membre de partager sa localisation tout en gardant le contrôle de sa visibilité |
| ADR-025 | Les profils publics sont visibles par tous les visiteurs, sans authentification préalable. | Validée | Favoriser la découverte et la prise de contact, sans exposer de données privées |
| ADR-026 | Gestion complète des comptes par l’administrateur : consultation, suspension, réactivation, suppression et changement de rôle global. | Validée | Donner à l’administration les moyens d’assurer la modération et la conformité |
| ADR-027 | Notification interne aux membres invités (invitation acceptée et non révoquée) lors de la publication d’une mise à jour sur une idée privée. Les idées publiques ne génèrent pas de notification d’invité. | Validée | Informer utilement les personnes autorisées sans élargir la diffusion |
| ADR-028 | Modification encadrée des statuts d’idée par les modérateurs : uniquement dans le cadre du traitement d’un signalement, motif obligatoire, journalisation, notification du créateur, statuts cibles limités à En pause et Archivée. Le créateur peut restaurer. | Validée | Permettre une modération proportionnée sans donner un droit général sur les idées |
| ADR-029 | Les membres autorisés à consulter une idée peuvent commenter directement chacune de ses mises à jour et répondre aux commentaires. Ces discussions héritent des droits d’accès de l’idée ; les réponses restent rattachées à la même mise à jour. | Validée | Permettre des échanges contextualisés sur l’avancement sans contourner la confidentialité |
| ADR-030 | Lorsqu’une idée est supprimée par son créateur, l’idée et tous ses contenus associés (commentaires, mises à jour, propositions de contribution, notifications et historiques associés) deviennent immédiatement invisibles aux utilisateurs ; toutes les invitations liées sont révoquées. Seules les traces strictement nécessaires peuvent être conservées avec un accès restreint, notamment certains éléments d’audit ou l’historique d’une contribution déjà acceptée. Les durées et modalités précises de conservation restent à définir. | Validée | Assurer une disparition cohérente des contenus sans empêcher la conservation limitée des traces nécessaires |
| ADR-031 | Les fichiers téléversés associés à un contenu supprimé deviennent immédiatement inaccessibles aux utilisateurs, sont conservés temporairement pendant 30 jours à compter de la suppression du contenu, puis supprimés définitivement, sauf obligation de conservation applicable. | Validée | Éviter une suppression technique immédiate tout en encadrant la durée de conservation des fichiers |
| ADR-032 | La photo de profil est supprimée immédiatement lorsque son propriétaire la supprime volontairement, la remplace ou supprime son compte ; elle ne bénéficie pas du délai de conservation de 30 jours applicable aux fichiers associés aux contenus supprimés. | Validée | Distinguer les photos de profil des fichiers associés aux contenus et éviter de conserver une ancienne photo inutilement |
| ADR-033 | Mesures de modération : masquage d’un contenu ou suspension d’un compte pour 1, 3, 7, 14 ou 30 jours (7 jours par défaut, 30 jours maximum par mesure). Contenus masquables : idées, commentaires, mises à jour, suggestions, besoins et propositions de contribution. Consultation des journaux d’audit réservée aux administrateurs ; conservation 12 mois après création. Signalements conservés 12 mois après clôture. Conservation prolongée uniquement pour incident en cours ou obligation applicable, avec justification et accès restreint. Purge des fichiers associés à un contenu supprimé exécutée quotidiennement après le délai de 30 jours. | Validée | Fixer des règles simples et prévisibles pour le MVP |
| ADR-034 | Aucun système de sauvegarde ou de restauration n’est prévu ni développé dans le MVP. | Validée | Respecter le périmètre local simple défini pour la première version |
| ADR-035 | Environnement principal de développement : Ubuntu Linux ; cible d’exploitation locale du MVP : Windows, conformément à l’ADR-023. Configuration PostgreSQL IdeaBoard : PostgreSQL 16 via Docker Compose, service `db`, base `ideaboard`, port hôte limité à `127.0.0.1:5432` et volume dédié `ideaboard-postgres-data`. Ne réutiliser aucun conteneur ni volume d’un autre projet. Cette décision valide la conception, pas la création ou le démarrage de la configuration. | Validée | Séparer clairement l’environnement de développement, la cible MVP et les ressources Docker des autres projets |
| ADR-036 | Validation du lot Identité et Profils ID-01 à ID-13 : nom d’utilisateur défini après vérification e-mail ; mot de passe 12–128 caractères sans composition obligatoire ; jeton de vérification 24 h et jeton de récupération 1 h, à usage unique ; renvoi vérification 3/h/compte et 10/h/IP avec délai 60 s ; récupération 3/h/adresse et 10/h/IP avec délai 60 s ; compte non vérifié limité au parcours de vérification ; invalidation de toutes les sessions après réinitialisation par e-mail ; états `pending_verification`, `active`, `suspended`, `deletion_pending` distincts des rôles ; propositions de compétences soumises par les membres et validées par un administrateur ; aucun niveau de maîtrise dans le MVP ; seuils anti-abus et routes API auth/profil validés comme décrits dans le fichier 02 | Validée | Fixer une conception cohérente et sécurisée du module avant toute implémentation |
| ADR-037 | Méthode de travail accélérée et valeurs par défaut du module Identité et Profils : 5 échecs de validation de jeton par IP/15 min ; après changement de mot de passe authentifié, invalider les autres sessions et conserver la session courante après rotation de son identifiant ; ajouter les routes de soumission/consultation/modération des propositions de compétences et exiger un motif de refus. Les détails secondaires sont tranchés par défaut et consignés au fil du code ; documentation mise à jour aux jalons, pas de cycle de validation documentaire exhaustif avant chaque lot. | Validée | Réduire le temps de conception répétitive et consacrer l’essentiel de l’effort à la réalisation et aux tests |

## 3. Roadmap

# Roadmap IdeaBoard

## Phase 0 — Conception
- [x] Vision et public cible
- [x] Propriété et collaboration
- [x] Visibilité publique / privée sur invitation
- [x] Français / anglais
- [x] Thèmes clair / sombre
- [x] Licence MIT
- [x] Hébergement local uniquement
- [x] Validation finale des documents

## Phase 1 — Initialisation technique (terminée)
- [x] Créer le dépôt et les dossiers frontend/backend
- [x] Initialiser React, TypeScript et Vite (configuration de base et affichage navigateur vérifiés selon le compte rendu du 2026-11-20)
- [x] Configurer le socle initial FastAPI (application, routes de base et documentation Swagger)
- [x] Configurer PostgreSQL et Docker Compose (configuration et tests confirmés par le compte rendu utilisateur)
- [x] Ajouter `.env.example`
- [x] Ajouter CI minimale et confirmer son exécution GitHub Actions (run `48777280731`, commit `a564ba3`, deux jobs réussis)
- [x] Préparer l’environnement Python backend et figer les dépendances (`requirements.txt` et `requirements-dev.txt`)
- [x] Ajouter les premiers tests backend (2 tests réussis avec `python -m pytest -v`)
- [x] Vérifier le code backend avec Ruff (`ruff check app tests`)
- [x] Initialiser les outils frontend de test et de qualité : Vitest/React Testing Library (1 test réussi), Prettier (contrôle réussi) et build Vite de production (selon le compte rendu du 2026-11-20)
- [x] Examiner et résoudre l’avertissement Starlette/HTTPX : ajout de `httpx2==2.16.0` dans `requirements-dev.txt`, installation reproductible vérifiée et deux tests réussis sans avertissement
- [x] Mettre à jour les versions des actions GitHub concernées : `actions/checkout@v7` et `actions/setup-python@v7`.
- [x] Vérifier `git diff --check`.
- [x] Committer et pousser la mise à jour des actions GitHub.
- [x] Vérifier que la branche `main` est synchronisée avec `origin/main` et que l'arbre de travail est propre.
- [x] Confirmer auprès de l'utilisateur la réussite de l'exécution GitHub Actions associée à la mise à jour.

Commit de maintenance confirmé :
`b7de6c9 ci: update GitHub Actions versions`

La Phase 1 est clôturée. Cette clôture concerne uniquement les socles techniques et les contrôles de qualité. Elle ne signifie pas que des fonctionnalités métier sont implémentées.

## Phase 2 — Identité et profils

### Conception et documentation — terminée le 2026-12-15
- [x] Valider le parcours d'inscription.
- [x] Valider le parcours de connexion et de déconnexion.
- [x] Valider les règles de vérification d'adresse e-mail.
- [x] Valider les règles de réinitialisation du mot de passe.
- [x] Valider les règles de gestion des sessions.
- [x] Valider les états de compte.
- [x] Valider les champs du profil et les règles de visibilité.
- [x] Valider la gestion des compétences et des intérêts.
- [x] Valider les règles de photo de profil.
- [x] Valider les permissions et contrôles d'accès.
- [x] Valider les seuils anti-abus et les durées des jetons.
- [x] Harmoniser les cinq documents après validation (révision 3.5).

### Développement — non commencé
- [ ] Modèles et migrations d'identité.
- [ ] Inscription.
- [ ] Vérification d'adresse e-mail.
- [ ] Connexion et déconnexion.
- [ ] Gestion des sessions.
- [ ] Réinitialisation et modification du mot de passe.
- [ ] Consultation et modification du profil.
- [ ] Gestion des compétences et intérêts.
- [ ] Gestion de la photo de profil.
- [ ] Contrôles d'autorisation.
- [ ] Tests backend et frontend.
- [ ] Tests de sécurité et tests E2E du module.

## Phase 3 — Idées
- [ ] CRUD des idées
- [ ] Mises à jour de projet (publication, modification, suppression et affichage chronologique)
- [ ] Catégories et tags
- [ ] Fil public et recherche
- [ ] Visibilité privée
- [ ] Invitations, acceptation/refus, expiration à 7 jours, renvoi après expiration et révocation
- [ ] Notifications des invités sur mise à jour d’idée privée
- [ ] Tests d'accès privé

## Phase 4 — Communauté
- [ ] Commentaires et réponses sur les idées et directement sur leurs mises à jour
- [ ] Réactions et favoris
- [ ] Suggestions d'amélioration

## Phase 5 — Contributions
- [ ] Besoins du projet
- [ ] Propositions bénévoles / rémunérées, liées à un besoin ou spontanées
- [ ] Acceptation, refus et demande de précisions
- [ ] Historique de statut

## Phase 6 — Finition MVP
- [ ] Notifications internes
- [ ] Signalements et modération
- [ ] Modification encadrée des statuts par les modérateurs
- [ ] Gestion complète des comptes par l’administrateur
- [ ] Traductions FR / EN
- [ ] Thèmes clair / sombre
- [ ] Tests E2E
- [ ] Documentation d'installation locale
- [ ] Captures d'écran et version 0.1.0

## Hors périmètre de cette roadmap
Messagerie temps réel, paiements, financement participatif, signature de contrats, app mobile et IA.

## Décisions Identité et Profils — validées le 2026-12-15

Les treize points ID-01 à ID-13 ont été validés en bloc par l'utilisateur et sont regroupés dans ADR-036. Les règles détaillées sont intégrées dans `02_TECHNICAL_DESIGN.md` et `03_PRODUCT_SPECIFICATION.md`. Il ne reste aucune décision ouverte parmi ces treize IDs.

| ID | Décision validée | Référence |
|---|---|---|
| ID-01 | Nom d'utilisateur après vérification de l'e-mail, lors de la configuration initiale du profil | ADR-036 / fichier 02 |
| ID-02 | Mot de passe 12 à 128 caractères, espaces et Unicode acceptés, sans complexité obligatoire, Argon2id | ADR-036 / fichiers 02 et 03 |
| ID-03 | Jeton de vérification à usage unique, expiration 24 h | ADR-036 / fichiers 02 et 03 |
| ID-04 | Renvoi : 3/h/compte, 10/h/IP, délai minimal 60 s par compte | ADR-036 / fichiers 02 et 03 |
| ID-05 | Compte non vérifié limité au parcours de vérification ; lecture publique sans connexion maintenue | ADR-036 / fichiers 02 et 03 |
| ID-06 | Jeton de réinitialisation à usage unique, expiration 1 h | ADR-036 / fichiers 02 et 03 |
| ID-07 | Récupération : 3/h/adresse, 10/h/IP, délai minimal 60 s par adresse | ADR-036 / fichiers 02 et 03 |
| ID-08 | Invalidation de toutes les sessions après réinitialisation par e-mail | ADR-036 / fichiers 02 et 03 |
| ID-09 | États `pending_verification`, `active`, `suspended`, `deletion_pending`, distincts des rôles | ADR-036 / fichiers 02 et 03 |
| ID-10 | Proposition de nouvelles compétences par les membres, validation/refus par administrateur | ADR-036 / fichiers 02 et 03 |
| ID-11 | Aucun niveau de maîtrise des compétences dans le MVP | ADR-036 / fichiers 02 et 03 |
| ID-12 | Seuils anti-abus initiaux validés ; détails dans les fichiers 02 et 03 | ADR-036 / fichiers 02 et 03 |
| ID-13 | Liste des routes d'authentification et de profil, dont la route CSRF, validée | ADR-036 / fichier 02 |

## 4. Points pouvant être traités après le démarrage du MVP

- Finaliser les motifs de signalement et la procédure de contestation avant toute ouverture à des utilisateurs réels.
- Vérifier juridiquement les durées de conservation et exceptions avant toute exploitation réelle ; les durées ADR-033 sont des valeurs opérationnelles initiales du MVP, pas un avis juridique.
- Définir les modalités détaillées de suppression/anonymisation des comptes et les cas où une conservation est légalement nécessaire.
- Vérifier les paramètres exacts des cookies, notamment SameSite et le comportement de Secure en localhost.
- Les détails d’implémentation retenus par défaut sont consignés en ADR-037 ; ne rouvrir ces points que si l’implémentation révèle un problème.
- Vérifier les versions et compatibilités des dépendances pendant l’initialisation technique.

Aucun système de sauvegarde/restauration n’est dans le périmètre du MVP (ADR-034).

## 5. Journal de suivi

| Date | Événement | État |
|---|---|---|
| 2026-11-01 | Création du pack documentaire ChatGPT de cinq fichiers | En cours de validation |
| 2026-11-02 | Validation des six statuts d’idée et mise à jour des documents produit, technique, master et tracker | Validée |
| 2026-11-02 | Validation de la liberté de changement entre les six statuts (ADR-017) et mise à jour des documents | Validée |
| 2026-11-02 | Validation des règles de mises à jour de projet (ADR-018) et mise à jour des documents | Validée |
| 2026-11-02 | Validation de la répartition des rôles et permissions de modération (ADR-019) et mise à jour des documents | Validée |
| 2026-11-02 | Validation de l’accès exceptionnel et limité aux idées privées signalées, avec journalisation (ADR-020) et mise à jour documentaire | Validée |
| 2026-11-02 | Validation de la politique de suppression et de conservation des contenus (ADR-021) et mise à jour documentaire | Validée |
| 2026-11-02 | Validation des règles de profils, réactions et favoris (ADR-022) et mise à jour documentaire | Validée |
| 2026-11-02 | Validation du lot sécurité, authentification, images, pagination, hébergement et contributions GitHub (ADR-023). La mention initiale des sauvegardes a été explicitement retirée du périmètre MVP par ADR-034. | Validée puis précisée par ADR-034 |
| 2026-11-02 | Revue croisée des cinq copies de travail ; intégration des décisions détaillées sur contributions et invitations ; identification des derniers points ambigus | En cours de validation documentaire |
| 2026-11-03 | Intégration des décisions sur localisation masquable (ADR-024), profils publics visibles par tous (ADR-025), gestion complète des comptes par l’administrateur (ADR-026), notification des invités sur mise à jour d’idée privée (ADR-027) et modification encadrée des statuts par les modérateurs (ADR-028) | Validée |
| 2026-11-03 | Mise à jour des cinq documents de référence ; questions ouvertes résolues retirées du tracker | En cours de validation documentaire |
| 2026-11-04 | Six corrections de cohérence validées par l’utilisateur et intégrées dans cette révision documentaire ; validation finale globale des cinq documents encore attendue | En cours de validation documentaire |
| 2026-11-08 | Validation de la possibilité pour les membres autorisés de commenter directement chaque mise à jour de projet (ADR-029) ; exigences, modèle technique, roadmap et contexte de reprise mis à jour | Validée |

| 2026-11-08 | Validation de la règle détaillée de suppression d’une idée et de ses contenus associés (ADR-030) ; mise à jour des cinq documents | Validée |
| 2026-11-08 | Validation d’une conservation temporaire de 30 jours des fichiers téléversés associés à un contenu supprimé (ADR-031) ; mise à jour documentaire | Validée |
| 2026-11-08 | Validation de la suppression immédiate des photos de profil lorsqu’elles sont supprimées, remplacées ou que le compte est supprimé (ADR-032) ; mise à jour des cinq documents | Validée |
| 2026-11-15 | Initialisation du socle backend : environnement Python, dépendances, application FastAPI, routes `/` et `/health`, documentation Swagger, deux tests Pytest réussis et contrôle Ruff réussi ; avertissement Starlette/HTTPX à examiner | Réalisé ; Phase 1 en cours |
| 2026-11-16 | Résolution de l’avertissement Starlette/HTTPX : ajout de `httpx2==2.16.0` à `requirements-dev.txt` ; réinstallation depuis le fichier réussie, `pip check` sans dépendance cassée et deux tests Pytest réussis sans avertissement | Réalisé ; Phase 1 en cours |
| 2026-11-20 | Initialisation du socle frontend : configuration React/TypeScript/Vite, structure des dossiers, premier affichage navigateur, tests Vitest (1 test), Prettier et build de production vérifiés selon le compte rendu de session ; 8 fichiers `.gitkeep` de `features/` confirmés comme suivis par Git | Réalisé selon le compte rendu ; Phase 1 en cours |

| 2026-11-22 | Validation de la liste des routes frontend et de leur classification d'accès : routes publiques, membres connectés et modération ; `/ideas/:id` varie selon la visibilité de l'idée. Intégration dans la conception technique et le contexte de reprise. | Validée ; aucune implémentation lancée |
| 2026-11-23 | Validation de l'organisation des layouts frontend, des menus public/membre/modération, des redirections de connexion et déconnexion, et des pages d'erreur | Validée ; aucune implémentation lancée |
| 2026-11-27 | Validation du contrat API général : format des réponses réussies, pagination et format standard des erreurs | Validée ; documentation locale à mettre à jour ; aucune implémentation commencée |
| 2026-11-27 | Validation de la convention générale des codes HTTP et des comportements frontend associés | Validée ; documentation locale à mettre à jour ; aucune implémentation commencée |
| 2026-11-27 | Validation des règles générales de pagination API : page initiale, taille par défaut et maximale, gestion des paramètres invalides, calcul du total et application des autorisations | Validée ; documentation locale à mettre à jour ; aucune implémentation commencée |
| 2026-11-27 | Validation des conventions générales de filtres et de tri des listes API : filtres documentés et validés côté backend, respect des autorisations, champs de tri autorisés et ordre stable | Validée ; documentation locale à mettre à jour ; aucune implémentation commencée |
| 2026-11-27 | Validation des règles générales de validation des données API : schémas Pydantic, champs et formats, rejet des champs inconnus, codes d'erreur et messages localisés | Validée ; documentation locale à mettre à jour ; aucune implémentation commencée |

| 2026-11-28 | Validation des sessions : expiration après 1 heure d'inactivité, durée absolue de 12 heures, invalidation serveur au logout/expiration, aucun remember-me MVP | Validée ; intégrée au fichier 02 |
| 2026-11-28 | Consolidation des conventions API : réponses réussies, codes HTTP, pagination, filtres/tri et validation des entrées | Validée ; intégrée au fichier 02 |
| 2026-11-28 | Réconciliation complète du pack documentaire : versions, statut de code, ADR-001 à ADR-034, règles de mises à jour et continuité | Révision documentaire consolidée ; aucune fonctionnalité métier commencée |
| 2026-11-29 | Validation de l’environnement principal Ubuntu, maintien de Windows comme cible d’exploitation locale du MVP et validation de la configuration de conception PostgreSQL 16/Docker Compose (service `db`, base `ideaboard`, port `127.0.0.1:5432`, volume `ideaboard-postgres-data`) ; isolation des ressources Docker des autres projets | ADR-035 validée ; configuration non créée, aucun conteneur démarré |
| 2026-12-07 | Configuration PostgreSQL/Docker Compose créée et testée ; CI minimale créée dans `.github/workflows/ci.yml` et commitée localement dans le commit `aa3e50b` sur `main` ; arbre de travail propre selon le dernier contrôle utilisateur ; aucun push GitHub confirmé ; aucune fonctionnalité métier commencée | Socles techniques initialisés ; Phase 1 en cours ; exécution GitHub Actions à vérifier |


| 2026-12-14 | Confirmation de la CI GitHub Actions : run `48777280731`, commit `a564ba3` sur `main`, deux jobs réussis, durée 22 s ; deux avertissements non bloquants de dépréciation Node.js 20 consignés ; pack documentaire harmonisé en v3.3 | Vérification CI terminée ; contrôle Git local et maintenance des actions encore à planifier |
| 2026-12-14 | Mise à jour de `actions/checkout` vers `v7` et de `actions/setup-python` vers `v7`, vérification du diff, commit `b7de6c9` et push sur `origin/main` ; arbre de travail propre et branche synchronisée selon le contrôle utilisateur | Maintenance CI terminée |
| 2026-12-14 | Contrôles locaux confirmés : 2 tests Pytest, Ruff, 1 test Vitest, Prettier et build frontend réussis ; exécution GitHub Actions confirmée par l'utilisateur après la mise à jour des actions | Phase 1 terminée |
| 2026-12-14 | Préparation de la conception détaillée du module Identité et Profils : inscription, authentification, sessions, vérification e-mail, réinitialisation, profils, compétences, sécurité et tests | Proposition documentaire en attente de validation ; aucun développement métier commencé |
| 2026-12-15 | Validation en bloc par l’utilisateur des 13 décisions ID-01 à ID-13 ; création d’ADR-036 et harmonisation des cinq documents en version 3.6 | Conception documentaire de la Phase 2 validée ; aucun développement métier commencé ni autorisé |
| 2026-12-15 | Création des modèles SQLAlchemy `User` et `Profile`, des énumérations de rôles et d'états, génération et application de la migration Alembic `163e90e99337`, configuration de la base de test `ideaboard_test` et ajout de quatre tests d'intégrité ; six tests Pytest et Ruff réussis | Premier socle de persistance réalisé ; Phase 2 en cours ; aucun parcours métier encore implémenté |

## 6. Règle de mise à jour

Mettre à jour ce fichier aux jalons fonctionnels : décision structurante, lot implémenté, test important, blocage ou livraison. Les choix secondaires sont pris par défaut par l’assistant et consignés dans le même lot. Ne jamais cocher une tâche sans preuve ou confirmation.

## 8. Continuité technique consolidée — 2026-12-15

### Frontend
- Socle initialisé avec React 19, React DOM 19, TypeScript, Vite, Vitest, Testing Library et Prettier.
- Les routes, layouts, menus et règles d'accès sont documentés dans le fichier 02.
- Aucune fonctionnalité métier frontend du module Identité et Profils n'est encore implémentée.

### Backend et persistance
- Backend initialisé avec Python, FastAPI, SQLAlchemy, Alembic, Pytest et Ruff.
- Modèles SQLAlchemy `User` et `Profile` créés.
- Énumérations `UserRole` et `UserStatus` créées.
- Migration Alembic `163e90e99337` (`create_users_and_profiles`) appliquée.
- Tables `users` et `profiles` présentes dans PostgreSQL, avec contraintes d'intégrité, index uniques insensibles à la casse et relation avec suppression en cascade.
- Base de test dédiée `ideaboard_test`, utilisée automatiquement par Pytest et protégée par une vérification du nom de base.
- Vérifications confirmées : migration au niveau `head`, six tests Pytest réussis et Ruff sans erreur.

### Infrastructure
- PostgreSQL 16 via Docker Compose : service `db`, base `ideaboard`, port `127.0.0.1:5432`, volume `ideaboard-postgres-data`.
- `.env` non versionné ; `.env.example` contient des valeurs fictives.
- CI GitHub Actions confirmée ; dernière maintenance des actions dans le commit `b7de6c9`.

### État fonctionnel
Le socle de persistance est réalisé, mais les parcours métier restent à développer :
- Inscription et vérification de l'adresse e-mail.
- Connexion, déconnexion et gestion des sessions.
- Réinitialisation et modification du mot de passe.
- Configuration initiale et gestion du profil.
- Consultation des profils publics.
- Compétences et propositions de compétences.

### Prochaine tâche
Commencer le parcours d'inscription et de vérification de l'adresse e-mail, en respectant les exigences FR-AUTH-01 et FR-AUTH-04 et les décisions ADR-036 et ADR-037.

L'autorisation de développement du module Identité et Profils a déjà été accordée. Elle couvre le code, les tests et les corrections nécessaires au module. Aucun commit ni push sans autorisation explicite distincte.
