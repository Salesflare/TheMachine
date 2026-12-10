---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail client avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui est partagé, ce qui ne l’est jamais et comment garder certains éléments privés.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: d47f3e35290a3617
---
Dans une Fleet Travail, votre Machine peut partager le travail client avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et désactivée par défaut.

## L’activer

Un admin active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, puis confirme que l’entreprise peut partager ces e-mails et en a informé ses équipes. Tout le monde voit si le partage est activé.

Le fait d’exiger l’e-mail ou l’agenda pro de tout le monde active aussi le partage. Chaque personne choisit ensuite les autres éléments à partager dans **Vos connexions**. Le premier partage d’un nouveau collègue attend une heure, pour lui laisser le temps de garder certains éléments privés.

## Vos connexions

**Vos connexions** dans **Ce qui est partagé** répertorie chaque connexion avec un interrupteur. Les connexions pro du domaine de votre Fleet sont activées par défaut. Celles d’un autre domaine d’entreprise sont désactivées par défaut et indiquent « Autre entreprise, non partagé ». Les connexions personnelles ne sont jamais partagées. Désactiver une connexion annule le partage de son contenu.

L’agenda d’une autre personne, auquel vous accédez avec votre propre compte, apparaît sous son nom et comme connexion personnelle.

Même dans une connexion activée, chaque conversation est classée séparément. Le Slack de votre entreprise ne concerne que les collègues. Seules les conversations Slack Connect avec une autre entreprise peuvent relever du travail client. Les conversations personnelles, réservées aux collègues, sensibles ou automatisées ne sont pas partagées, sauf si vous en partagez une vous-même.

## Exigé par la Fleet

Un admin peut exiger que tout le monde utilise son **E-mail pro** et son **Agenda pro** du domaine de la Fleet, dans **Exigé par la Fleet**, après avoir confirmé que l’entreprise en a informé ses équipes. Les e-mails professionnels appartiennent à l’entreprise, comme dans n’importe quel CRM. Les connexions obligatoires indiquent « Exigé par » votre Fleet et ne peuvent pas être désactivées. Les conversations que vous gardez privées restent privées.

## Ce qui est partagé avec l’équipe

- Les conversations client : les e-mails professionnels échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises.
- Les réunions avec des clients : une courte mention dans la Chronologie, pas la réunion elle-même.
- Les contacts, organisations et projets professionnels, avec une courte chronologie. Dans la **Chronologie** d’une page, **Équipe** affiche chaque événement une seule fois, dans votre langue si la Machine d’un collègue l’a traduit, avec les noms des personnes à l’origine de l’événement : « via Sam, Kim et Lee ».
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne, provenant d’une recherche, de Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais une photo de Google Contacts, WhatsApp, Telegram ou Facebook, ni une photo que vous avez modifiée ou supprimée.
- Sur un tableau d’équipe, les réunions, notes Zoom, conversations Intercom et chats d’un projet. Les éléments sensibles, comme les transactions, et les chats réservés aux collègues ne sont pas partagés.
- Le nombre et les dates des demandes de [récap d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses aux questions d’un collègue sur les personnes qui connaissent quelqu’un ou sur le contexte d’une réunion. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages d’équipe](fleet.md#team-learnings) : le fonctionnement de l’équipe, sans noms ni détails sur les clients.

## Ce qui n’est pas partagé automatiquement

- Les conversations sensibles : achat ou vente d’une entreprise, investissements, négociations, RH et recrutement, questions juridiques, santé, finances et sécurité. Même leur existence n’est pas partagée.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les conversations entre collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous appuyez sur Équipe.
- Tout ce que vous avez marqué **Garder privé**, ainsi que les tableaux et projets réglés sur « Vous uniquement ».
- Les personnes que vous considérez comme personnelles, comme votre famille ou vos amis, et leurs e-mails. Un projet auquel elles participent est tout de même partagé avec son tableau, mais sans elles.

Chaque conversation est évaluée en fonction de son sujet, et l’évaluation peut être erronée. Vérifiez ce qui serait partagé et utilisez Garder privé pour corriger le classement. Si vous partagez vous-même une conversation avec l’équipe ou avec des personnes précises, cela remplace son classement comme élément sensible. Vérifiez donc qui y aura accès.

## Partager un tableau avec certaines personnes

Dans le menu **⋯** d’un tableau, appuyez sur **Partager le tableau…**, puis choisissez des collègues. Seules ces personnes reçoivent les projets du tableau avec leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et mises à jour. Les éléments sensibles, comme les transactions, sont aussi partagés.

Les conversations personnelles ou réservées aux collègues ne sont pas partagées. Votre famille et vos amis, les e-mails automatisés et les connexions que vous n’avez pas sélectionnées non plus.

- Les projets ajoutés au tableau par la suite sont également partagés. Ceux qui en sont retirés ne le sont plus.
- Si vous retirez une personne ou ne sélectionnez personne, le contenu est retiré de sa Machine.
- Pour partager une conversation avec certaines personnes, appuyez sur son libellé, puis sur **Partager avec…**. Cela peut inclure des e-mails professionnels sensibles ou automatisés, mais jamais des conversations personnelles ou réservées aux collègues.

## En cas de doute, le partage attend

Quand votre Machine hésite, elle ne partage pas le contenu. Les conversations concernées sont regroupées par type dans **Partager ceux-ci ?** (par exemple, « Échanges avec des partenaires et des annonceurs »), avec une suggestion pour chacune :

- **Partager avec l’équipe** : toute l’équipe de la Fleet.
- **Partager avec…** : uniquement les collègues de votre choix, par exemple un membre du tableau pour les discussions avec des investisseurs.
- **Garder privé** : le contenu reste accessible uniquement par vous.

Une seule pression suffit pour décider du sort de tout un groupe. Ouvrez un groupe pour décocher les conversations que vous préférez traiter une par une.

Les discussions sur l’achat, la vente ou l’investissement dans une entreprise, ainsi que les questions liées au conseil d’administration, sont sensibles et ne sont donc pas mises en attente ici. Les échanges courants avec une entreprise partenaire relèvent du travail client.

## Avant le premier partage

Votre premier partage est effectué automatiquement une heure après que votre Machine vous en a informé. Pendant ce délai, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir les conversations client qui seraient partagées, classées par organisation. Appuyez sur **Garder privé** pour en exclure une, ou sur **Partager maintenant** pour la partager immédiatement. Les admins voient qui n’a pas encore partagé de contenu.

## Ce qui est partagé

**Fleet** › **Ce qui est partagé** affiche tout : le nombre d’éléments par type, chaque conversation partagée et la raison du partage, les éléments en attente dans **Partager ceux-ci ?**, et ce que vous gardez privé. Appuyez sur un sujet pour lire la conversation. **Paramètres** et le libellé de chaque conversation renvoient aussi à cette page.

Une nouvelle conversation client attend une heure avant d’être partagée, pour vous laisser le temps de changer d’avis. Elle est ensuite partagée dans la demi-heure. L’annulation du partage et l’option **Garder privé** sont prises en compte par votre équipe dans les 5 minutes.

## Annuler le partage

Appuyez sur le libellé **Équipe** d’une conversation, puis sur **Ne plus partager**. La Machine de chaque collègue supprime la conversation, ses pièces jointes et les entrées correspondantes dans la chronologie, ou le fait dès qu’elle est de nouveau en ligne. Il se peut que quelqu’un l’ait déjà lue.

L’option **Garder privé** appliquée à une personne, une organisation ou un projet annule le partage de tout son contenu.

Si vous gardez privées deux conversations avec la même entreprise, votre Machine vous demande une seule fois si vous souhaitez toujours garder cette entreprise privée.

## Qui peut voir ces éléments ?

Uniquement les Machines de vos collègues. Le chiffrement est de bout en bout. The Machine Network transmet les données, mais ne peut pas les lire.

## Ajout de personnes et nouveaux appareils

Un admin autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour tous les admins. La première réponse fait foi. Ensuite, le partage ne nécessite plus d’autorisation.

En attendant, le Graph et la Fleet de la nouvelle personne indiquent quels admins doivent encore donner leur accord. **Les miens** et **Équipe** s’affichent quelques secondes après l’autorisation, sans actualiser la page.

La nouvelle Machine d’une personne déjà membre reçoit le Graph de l’équipe après 24 heures. D’ici là, les admins peuvent appuyer sur **Pas à eux** pour l’en exclure.

## Quand une personne quitte l’équipe

Elle ne reçoit plus rien à partir de ce moment. Les éléments qu’elle a partagés restent accessibles à l’équipe. Un admin peut aussi **Retirer** une personne, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un admin désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Plus aucun nouvel élément n’est partagé.

**Désactiver** conserve les éléments déjà reçus par les collègues. **Désactiver et retirer les données partagées** les supprime de toutes les Machines. Lorsque le partage est réactivé, chaque personne doit d’abord vérifier les éléments à partager.

## Arrêter de partager votre travail

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Le contenu qu’elles ont partagé est retiré.

Consultez également [Fleets](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
