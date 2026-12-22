---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail client avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui peut être partagé, ce qui ne le sera jamais et comment garder certains éléments privés.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 09ca7d67ba09ed54
---
Dans une Fleet Travail, votre Machine peut partager le travail client avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et est désactivée par défaut.

## L’activer

Un administrateur active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, puis confirme que l’entreprise peut partager ces e-mails et en a informé ses employés. Tout le monde voit si le partage est activé.

Le fait d’exiger l’e-mail pro ou l’agenda de tout le monde active aussi le partage. Chaque personne choisit ensuite les autres éléments à inclure dans **Vos connexions**. Le premier partage d’un nouveau collègue attend une heure, pour lui laisser le temps de garder certains éléments privés.

## Vos connexions

Dans **Ce qui est partagé**, **Vos connexions** affiche chaque connexion avec un interrupteur. Les connexions professionnelles du domaine de votre Fleet sont activées par défaut. Celles du domaine d’une autre entreprise sont désactivées par défaut et portent la mention « Autre entreprise, non partagé ». C’est aussi le cas des connexions de votre entreprise si la Fleet appartient à un client. Les connexions personnelles ne sont jamais partagées. Désactiver une connexion annule le partage de ce qu’elle a transmis.

Un agenda partagé par quelqu’un d’autre, auquel vous accédez avec votre propre compte, apparaît sous son nom et comme personnel.

Même quand une connexion est activée, chaque fil est trié séparément. Le Slack de votre entreprise ne contient que des échanges avec des collègues. Seuls les chats Slack Connect avec une autre entreprise peuvent concerner des clients. Les fils personnels, réservés aux collègues, sensibles ou automatisés ne sont pas partagés, sauf si vous en partagez un vous-même.

## Exigé par la Fleet

Dans **Exigé par la Fleet**, un administrateur peut exiger l’**E-mail pro** et l’**Agenda pro** de tout le monde, sur le domaine de la Fleet, après avoir confirmé que l’entreprise en a informé ses employés. Comme dans tout CRM, les e-mails professionnels appartiennent à l’entreprise. Les connexions obligatoires portent la mention « Exigé par » suivie du nom de votre Fleet et ne peuvent pas être désactivées. Les fils que vous gardez privés le restent.

## Ce qui est partagé avec l’équipe

- Les fils avec des clients : les e-mails professionnels échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises. Si votre boîte mail ne peut pas fournir une pièce jointe, le fil est partagé sans elle et affiche « indisponible ».
- Les réunions avec des clients : une courte ligne dans la Chronologie, pas le contenu de la réunion.
- Les personnes, organisations et projets professionnels, avec une courte chronologie. Dans **Chronologie**, **Les miens** affiche vos copies. **Équipe** ajoute celles que vos collègues ont partagées avec vous. Les copies d’un même message ne comptent qu’une fois, et votre copie conserve ses actions. Passez le curseur ou touchez **via … +3** pour voir tous les collègues qui ont partagé le message.
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne, provenant d’une recherche, de Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais de photo issue des contacts Google, de WhatsApp, Telegram ou Facebook, ni de photo que vous avez modifiée ou supprimée.
- Sur un tableau d’équipe, les réunions d’un projet, les notes Zoom, les conversations Intercom et les chats. Les éléments sensibles, comme les transactions, et les chats réservés aux collègues ne sont pas partagés.
- Le nombre et les dates des demandes de [brief d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses lorsqu’un collègue demande qui connaît quelqu’un ou souhaite obtenir le contexte d’une réunion. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages de l’équipe](fleet.md#team-learnings) : la façon dont l’équipe travaille, sans noms ni détails sur les clients.

## Ce qui n’est pas partagé automatiquement

- Les fils sensibles : achat ou vente d’une entreprise, investissements, discussions sur des transactions, RH et recrutement, questions juridiques, santé, argent, sécurité. Même leur existence n’est pas révélée.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les fils réservés aux collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous touchez Équipe.
- Tout élément marqué **Garder privé**, ainsi que les tableaux et projets réservés à vous.
- Les personnes que vous considérez comme personnelles, comme votre famille ou vos amis, et leurs e-mails. Un projet auquel elles participent est quand même partagé avec son tableau, mais sans elles.

Chaque fil est évalué selon son contenu, et l’évaluation peut être erronée. Vérifiez ce qui serait partagé et utilisez Garder privé pour corriger le tri. Si vous partagez vous-même un fil avec l’équipe ou des personnes précises, cela remplace son étiquette « sensible ». Vérifiez donc qui pourra le voir.

## Partager un tableau avec des personnes choisies

Dans le menu **⋯** d’un tableau, touchez **Partager le tableau…**, puis sélectionnez des collègues. Eux seuls reçoivent les projets associés, avec leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et déplacements. Les éléments sensibles, comme les transactions, sont également partagés.

Les fils personnels ou réservés aux collègues ne sont pas partagés, pas plus que ceux de votre famille et de vos amis, les e-mails automatisés ou les connexions que vous n’avez pas sélectionnées.

- Les projets ajoutés au tableau par la suite seront également partagés. Ceux qui en sont retirés ne le seront plus.
- Si vous retirez une personne ou si vous n’en sélectionnez aucune, le partage est annulé sur sa Machine.
- Pour partager un seul fil avec des personnes choisies, touchez son étiquette, puis **Partager avec…**. Vous pouvez inclure des e-mails professionnels sensibles ou automatisés, mais jamais des fils personnels ou réservés aux collègues.

## En cas de doute, le partage attend

Quand votre Machine n’est pas sûre, elle ne partage pas le contenu. Les fils concernés attendent dans **Partager ceux-ci ?**, regroupés par catégorie, par exemple « Échanges avec des partenaires et annonces », et accompagnés d’une suggestion :

- **Partager avec l’équipe** : toutes les personnes de la Fleet.
- **Partager avec…** : uniquement les collègues que vous choisissez, par exemple un membre du tableau pour des discussions avec des investisseurs.
- **Garder privé** : le contenu reste accessible à vous seul.

Un seul toucher permet de trancher pour tout un groupe. Ouvrez un groupe pour décocher les fils que vous voulez traiter un par un.

Les discussions sur l’achat, la vente ou l’investissement dans une entreprise, ainsi que les questions liées au conseil d’administration, sont sensibles et n’attendent donc pas ici. Les échanges professionnels courants avec une entreprise partenaire concernent des clients.

## Avant le premier partage

Votre premier partage est envoyé automatiquement une heure après que votre Machine vous en a informé. Pendant ce délai, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir les fils avec des clients qui seraient partagés, classés par organisation. Touchez **Garder privé** pour l’un d’eux, ou **Partager maintenant** pour l’envoyer sans attendre. Les administrateurs voient qui n’a pas encore partagé.

## Ce qui est partagé

Tant que le partage est activé, **Fleet** › **Ce qui est partagé** récapitule tout : le nombre d’éléments par catégorie, chaque fil partagé et la raison de son partage, les éléments dans **Partager ceux-ci ?** et ce que vous gardez privé. Touchez un sujet pour le lire. **Paramètres** et l’étiquette de chaque fil renvoient aussi à cette page.

Un nouveau fil avec un client attend une heure avant d’être partagé, pour vous laisser le temps de changer d’avis. Il est partagé dans la demi-heure qui suit. L’annulation du partage et l’option **Garder privé** sont transmises à votre équipe dans les 5 minutes.

## Annuler le partage

Touchez l’étiquette **Équipe** d’un fil, puis **Ne plus partager**. La Machine de chaque collègue supprime le fil, ses pièces jointes et les lignes de sa chronologie, ou le fait dès qu’elle se reconnecte. Quelqu’un a peut-être déjà lu le contenu.

L’option **Garder privé** sur une personne, une organisation ou un projet annule le partage de tous les éléments associés.

Si vous gardez privés deux fils concernant la même entreprise, votre Machine vous demande une fois si vous souhaitez toujours garder cette entreprise privée.

## Qui peut voir le contenu

Uniquement les Machines de vos collègues. Le contenu est chiffré de bout en bout. The Machine Network le transmet, mais ne peut pas le lire.

## Rejoindre la Fleet et ajouter des appareils

Un administrateur autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour tous les administrateurs, et la première réponse l’emporte. Ensuite, aucun autre accord n’est nécessaire pour partager.

En attendant, le Graph et la Fleet de la nouvelle personne indiquent les administrateurs dont la réponse est attendue. **Les miens** et **Équipe** s’affichent quelques secondes après l’autorisation, sans actualiser la page.

La nouvelle Machine d’une personne déjà membre reçoit le Graph de l’équipe au bout de 24 heures. D’ici là, les administrateurs peuvent toucher **Pas à eux** pour empêcher le partage.

## Quand une personne quitte l’équipe

Elle ne reçoit plus rien à partir de ce moment-là. Les éléments qu’elle a partagés restent accessibles à l’équipe. Un administrateur peut aussi **Retirer** une personne, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un administrateur désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Plus rien n’est partagé et la page l’indique.

**Désactiver** conserve les éléments que les collègues ont déjà reçus. **Désactiver et retirer les données partagées** les supprime de chaque Machine. Quand le partage est réactivé, chaque personne doit d’abord vérifier à nouveau les éléments.

## Arrêter de partager vos propres éléments

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Les éléments qu’elles ont partagés sont retirés.

Consultez aussi [Fleets](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
