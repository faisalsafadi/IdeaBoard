# IdeaBoard — Project Tracker

**Version :** 3.3 — confirmation de la CI GitHub Actions | **Date :** 2026-12-14

## 1. État général

- Phase actuelle : Phase 1 — Initialisation technique ; vérification CI GitHub terminée, clôture globale de la phase à confirmer après les derniers contrôles documentaires/techniques.
- Socles frontend React/TypeScript/Vite et backend FastAPI initialisés.
- PostgreSQL 16/Docker Compose configurés et testés : service `db`, base `ideaboard`, port hôte `127.0.0.1:5432`, volume `ideaboard-postgres-data`.
- `.env` local non versionné et `.env.example` avec valeurs fictives ; ressources Docker isolées des autres projets.
- Résultats rapportés par l’utilisateur : 2 tests backend Pytest réussis, contrôle Ruff réussi, 1 test frontend Vitest réussi, contrôle Prettier réussi et build de production frontend réussi.
- Workflow `.github/workflows/ci.yml` exécuté avec succès sur GitHub Actions : run `48777280731`, commit `a564ba3` (`a564ba3080d82907db14d3620ded5cf7e1e56ecb`), branche `main`, message `docs: reconcile project documentation v3.2`, durée 22 secondes.
- Jobs GitHub réussis : `Backend - tests and lint` et `Frontend - tests and build`. Le résumé frontend confirme 1 fichier de test et 1 test réussis ; le nombre de tests backend de ce run n’est pas établi par la capture.
- Deux avertissements non bloquants signalés par GitHub : dépréciation de Node.js 20 pour `actions/checkout@v4` et `actions/setup-python@v5`.
- Le commit initial `aa3e50b` reste un élément historique du suivi ; le run confirmé porte sur `a564ba3`. L’état actuel du dépôt local (branche, synchronisation et arbre de travail) reste à vérifier séparément.
- Aucune fonctionnalité métier commencée. La documentation produit reste la source de référence pour la suite.
- Code applicatif : démarré ; le socle backend FastAPI et le socle frontend React/TypeScript/Vite sont initialisés selon les comptes rendus de travail.
- Dernières décisions intégrées : ADR-033 (durées de modération et conservation des journaux), ADR-034 (absence de sauvegarde dans le MVP) et ADR-035 (Ubuntu comme environnement principal de développement et configuration PostgreSQL/Docker Compose validée).
- Backend réalisé et vérifié : environnement Python virtuel, dépendances principales et outils de développement installés ; `app/main.py` créé ; routes `/` et `/health` opérationnelles ; documentation Swagger accessible ; deux tests Pytest réussis ; contrôle Ruff réussi.
- Backend : `requirements-dev.txt` inclut `pytest==9.2.0`, `httpx==0.28.1`, `httpx2==2.16.0` et `ruff==0.17.4` (en plus de `requirements.txt`). Installation et `python -m pip check` vérifiés ; `python -m pytest -v` donne 2 tests réussis sans avertissement Starlette/HTTPX.
- Frontend, selon le compte rendu du 2026-11-20 : structure initiale organisée ; React, TypeScript, Vite, Tailwind CSS et bibliothèques de base installés ; affichage initial dans le navigateur vérifié ; Vitest et React Testing Library configurés (1 test réussi) ; Prettier configuré et vérifié ; build de production réussi ; commandes `npm test`, `npm run build` et `npx prettier --check` réussies ; installation npm signalée sans vulnérabilité.
- Le compte rendu précise également que les 8 fichiers `.gitkeep` des dossiers `features/` sont déjà suivis par Git. Ne pas les recréer ni les traiter comme un problème d’exclusion.
- Point de vigilance backend connu : `pytest -v` seul ne trouve pas le package `app` dans l’environnement actuel ; utiliser `python -m pytest -v`.
- Les résultats frontend ci-dessus proviennent du compte rendu de session ; ils n’ont pas été vérifiés indépendamment dans le dépôt local par cette mise à jour documentaire.
- Révision documentaire au 2026-12-08 : les cinq fichiers sont révisés en version 3.2. Les décisions ADR-001 à ADR-035 sont conservées. Ubuntu reste l’environnement principal de développement ; Windows reste la cible d’exploitation locale du MVP. PostgreSQL 16/Docker Compose sont configurés et testés ; les socles frontend/backend sont initialisés ; aucune fonctionnalité métier n’est engagée.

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

## Phase 1 — Initialisation technique (en cours)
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

### Vérification GitHub Actions — terminée
- [x] Vérifier l’exécution du workflow GitHub Actions : run `48777280731`, commit `a564ba3` sur `main`, statut `Success`, durée 22 secondes.
- [x] Confirmer les deux jobs : `Backend - tests and lint` et `Frontend - tests and build`.
- [ ] Examiner/mettre à jour les actions GitHub concernées par les avertissements Node.js 20 (`actions/checkout@v4`, `actions/setup-python@v5`). Point de maintenance non bloquant ; aucune mise à jour n’est réalisée dans cette révision documentaire.

### Contrôles restants avant clôture complète de la Phase 1
- [ ] Vérifier localement sous Ubuntu l’état Git du dépôt (branche, synchronisation avec `origin/main`, arbre de travail) ; le run GitHub ne prouve pas l’état local actuel.
- [ ] Examiner les détails complets du job backend si le nombre et le détail des tests doivent être consignés.

## Phase 2 — Identité et profils
- [ ] Inscription / connexion
- [ ] Vérification et réinitialisation e-mail (infrastructure locale de test)
- [ ] Profil et compétences
- [ ] Autorisations de base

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

## 4. Points pouvant être traités après le démarrage du MVP

- Finaliser les motifs de signalement et la procédure de contestation avant toute ouverture à des utilisateurs réels.
- Vérifier juridiquement les durées de conservation et exceptions avant toute exploitation réelle ; les durées ADR-033 sont des valeurs opérationnelles initiales du MVP, pas un avis juridique.
- Définir les modalités détaillées de suppression/anonymisation des comptes et les cas où une conservation est légalement nécessaire.
- Vérifier les paramètres exacts des cookies, notamment SameSite et le comportement de Secure en localhost.
- Fixer la durée de validité des jetons de réinitialisation et les seuils précis de limitation des tentatives lors de l’implémentation de l’authentification.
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

## 6. Règle de mise à jour

Après chaque décision validée ou tâche terminée, mettre à jour ce fichier : état général, roadmap, décisions, questions ouvertes et date. Ne jamais cocher une tâche sans preuve ou confirmation.

## 8. Continuité technique consolidée — 2026-12-14

### Frontend validé (socle initialisé, fonctionnalités métier non implémentées)
- Routes publiques : `/`, `/explorer`, `/ideas/:id` (public uniquement ; idée privée avec contrôle d'accès), `/login`, `/register`, `/profile/:username`.
- Routes membre : `/ideas/new`, `/ideas/:id/edit`, `/projects`, `/contributions`, `/favorites`, `/notifications`, `/settings`, `/invitations`.
- Modération : `/moderation`, réservée modérateurs et administrateurs.
- Layouts : public, membre et modération. Menus, retour après connexion, déconnexion serveur, pages 403/404/500 et expiration de session validés dans le fichier 02.
- Client API centralisé `fetch`, préfixe `/api/v1`, TanStack Query pour cache et invalidation ; pas d'implémentation métier engagée.
- Socle frontend initialisé avec React 19, React DOM 19, TypeScript, Vite, Vitest, Testing Library et Prettier ; 1 test frontend réussi, Prettier vérifié et build de production réussi selon les comptes rendus utilisateur.
- Socle backend initialisé avec Python, FastAPI, SQLAlchemy, Alembic, Pytest et Ruff ; routes `/` et `/health`, configuration initiale et modèle de base présents ; 2 tests Pytest et contrôle Ruff réussis selon les comptes rendus utilisateur.
- PostgreSQL 16/Docker Compose configurés et testés avec le service `db`, la base `ideaboard`, le port `127.0.0.1:5432` et le volume `ideaboard-postgres-data`. `.env` reste non versionné et `.env.example` contient des valeurs fictives.
- CI GitHub Actions confirmée : workflow `.github/workflows/ci.yml`, run `48777280731`, commit `a564ba3` sur `main`, statut `Success`, durée 22 secondes ; jobs backend tests/lint et frontend tests/build réussis. Le résumé frontend indique 1 test réussi.
- Deux avertissements GitHub non bloquants sur Node.js 20 concernent `actions/checkout@v4` et `actions/setup-python@v5` ; suivi de maintenance à planifier.
- Le statut local du dépôt (branche, synchronisation, arbre propre) n’a pas été contrôlé dans cette mise à jour.
- Aucune fonctionnalité métier commencée.

### Prochaine tâche
Effectuer un contrôle Git local sous Ubuntu, sans modifier le code : vérifier la branche, la synchronisation avec `origin/main` et l’état de l’arbre de travail. Ensuite, examiner les avertissements Node.js 20 comme maintenance séparée. Ne pas commencer de fonctionnalité métier sans validation documentaire et autorisation explicite.
