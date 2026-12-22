---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail client avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui est partagé, ce qui ne l’est jamais et comment garder des éléments privés.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: c7a14ee99dea7de4
---
Dans une Fleet Travail, votre Machine peut partager le travail client avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et désactivée par défaut.

## L’activer

Un admin active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, puis confirme que l’entreprise peut partager ces e-mails et en a informé ses employés. Tout le monde voit si le partage est activé.

Le fait d’exiger les e-mails pro ou l’agenda pro de tout le monde active aussi le partage. Chaque personne choisit ensuite les autres éléments à partager dans **Vos connexions**. Le premier partage d’un nouveau collègue attend une heure, pour lui laisser le temps de garder certains éléments privés.

## Vos connexions

Dans **Ce qui est partagé**, **Vos connexions** répertorie chaque connexion avec un bouton d’activation. Les connexions professionnelles du domaine de votre Fleet sont activées par défaut. Celles du domaine d’une autre entreprise sont désactivées par défaut et portent la mention « Autre entreprise, non partagé ». C’est aussi le cas des connexions de votre entreprise si la Fleet appartient à un client. Si vous désactivez une connexion, les éléments qu’elle a partagés sont retirés.

L’agenda d’une autre personne, auquel vous accédez avec votre propre compte, apparaît sous son propre nom, comme un agenda personnel.

Même pour une connexion activée, chaque fil est trié séparément. Le Slack de votre entreprise ne compte que comme un outil entre collègues. Seuls les chats Slack Connect avec une autre entreprise peuvent correspondre à du travail client. Les fils personnels, réservés aux collègues, sensibles ou automatisés ne sont pas partagés, sauf si vous en partagez un vous-même.

## Exigé par la Fleet

Dans **Exigé par la Fleet**, un admin peut exiger les **E-mail pro** et **Agenda pro** de tout le monde pour le domaine de la Fleet, après avoir confirmé que l’entreprise en a informé ses employés. Les e-mails pro appartiennent à l’entreprise, comme dans tout CRM. Les connexions exigées portent la mention « Exigé par » votre Fleet et ne peuvent pas être désactivées. Les fils que vous gardez privés le restent.

## Ce qui est partagé avec l’équipe

- Les fils avec des clients : les e-mails pro échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises.
- Les réunions avec des clients : une courte entrée dans la Chronologie, pas la réunion elle-même.
- Les personnes, organisations et projets professionnels, avec une courte chronologie. Dans **Chronologie**, **Les miens** affiche vos copies. **Équipe** ajoute les éléments que vos collègues ont partagés avec vous. Les copies d’un même message ne comptent qu’une fois, et votre copie conserve ses actions. Survolez ou touchez **via … +3** pour voir tous les collègues qui ont partagé ce message.
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne, provenant d’une recherche, de Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais une photo de contacts Google, WhatsApp, Telegram ou Facebook, ni une photo que vous avez modifiée ou supprimée.
- Sur un tableau d’équipe, les réunions d’un projet, les notes Zoom, les conversations Intercom et les chats. Les éléments sensibles, comme les affaires, et les chats réservés aux collègues ne sont pas partagés.
- Le nombre d’éléments et les dates du [brief d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses aux questions d’un collègue sur qui connaît une personne ou sur le contexte d’une réunion. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages de l’équipe](fleet.md#team-learnings) : le fonctionnement de l’équipe, sans noms ni détails sur les clients.

## Ce qui n’est pas partagé automatiquement

- Les fils sensibles : achat ou vente d’une entreprise, investissements, négociations, RH et recrutement, questions juridiques, santé, argent, sécurité. Même pas le fait qu’ils existent.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les fils réservés aux collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous touchez **Équipe**.
- Tout ce que vous avez marqué **Garder privé**, ainsi que les tableaux et projets réglés sur « Vous uniquement ».
- Les personnes que vous considérez comme personnelles, comme votre famille ou vos amis, et leurs e-mails. Un projet auquel elles participent est quand même partagé avec son tableau, sans elles.

Chaque fil est évalué selon son contenu, et cette évaluation peut être erronée. Vérifiez ce qui serait partagé et utilisez **Garder privé** pour corriger le tri. Si vous partagez vous-même un fil avec l’équipe ou des personnes précises, cela passe outre son étiquette « sensible ». Vérifiez donc avec qui vous le partagez.

## Partager un tableau avec certaines personnes

Dans le menu **⋯** d’un tableau, touchez **Partager le tableau…**, puis choisissez des collègues. Seules ces personnes reçoivent les projets du tableau avec leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et déplacements. Les éléments sensibles, comme les affaires, sont aussi partagés.

Les fils personnels et ceux réservés aux collègues ne sont pas partagés. Il en va de même pour votre famille et vos amis, les e-mails automatisés et les connexions que vous n’avez pas sélectionnées.

- Les projets ajoutés au tableau par la suite sont aussi partagés. Ceux qui en sont retirés sont récupérés.
- Si vous retirez une personne ou ne choisissez personne, les éléments sont récupérés depuis sa Machine.
- Pour partager un seul fil avec certaines personnes, touchez son étiquette, puis **Partager avec…**. Vous pouvez inclure des e-mails pro sensibles ou automatisés, mais jamais des fils personnels ou réservés aux collègues.

## En cas de doute, le partage attend

Quand votre Machine a un doute, elle ne partage pas le fil. Il attend dans **Partager ceux-ci ?**, classé par catégorie (par exemple, « Échanges avec des partenaires et des sites d’annonces »), avec une suggestion :

- **Partager avec l’équipe** : tout le monde dans la Fleet.
- **Partager avec…** : uniquement les collègues que vous choisissez, comme un membre du tableau pour des discussions avec des investisseurs.
- **Garder privé** : le fil reste avec vous.

Une seule action suffit pour décider pour tout un groupe. Ouvrez un groupe pour décocher les fils que vous préférez décider individuellement.

Les discussions sur l’achat, la vente ou l’investissement dans une entreprise, ainsi que les sujets liés au conseil d’administration, sont sensibles. Elles n’attendent donc pas ici. Les échanges professionnels courants avec une entreprise partenaire relèvent du travail client.

## Avant le premier partage

Votre premier partage est envoyé automatiquement une heure après que votre Machine vous en a informé. Pendant cette heure, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir, par organisation, les fils avec des clients qui seraient partagés. Touchez **Garder privé** sur ceux que vous voulez exclure, ou **Partager maintenant** pour les envoyer tout de suite. Les admins voient qui n’a pas encore partagé.

## Ce qui est partagé

**Fleet** › **Ce qui est partagé** récapitule tout : le nombre d’éléments par catégorie, chaque fil partagé et la raison du partage, les fils dans **Partager ceux-ci ?**, ainsi que ceux que vous gardez privés. Touchez un objet pour lire le fil. **Paramètres** et l’étiquette de chaque fil renvoient aussi ici.

Un nouveau fil avec un client attend une heure avant d’être partagé, pour vous laisser le temps de changer d’avis. Il est partagé dans la demi-heure qui suit. Le retrait du partage et l’action **Garder privé** sont appliqués à votre équipe dans les 5 minutes.

## Retirer le partage

Touchez l’étiquette **Équipe** d’un fil, puis **Ne plus partager**. La Machine de chaque collègue supprime le fil, ses pièces jointes et ses entrées dans la chronologie, ou le fait dès qu’elle est de nouveau en ligne. Quelqu’un a peut-être déjà lu le fil.

L’action **Garder privé** sur une personne, une organisation ou un projet retire tout ce qui lui est associé du partage.

Si vous gardez privés deux fils avec la même entreprise, votre Machine vous demande une fois si vous voulez toujours garder cette entreprise privée.

## Qui peut voir les éléments partagés

Uniquement les Machines de vos collègues. Le chiffrement est de bout en bout. The Machine Network les transmet, mais ne peut pas les lire.

## Arrivée et nouveaux appareils

Un admin autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour chaque admin, et la première réponse est prise en compte. Ensuite, le partage ne demande plus d’approbation.

En attendant, le Graph et la Fleet de la nouvelle personne indiquent quels admins doivent encore l’autoriser. **Les miens** et **Équipe** apparaissent quelques secondes après l’approbation, sans actualiser la page.

La nouvelle Machine d’une personne déjà membre reçoit le Graph de l’équipe au bout de 24 heures. D’ici là, les admins peuvent toucher **Pas à eux** pour l’exclure.

## Quand une personne quitte l’équipe

À partir de ce moment, elle ne reçoit plus rien de nouveau. Ce qu’elle a partagé reste accessible à l’équipe. Un admin peut aussi **Retirer** une personne, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un admin désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Plus aucun nouvel élément n’est partagé.

**Désactiver** conserve ce que les collègues ont déjà reçu. **Désactiver et retirer les données partagées** demande à chaque Machine de les supprimer. Quand le partage est réactivé, chaque personne vérifie à nouveau les éléments avant leur partage.

## Arrêter de partager votre travail

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Les éléments qu’elles ont partagés sont récupérés.

Consultez aussi [Fleets](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
