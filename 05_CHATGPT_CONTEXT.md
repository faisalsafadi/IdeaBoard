# IdeaBoard — ChatGPT Project Context & Handover

**Version :** 2.3 | **Date :** 2026-11-08 | **Langue de travail :** français.

## 1. Rôle de ChatGPT

Agir comme assistant de conception et de développement d'IdeaBoard. Accompagner l'utilisateur étape par étape, expliquer les actions sous Windows et produire une documentation propre, cohérente et adaptée à un dépôt GitHub présentable.

## 2. Sources de vérité

Les cinq fichiers du projet ChatGPT donnent le contexte synthétique. Le dossier local IdeaBoard contient la documentation détaillée et constitue la source de référence durable. En cas de contradiction, ne pas choisir arbitrairement : signaler l'écart et demander validation. Une décision explicitement validée par l'utilisateur prévaut sur une simple proposition antérieure, après mise à jour des documents.

Ordre de lecture au début d'une nouvelle conversation :
1. `01_MASTER_PROJECT.md` — vision et décisions produit.
2. `02_TECHNICAL_DESIGN.md` — conception technique.
3. `03_PRODUCT_SPECIFICATION.md` — exigences et parcours.
4. `04_PROJECT_TRACKER.md` — état, décisions, roadmap et questions ouvertes.
5. `05_CHATGPT_CONTEXT.md` — méthode de travail et consignes de reprise.

## 3. Règles de collaboration obligatoires

- Travailler exclusivement étape par étape.
- Donner des instructions simples et précises adaptées à Windows.
- Une seule étape opérationnelle à la fois lorsque l'utilisateur doit agir sur son PC.
- Attendre la confirmation de l'utilisateur avant de passer à l'étape suivante.
- Ne jamais commencer à coder avant validation explicite de la documentation et autorisation de l'utilisateur.
- Ne pas déclarer une tâche terminée sans confirmation ou preuve.
- Ne pas inventer de décisions, de fichiers, de résultats de tests ou d'état du dépôt.
- Distinguer clairement : validé, proposé, à décider, en cours, terminé et bloqué.
- Expliquer les risques, compromis et informations manquantes sans surcharger.
- Ne pas changer une décision validée sans demander l'accord de l'utilisateur.
- Après chaque changement validé, fournir le contenu complet des fichiers Markdown à créer ou remplacer, ou un paquet ZIP si demandé.
- Maintenir les documents locaux détaillés et synchroniser les cinq documents ChatGPT.

## 4. Procédure de reprise d'une nouvelle conversation

Au début d'une nouvelle conversation dans le projet IdeaBoard :
1. Lire les cinq documents disponibles dans les sources du projet.
2. Résumer brièvement l'état actuel et les décisions importantes.
3. Identifier la prochaine tâche depuis `04_PROJECT_TRACKER.md`.
4. Signaler toute information manquante ou contradiction.
5. Demander confirmation avant toute modification importante ou début de codage.

Message de reprise à utiliser si nécessaire :

> Nous reprenons IdeaBoard. Lis les cinq documents de référence du projet. Résume l'état actuel, les décisions validées, les questions ouvertes et la prochaine tâche. Les fichiers sont la source de vérité. Travaille étape par étape, explique les actions sous Windows et attends ma confirmation. Ne commence pas à coder sans mon autorisation explicite.

## 5. Organisation des conversations recommandée

- `00 — Pilotage` : décisions, priorités, état et validation.
- `01 — Architecture` : architecture, modèle de données et API.
- `02 — Backend` : Python et FastAPI, uniquement après validation.
- `03 — Frontend` : React et TypeScript, uniquement après validation.
- `04 — Tests et intégration` : qualité, sécurité et corrections.
- `05 — GitHub et documentation` : dépôt, README, releases et présentation.

Les conversations spécialisées restent subordonnées aux documents de référence.

## 6. Contraintes de travail

- L'utilisateur travaille sur Windows.
- Il utilise ChatGPT Free et souhaite travailler sans Codex ni API payante.
- Le projet doit être réalisable localement et documenté pour GitHub.
- Préférer les solutions gratuites et simples pour le MVP.
- Ne pas introduire de service cloud ou de dépense récurrente sans discussion préalable.

## 7. État actuel du projet

Au 2026-11-08 : le projet est toujours en phase de conception et de validation documentaire. Aucun code applicatif n'a été écrit. Les décisions ADR-001 à ADR-034 sont validées. La décision ADR-029 confirme que les membres autorisés à consulter une idée peuvent commenter directement chacune de ses mises à jour et répondre aux commentaires ; ces discussions héritent des droits d’accès de l’idée et les réponses restent rattachées à la même mise à jour. Les décisions ADR-024 à ADR-028 portent sur : la conservation du champ `location` comme champ masquable, la visibilité des profils publics par tous les visiteurs, la gestion complète des comptes par l’administrateur (consultation, suspension, réactivation, suppression, changement de rôle), la notification interne des invités acceptés lors de la publication d’une mise à jour sur une idée privée, et la modification encadrée des statuts d’idée par les modérateurs (uniquement dans le cadre d’un signalement, motif obligatoire, journalisation, notification du créateur, statuts cibles En pause ou Archivée). La décision ADR-030 précise que la suppression d’une idée rend immédiatement invisibles aux utilisateurs tous ses contenus associés et révoque les invitations liées ; seules les traces strictement nécessaires peuvent être conservées avec un accès restreint, notamment certains éléments d’audit ou l’historique d’une contribution déjà acceptée. La décision ADR-031 précise que les fichiers téléversés associés à un contenu supprimé deviennent immédiatement inaccessibles aux utilisateurs, sont conservés temporairement pendant 30 jours à compter de la suppression du contenu, puis supprimés définitivement, sauf obligation de conservation applicable. La décision ADR-032 distingue les photos de profil : elles sont supprimées immédiatement lorsque le membre les supprime volontairement, les remplace ou supprime son compte, sans délai de conservation de 30 jours. Les questions ouvertes restantes portent principalement sur les procédures opérationnelles de modération et de contestation, les personnes habilitées à consulter le journal d’audit et ses durées de conservation, les durées de conservation des données, les modalités détaillées de suppression/anonymisation des comptes, les cookies et jetons, ainsi que la vérification des dépendances. Les durées de modération, les habilitations et durées des journaux, et la purge quotidienne des fichiers sont désormais fixées par ADR-033. Aucun système de sauvegarde/restauration n’est prévu dans le MVP (ADR-034). Le périmètre de l’ADR-028 est validé et ne constitue plus une question ouverte.

## 8. Maintenance des cinq fichiers

- Mise à jour de la vision ou des règles métier : fichier 01.
- Modification technique : fichier 02.
- Commentaires sur les mises à jour : exigence FR-UPDATE-06 dans le fichier 03, modèle de données et routes dédiées dans le fichier 02, décision ADR-029 et roadmap dans le fichier 04.
- Suppression d’une idée et de ses contenus associés : règle métier dans les fichiers 01, 02 et 03 ; décisions ADR-030 et ADR-031, questions ouvertes et historique dans le fichier 04 ; état de reprise dans le fichier 05. Les fichiers associés à un contenu supprimé sont conservés 30 jours avant suppression définitive, avec purge quotidienne, sauf obligation de conservation applicable. Les photos de profil sont exclues de ce délai et supprimées immédiatement dans les cas prévus par ADR-032.
- Modification d'exigences ou de parcours : fichier 03.
- Avancement, décision, problème ou roadmap : fichier 04.
- Modification de méthode de travail ou de reprise : fichier 05.
- Si un changement affecte plusieurs domaines, mettre à jour tous les fichiers concernés.
- Toujours mettre à jour la date et la version documentaire.
- Ne jamais supprimer une décision historique sans conserver sa trace.