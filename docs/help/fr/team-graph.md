---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail lié aux clients avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui est partagé, ce qui ne l’est jamais et comment garder des éléments privés.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: e2d66f14a5d59c2c
---
Dans une Fleet Travail, votre Machine peut partager le travail lié aux clients avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et désactivée par défaut.

## L’activer

Un admin active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, après avoir confirmé que l’entreprise peut partager ces e-mails et en a informé ses employés. Tout le monde peut voir si le partage est activé.

Le fait d’exiger l’e-mail pro ou l’agenda de tout le monde active aussi le partage. Chaque personne choisit ensuite les autres éléments à partager dans **Vos connexions**. Le premier partage d’un nouveau collègue est différé d’une heure, pour lui laisser le temps de garder des éléments privés.

## Vos connexions

**Vos connexions**, dans **Ce qui est partagé**, répertorie chaque connexion avec un interrupteur. Les connexions professionnelles du domaine de votre Fleet sont activées par défaut. Celles qui utilisent le domaine d’une autre entreprise sont désactivées par défaut et indiquent « Autre entreprise, non partagé ». Les connexions personnelles ne sont jamais partagées. Désactiver une connexion annule le partage de son contenu.

L’agenda d’une autre personne, auquel vous accédez avec votre propre compte, apparaît sous son nom et comme agenda personnel.

Même si une connexion est activée, chaque fil est toujours classé. Le Slack de votre entreprise ne concerne que les collègues. Seuls les chats Slack Connect avec une autre entreprise peuvent être liés aux clients. Les fils personnels, réservés aux collègues, sensibles et automatisés ne sont pas partagés, sauf si vous en partagez un vous-même.

## Exigé par la Fleet

Dans **Exigé par la Fleet**, un admin peut exiger l’**E-mail pro** et l’**Agenda pro** de tout le monde sur le domaine de la Fleet, après avoir confirmé que l’entreprise en a informé ses employés. Comme dans tout CRM, les e-mails professionnels appartiennent à l’entreprise. Les connexions requises indiquent « Exigé par » votre Fleet et ne peuvent pas être désactivées. Les fils que vous gardez privés le restent.

## Ce qui est partagé avec l’équipe

- Les fils liés aux clients : les e-mails professionnels échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises.
- Les réunions avec des clients : une courte ligne dans la **Chronologie**, pas la réunion elle-même.
- Les personnes, organisations et projets professionnels, avec une courte chronologie. Dans la **Chronologie**, **Les miens** affiche vos copies. **Équipe** ajoute les éléments que vos collègues ont partagés avec vous. Les copies d’un même message ne comptent qu’une fois, et votre copie conserve ses actions. Survolez ou touchez **via … +3** pour voir tous les collègues qui ont partagé ce message.
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne, provenant d’une recherche, de Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais de photo issue des contacts Google, WhatsApp, Telegram ou Facebook, ni de photo que vous avez modifiée ou supprimée.
- Sur un tableau d’équipe, les réunions d’un projet, les notes Zoom, les conversations Intercom et les chats. Les éléments sensibles, comme les transactions, et les chats réservés aux collègues ne sont pas partagés.
- Le nombre et les dates des [briefs d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses aux questions d’un collègue sur les personnes que vous connaissez ou au sujet d’une réunion. Voir [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages de l’équipe](fleet.md#team-learnings) : la façon dont l’équipe travaille, sans noms ni détails sur les clients.

## Éléments exclus du partage automatique

- Les fils sensibles : achat ou vente d’une entreprise, investissements, négociations, RH et recrutement, questions juridiques, santé, argent et sécurité. Même leur existence n’est pas partagée.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les fils réservés aux collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous touchez **Équipe**.
- Tout élément que vous avez marqué **Garder privé**, ainsi que les tableaux et projets définis sur « Vous uniquement ».
- Les personnes que vous avez classées comme personnelles, par exemple dans Famille ou Amis, et leurs e-mails. Un projet auquel elles participent est quand même partagé avec son tableau, sans elles.

Chaque fil est évalué selon son contenu, et cette évaluation peut être erronée. Vérifiez les éléments qui seraient partagés et utilisez **Garder privé** pour corriger le classement. Si vous partagez vous-même un fil avec l’équipe ou des personnes nommées, cela remplace son étiquette « sensible ». Vérifiez donc qui y a accès.

## Partager un tableau avec certaines personnes

Dans le menu **⋯** d’un tableau, touchez **Partager le tableau…** et choisissez des collègues. Seules ces personnes reçoivent les projets associés, avec leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et déplacements. Les éléments sensibles, comme les transactions, sont aussi partagés.

Les fils personnels et réservés aux collègues restent exclus, tout comme les personnes de vos groupes Famille et Amis, les e-mails automatisés et les connexions que vous n’avez pas sélectionnées.

- Un projet ajouté au tableau par la suite est également partagé. Si un projet en est retiré, son partage est annulé.
- Retirez une personne ou ne sélectionnez personne pour que le projet soit retiré de sa Machine.
- Pour partager un seul fil avec certaines personnes, touchez son étiquette, puis **Partager avec…**. Vous pouvez partager des e-mails professionnels sensibles ou automatisés, mais jamais des fils personnels ou réservés aux collègues.

## En cas de doute, le partage attend

Quand votre Machine n’est pas sûre, elle ne partage rien. Les fils concernés attendent dans **Partager ceux-ci ?**, regroupés par type, par exemple « Échanges avec des partenaires et annonces », avec une suggestion pour chacun :

- **Partager avec l’équipe** : tout le monde dans la Fleet.
- **Partager avec…** : uniquement les collègues que vous choisissez, par exemple un membre du tableau pour les discussions avec des investisseurs.
- **Garder privé** : le fil reste accessible uniquement à vous.

Un seul toucher suffit pour décider du sort d’un groupe entier. Ouvrez un groupe pour décocher les fils que vous voulez traiter individuellement.

Les discussions sur l’achat, la vente ou l’investissement dans une entreprise, ainsi que les sujets de conseil d’administration, sont sensibles et n’attendent donc pas ici. Les échanges courants avec une entreprise partenaire sont liés aux clients.

## Avant le premier partage

Votre premier partage est envoyé automatiquement une heure après que votre Machine vous en a informé. Pendant cette heure, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir les fils liés aux clients qui seraient partagés, classés par organisation. Touchez **Garder privé** pour en exclure un, ou **Partager maintenant** pour l’envoyer sans attendre. Les admins peuvent voir qui n’a pas encore partagé.

## Ce qui est partagé

**Fleet** › **Ce qui est partagé** affiche tous les éléments : le nombre d’éléments par type, chaque fil partagé et la raison du partage, ceux qui se trouvent dans **Partager ceux-ci ?**, et les éléments que vous gardez privés. Touchez un objet pour le lire. **Paramètres** et l’étiquette de chaque fil renvoient aussi à cette page.

Le partage d’un nouveau fil lié à un client attend une heure, pour vous laisser le temps de changer d’avis. Il est envoyé dans la demi-heure qui suit. L’annulation du partage et l’action **Garder privé** sont transmises à votre équipe sous 5 minutes.

## Annuler le partage

Touchez l’étiquette **Équipe** d’un fil, puis **Ne plus partager**. La Machine de chaque collègue supprime le fil, ses pièces jointes et les lignes correspondantes dans la chronologie. Si elle est hors ligne, elle le fera dès qu’elle sera de nouveau connectée. Quelqu’un a peut-être déjà lu le fil.

L’action **Garder privé** sur une personne, une organisation ou un projet annule le partage de tout son contenu.

Si vous gardez privés deux fils concernant la même entreprise, votre Machine vous demande une fois si vous voulez toujours garder cette entreprise privée.

## Qui peut voir ces éléments

Uniquement les Machines de vos collègues. Les données sont chiffrées de bout en bout. The Machine Network les transmet, mais ne peut pas les lire.

## Nouveaux membres et nouveaux appareils

Un admin autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour chaque admin, et la première réponse est prise en compte. Ensuite, aucun autre accord n’est nécessaire pour partager.

En attendant, le Graph et la Fleet du nouveau membre indiquent quels admins doivent encore donner leur accord. **Les miens** et **Équipe** s’affichent quelques secondes après l’accord, sans avoir à recharger la page.

La Machine d’une personne déjà membre reçoit le Graph de l’équipe après 24 heures. En attendant, les admins peuvent toucher **Pas à eux** pour l’exclure.

## Départ d’un membre

À partir de ce moment, cette personne ne reçoit plus rien de nouveau. Les éléments qu’elle a partagés restent accessibles à l’équipe. Un admin peut aussi **Retirer** cette personne, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un admin désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Plus aucun nouvel élément n’est partagé.

**Désactiver** conserve les éléments déjà reçus par les collègues. **Désactiver et retirer les données partagées** demande à chaque Machine de les supprimer. Quand le partage est réactivé, chaque personne vérifie à nouveau les éléments avant leur partage.

## Arrêter de partager vos propres éléments

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Le contenu qu’elles ont partagé est retiré.

Voir aussi [Fleets](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
