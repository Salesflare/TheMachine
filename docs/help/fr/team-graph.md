---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail client avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui est partagé, ce qui ne l’est jamais et comment garder des éléments privés.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: ace098b382312a56
---
Dans une Fleet Travail, votre Machine peut partager le travail client avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et désactivée par défaut.

## L’activer

Un admin active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, puis confirme que l’entreprise peut partager ces e-mails et en a informé ses employés. Tout le monde voit si le partage est activé.

Le fait d’exiger l’**E-mail pro** ou l’**Agenda pro** de tout le monde l’active aussi. Chaque personne choisit ensuite les autres éléments à partager dans **Vos connexions**. Le premier partage d’un nouveau collègue attend une heure, pour qu’il puisse d’abord garder des éléments privés.

## Vos connexions

Dans **Ce qui est partagé**, **Vos connexions** répertorie chaque connexion avec un bouton d’activation. Les connexions professionnelles utilisant le domaine de votre Fleet sont activées par défaut. Celles qui utilisent le domaine d’une autre entreprise sont désactivées par défaut et indiquent « Autre entreprise, non partagé ». C’est aussi le cas de votre propre entreprise si la Fleet appartient à un client. Les connexions personnelles ne sont jamais partagées. Désactivez une connexion pour annuler le partage de ce qu’elle a transmis.

L’agenda d’une autre personne, que vous consultez avec vos propres identifiants, apparaît sous son propre nom et est considéré comme personnel.

Même pour une connexion activée, chaque conversation est classée séparément. Slack interne à votre entreprise ne compte que comme échanges entre collègues. Seul un chat Slack Connect avec une autre entreprise peut être considéré comme du travail client. Les conversations personnelles, réservées aux collègues, sensibles ou automatisées ne sont pas partagées, sauf si vous en partagez une vous-même.

## Exigé par la Fleet

Dans **Exigé par la Fleet**, un admin peut exiger l’**E-mail pro** et l’**Agenda pro** de tout le monde, sur le domaine de la Fleet, après avoir confirmé que l’entreprise en a informé ses employés. Comme dans tout CRM, les e-mails professionnels appartiennent à l’entreprise. Les connexions exigées indiquent « Exigé par » votre Fleet et ne peuvent pas être désactivées. Les conversations que vous gardez privées le restent.

## Ce qui est partagé avec l’équipe

- Les conversations client : les e-mails professionnels échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises. Si votre boîte mail ne peut pas fournir une pièce jointe, la conversation est partagée sans celle-ci et indique « indisponible ».
- Les réunions avec des clients : une courte entrée dans la Chronologie, pas la réunion elle-même.
- Les personnes, organisations et projets professionnels, avec une courte chronologie. Dans **Chronologie**, **Les miens** affiche vos copies. **Équipe** ajoute les éléments que vos collègues ont partagés avec vous. Les copies d’un même message ne comptent qu’une fois, et votre copie conserve ses actions. Survolez ou touchez **via … +3** pour voir tous les collègues qui ont partagé ce message.
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne, provenant d’une recherche, de Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais une photo de Google Contacts, WhatsApp, Telegram ou Facebook, ni une photo que vous avez modifiée ou supprimée.
- Sur un tableau d’équipe, les réunions d’un projet, les notes Zoom, les conversations Intercom et les chats. Les éléments sensibles, comme les transactions, et les chats réservés aux collègues ne sont pas partagés.
- Le nombre d’éléments et les dates du [brief d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses aux questions d’un collègue sur les personnes qui connaissent quelqu’un ou sur le contexte d’une réunion. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages d’équipe](fleet.md#team-learnings) : la façon dont l’équipe travaille, sans noms ni informations sur les clients.

## Avant d’écrire à quelqu’un

Quand vous écrivez à un client avec qui un collègue a été en contact récemment, une discrète mention apparaît au-dessus de la zone de message, par exemple « Ada leur a écrit hier ». Elle s’affiche lorsque vous répondez dans votre [Boîte de réception](inbox.md), dans le brouillon d’une tâche ou dans un [nouvel e-mail](email-composer.md). Touchez-la pour lire ce qui a été partagé. Elle ne vous empêche jamais d’envoyer votre message.

La mention apparaît si un collègue est la dernière personne de votre équipe à avoir écrit au client ou l’avoir rencontré, au cours des 7 derniers jours, dans une conversation à laquelle vous ne participez pas. Elle disparaît dès que vous lui avez écrit ou que vous l’avez rencontré depuis.

Une réunion n’est prise en compte que si toute l’équipe peut lire la réunion elle-même, par exemple parce qu’elle se trouve sur un tableau partagé, et si votre collègue y était invité.

Seules les informations déjà accessibles à toute l’équipe sont utilisées, depuis les comptes professionnels de l’entreprise associée à la Fleet. Une conversation que vous avez déplacée dans Personnel ne génère aucune mention. Si deux Fleets utilisent le même domaine d’e-mail, la mention ne s’affiche que pour les comptes que vous avez associés à l’entreprise de cette Fleet. Une conversation privée, personnelle, sensible ou partagée avec des personnes nommément désignées ne génère aucune mention. Il en va de même pour un collègue qui a quitté l’équipe ou cessé le partage, ou pour une Fleet dont le partage est désactivé.

## Éléments exclus du partage automatique

- Les conversations sensibles : achat ou vente d’une entreprise, investissements, négociations, RH et recrutement, questions juridiques, santé, argent et sécurité. Même leur existence n’est pas signalée.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les conversations réservées aux collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous touchez **Équipe**.
- Tout élément que vous avez marqué **Garder privé**, ainsi que les tableaux et projets réservés à vous seul.
- Les personnes considérées comme personnelles, comme votre famille ou vos amis, et leurs e-mails. Un projet auquel elles participent est tout de même partagé avec son tableau, mais sans elles.

Chaque conversation est évaluée selon son contenu, et cette évaluation peut être incorrecte. Vérifiez ce qui serait partagé et utilisez Garder privé pour corriger le résultat. Si vous partagez vous-même une conversation avec l’équipe ou des personnes nommément désignées, cela passe outre son étiquette de contenu sensible. Vérifiez donc avec qui elle sera partagée.

## Partager un tableau avec certaines personnes

Dans le menu **⋯** d’un tableau, touchez **Partager le tableau…**, puis choisissez des collègues. Seuls ces collègues voient les projets du tableau et leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et déplacements. Les éléments sensibles, comme les transactions, sont également partagés.

Les conversations personnelles et celles réservées aux collègues restent exclues, tout comme celles de votre famille et de vos amis, les e-mails automatisés et les connexions que vous n’avez pas sélectionnées.

- Les projets ajoutés au tableau par la suite sont également partagés. Les projets retirés du tableau ne le sont plus.
- Si vous retirez une personne ou si vous ne sélectionnez personne, les éléments partagés sont retirés de sa Machine.
- Pour partager une seule conversation avec certaines personnes, touchez son étiquette, puis **Partager avec…**. Cela peut inclure des e-mails professionnels sensibles ou automatisés, mais jamais des conversations personnelles ou réservées aux collègues.

## En cas de doute, le partage attend

Quand votre Machine hésite, elle ne partage pas la conversation. Celle-ci attend dans **Partager ceux-ci ?**, regroupée par type, par exemple « Échanges avec des partenaires et sur des annonces », avec une suggestion pour chaque groupe :

- **Partager avec l’équipe** : toute la Fleet.
- **Partager avec…** : uniquement les collègues que vous choisissez, par exemple un membre du tableau pour des discussions avec des investisseurs.
- **Garder privé** : la conversation reste accessible uniquement à vous.

Une seule action suffit pour décider du sort d’un groupe entier. Ouvrez un groupe pour décocher les conversations que vous voulez traiter une par une.

Les discussions sur l’achat, la vente ou le financement d’une entreprise, ainsi que les questions de conseil d’administration, sont sensibles. Elles n’attendent donc pas ici. Les échanges professionnels courants avec une entreprise partenaire relèvent du travail client.

## Avant le premier partage

Votre premier partage est effectué automatiquement une heure après que votre Machine vous en a informé. Pendant ce délai, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir les conversations client qui seraient partagées, classées par organisation. Touchez **Garder privé** pour exclure une conversation, ou **Partager maintenant** pour la partager tout de suite. Les admins voient qui n’a pas encore partagé.

## Ce qui est partagé

Tant que le partage est activé, **Fleet** › **Ce qui est partagé** affiche tous les éléments : le nombre d’éléments par type, chaque conversation partagée et la raison du partage, les conversations en attente dans **Partager ceux-ci ?**, ainsi que ce que vous gardez privé. Touchez un sujet pour le lire. **Paramètres** et l’étiquette de chaque conversation renvoient également à cette page.

Une nouvelle conversation client attend une heure avant d’être partagée, pour vous laisser le temps de changer d’avis. Elle est partagée dans la demi-heure qui suit. L’annulation du partage et l’option **Garder privé** sont prises en compte par votre équipe dans les 5 minutes.

## Annuler le partage

Touchez l’étiquette **Équipe** d’une conversation, puis **Ne plus partager**. La Machine de chaque collègue supprime la conversation, ses pièces jointes et les entrées correspondantes dans la chronologie, ou le fait dès qu’elle est de nouveau en ligne. Quelqu’un a peut-être déjà lu la conversation.

L’option **Garder privé** pour une personne, une organisation ou un projet annule le partage de tous ses éléments.

Si vous gardez privées deux conversations avec la même entreprise, votre Machine vous demande si vous voulez toujours garder cette entreprise privée.

## Qui peut voir ces éléments

Seules les Machines de vos collègues. Les données sont chiffrées de bout en bout. The Machine Network les transmet, mais ne peut pas les lire.

## Ajouter des personnes et de nouveaux appareils

Un admin autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour tous les admins, et la première réponse est prise en compte. Ensuite, aucun autre accord n’est nécessaire pour partager.

En attendant, le Graph et la Fleet de la nouvelle personne indiquent les admins dont l’autorisation est attendue. **Les miens** et **Équipe** s’affichent quelques secondes après l’autorisation, sans actualisation.

La nouvelle Machine d’une personne déjà membre reçoit le Graph de l’équipe après 24 heures. D’ici là, les admins peuvent toucher **Pas à eux** pour empêcher son ajout.

## Quand une personne quitte l’équipe

Elle ne reçoit plus rien à partir de ce moment. Les éléments qu’elle a partagés restent accessibles à l’équipe. Un admin peut aussi **Retirer** une personne, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un admin désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Plus rien n’est partagé et la page l’indique.

**Désactiver** conserve les éléments que les collègues ont déjà reçus. **Désactiver et retirer les données partagées** demande à chaque Machine de les supprimer. Lorsque le partage est réactivé, chaque personne vérifie à nouveau les éléments avant leur partage.

## Arrêter de partager votre travail

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Les éléments qu’elles ont partagés sont retirés.

Consultez aussi [Fleets](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
