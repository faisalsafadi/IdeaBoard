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
- Le destinataire reçoit une notification.
- Seuls le créateur et les comptes invités actifs peuvent accéder au contenu.
- Je peux révoquer l'accès.

## Parcours 3 — Proposer une amélioration
En tant que membre autorisé, je veux proposer une amélioration.
- Je décris la suggestion.
- Le créateur est notifié.
- Le créateur peut l'étudier, l'accepter ou la refuser.
- L'auteur de la suggestion reste identifiable.

## Parcours 4 — Proposer mon aide
En tant que membre, je veux offrir une compétence ou une ressource.
- Je sélectionne un type d'aide.
- Je précise si elle est bénévole ou rémunérée.
- Je décris les conditions éventuelles.
- Le créateur accepte, refuse ou demande des précisions.
- Le statut de la proposition est visible par les parties autorisées.

## Parcours 5 — Signaler un abus
En tant qu'utilisateur, je veux signaler un contenu inapproprié.
- Je choisis un motif.
- Le signalement est transmis aux modérateurs.
- Le contenu n'est pas automatiquement supprimé par le seul signalement.
- Une décision de modération est journalisée.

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
