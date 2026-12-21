---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail client avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui est partagé, ce qui ne l’est jamais et comment garder des éléments privés.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 3820d1429a4f9fa0
---
Dans une Fleet Travail, votre Machine peut partager le travail client avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et désactivée par défaut.

## Activer le partage

Un administrateur active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, puis confirme que l’entreprise peut partager ces e-mails et en a informé son personnel. Tout le monde voit si le partage est activé.

Le fait d’exiger l’adresse e-mail ou l’agenda pro de tout le monde active aussi le partage. Chaque personne choisit ensuite les autres éléments à partager dans **Vos connexions**. Le premier partage d’un nouveau collègue attend une heure, pour lui laisser le temps de garder des éléments privés.

## Vos connexions

Dans **Ce qui est partagé**, **Vos connexions** répertorie chaque connexion avec un interrupteur. Les connexions pro dont le domaine correspond à celui de votre Fleet sont activées par défaut. Celles dont le domaine appartient à une autre entreprise sont désactivées par défaut et portent la mention « Autre entreprise, non partagé ». Les connexions personnelles ne sont jamais partagées. Désactiver une connexion annule le partage de son contenu.

L’agenda d’une autre personne que vous consultez avec votre propre compte apparaît sous son propre nom, comme agenda personnel.

Dans une connexion activée, chaque fil est tout de même trié. Le Slack de votre entreprise ne concerne que les collègues. Seul un chat Slack Connect avec une autre entreprise peut être du travail client. Les fils personnels, réservés aux collègues, sensibles et automatisés restent exclus, sauf si vous en partagez un vous-même.

## Exigé par la Fleet

Dans **Exigé par la Fleet**, un administrateur peut exiger l’adresse **E-mail pro** et l’**Agenda pro** de tout le monde sur le domaine de la Fleet, après avoir confirmé que l’entreprise en a informé son personnel. Comme dans tout CRM, les e-mails pro appartiennent à l’entreprise. Les connexions exigées portent la mention « Exigé par » suivie du nom de votre Fleet et ne peuvent pas être désactivées. Les fils que vous gardez privés le restent.

## Ce qui est partagé avec l’équipe

- Les fils de discussion avec des clients : les e-mails pro échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises.
- Les réunions avec des clients : une courte ligne dans la Chronologie, pas la réunion elle-même.
- Les personnes, organisations et projets professionnels, avec une courte chronologie. Dans **Chronologie**, **Les miens** affiche vos copies. **Équipe** ajoute ce que vos collègues ont partagé avec vous. Les copies d’un même message ne comptent qu’une fois, et votre copie conserve ses actions. Survolez ou touchez **via … +3** pour voir tous les collègues qui ont partagé ce message.
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne : provenant d’une recherche, de Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais une photo de Google Contacts, WhatsApp, Telegram ou Facebook, ni une photo que vous avez modifiée ou supprimée.
- Sur un tableau d’équipe, les réunions d’un projet, les notes Zoom, les conversations Intercom et les chats. Les éléments sensibles, comme les transactions, et les chats réservés aux collègues restent exclus.
- Le nombre et les dates des [briefs d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses lorsqu’un collègue demande qui connaît quelqu’un ou souhaite obtenir le contexte d’une réunion. Voir [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages de l’équipe](fleet.md#team-learnings) : la façon dont l’équipe travaille, sans noms ni détails sur les clients.

## Exclusions du partage automatique

- Les fils sensibles : achat ou vente d’une entreprise, investissements, négociations, RH et recrutement, questions juridiques, santé, argent et sécurité. Même leur existence n’est pas partagée.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les fils réservés aux collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous touchez **Équipe**.
- Tout ce que vous avez marqué **Garder privé**, ainsi que les tableaux et projets définis sur « Vous uniquement ».
- Une personne dont la catégorie est « Personnel », comme un membre de votre famille ou un ami, et ses e-mails. Un projet auquel cette personne participe est tout de même partagé avec son tableau, mais sans elle.

Chaque fil est évalué selon son sujet, et cette évaluation peut être erronée. Vérifiez ce qui serait partagé et utilisez **Garder privé** pour corriger la sélection. Partager vous-même un fil avec l’équipe ou des personnes nommées annule son étiquette « sensible ». Vérifiez donc qui y aura accès.

## Partager un tableau avec certaines personnes

Dans le menu **⋯** d’un tableau, touchez **Partager le tableau…**, puis choisissez des collègues. Seules ces personnes reçoivent les projets du tableau avec leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et déplacements. Les éléments sensibles, comme les transactions, sont également partagés.

Les fils personnels et ceux réservés aux collègues restent exclus, tout comme les échanges avec votre famille et vos amis, les e-mails automatisés et les connexions que vous n’avez pas sélectionnées.

- Un projet ajouté au tableau par la suite est également partagé. Si un projet est retiré du tableau, le partage est annulé.
- Retirez une personne ou ne sélectionnez personne, et le contenu partagé est retiré de sa Machine.
- Pour partager un seul fil avec certaines personnes, touchez son étiquette, puis **Partager avec…**. Cela peut inclure des e-mails pro sensibles ou automatisés, mais jamais des fils personnels ou réservés aux collègues.

## En cas de doute, le partage attend

Quand votre Machine n’est pas sûre, elle ne partage rien. Les fils concernés apparaissent dans **Partager ceux-ci ?**, regroupés par type, par exemple « Échanges avec des partenaires et des sites d’annonces », avec une suggestion pour chaque groupe :

- **Partager avec l’équipe** : tout le monde dans la Fleet.
- **Partager avec…** : uniquement les collègues que vous choisissez, par exemple un membre du tableau pour des discussions avec des investisseurs.
- **Garder privé** : le contenu reste accessible uniquement à vous.

Une seule action suffit pour décider du sort d’un groupe entier. Ouvrez un groupe pour décocher les fils que vous voulez examiner un par un.

Les discussions sur l’achat, la vente ou l’investissement dans une entreprise, ainsi que les sujets de conseil d’administration, sont sensibles et n’apparaissent donc pas ici. Les échanges courants avec une entreprise partenaire relèvent du travail client.

## Avant le premier partage

Votre premier partage est envoyé automatiquement une heure après que votre Machine vous en a informé. Pendant ce délai, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir, par organisation, les fils clients qui seraient partagés. Touchez **Garder privé** pour exclure certains fils, ou **Partager maintenant** pour les envoyer sans attendre. Les administrateurs peuvent voir qui n’a pas encore partagé de contenu.

## Ce qui est partagé

**Fleet** › **Ce qui est partagé** récapitule tout : le nombre d’éléments par type, chaque fil partagé et la raison du partage, les fils dans **Partager ceux-ci ?** et ceux que vous gardez privés. Touchez un sujet pour le lire. **Paramètres** et l’étiquette de chaque fil renvoient aussi à cette page.

Un nouveau fil client attend une heure avant d’être partagé, pour vous laisser le temps de changer d’avis. Il est ensuite partagé dans la demi-heure. L’annulation d’un partage et l’action **Garder privé** sont répercutées auprès de votre équipe dans les 5 minutes.

## Annuler un partage

Touchez l’étiquette **Équipe** d’un fil, puis **Ne plus partager**. La Machine de chaque collègue supprime le fil, ses pièces jointes et les lignes correspondantes dans la chronologie, immédiatement ou dès qu’elle est de nouveau en ligne. Quelqu’un a peut-être déjà lu le contenu.

L’action **Garder privé** sur une personne, une organisation ou un projet annule le partage de tout son contenu.

Si vous gardez privés deux fils concernant la même entreprise, votre Machine vous demande une fois si vous souhaitez toujours garder cette entreprise privée.

## Qui peut voir le contenu

Seules les Machines de vos collègues. Le contenu est chiffré de bout en bout. The Machine Network le transmet, mais ne peut pas le lire.

## Rejoindre la Fleet et ajouter des appareils

Un administrateur autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour tous les administrateurs, et la première réponse est prise en compte. Ensuite, le partage ne demande plus d’autorisation.

En attendant, le Graph et la Fleet de la nouvelle personne indiquent quels administrateurs doivent encore répondre. **Les miens** et **Équipe** apparaissent quelques secondes après l’autorisation, sans actualiser la page.

La nouvelle Machine d’une personne déjà membre reçoit le Graph de l’équipe après 24 heures. D’ici là, les administrateurs peuvent toucher **Pas à eux** pour empêcher son partage.

## Quand une personne quitte l’équipe

Elle ne reçoit plus rien à partir de ce moment. Le contenu qu’elle a partagé reste accessible à l’équipe. Un administrateur peut aussi la **Retirer**, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un administrateur désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Aucun nouveau contenu n’est partagé.

**Désactiver** conserve le contenu déjà reçu par les collègues. **Désactiver et retirer les données partagées** le supprime de toutes les Machines. Si le partage est réactivé, chacun doit d’abord réexaminer ce qui sera partagé.

## Arrêter de partager votre travail

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Le contenu qu’elles ont partagé est retiré.

Voir aussi [Fleet](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
