---
title: Graph d’équipe
area: fleet
summary: Expérimental. Partagez le travail avec les clients avec votre Fleet Travail, comme dans un CRM. Découvrez ce qui est partagé, ce qui ne l’est jamais et comment garder des éléments privés.
covers: team-graph
code: machine/shared_graph/core.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: 578b076d925bf7b5
---
Dans une Fleet Travail, votre Machine peut partager le travail avec les clients avec les Machines de vos collègues, comme dans un CRM partagé. Cette fonctionnalité est **Expérimental** et désactivée par défaut.

## L’activer

Un admin active **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**, puis confirme que l’entreprise peut partager ces e-mails et en a informé ses employés. Tout le monde voit si le partage est activé.

Le fait d’exiger l’e-mail pro ou l’agenda de tout le monde l’active aussi. Chaque personne choisit ensuite les autres éléments à partager dans **Vos connexions**. Le premier partage d’un nouveau collègue est différé d’une heure, pour lui laisser le temps de garder des éléments privés.

## Vos connexions

**Vos connexions**, dans **Ce qui est partagé**, répertorie chaque connexion avec un interrupteur. Les connexions professionnelles associées au domaine de votre Fleet sont activées par défaut. Celles associées au domaine d’une autre entreprise sont désactivées par défaut et portent la mention « Autre entreprise, non partagé ». C’est aussi le cas des connexions de votre propre entreprise si la Fleet appartient à un client. Les connexions personnelles ne sont jamais partagées. Désactiver une connexion retire les éléments qu’elle a partagés.

Un agenda auquel vous accédez avec vos propres identifiants apparaît sous son propre nom, comme un agenda personnel.

Même lorsqu’une connexion est activée, chaque fil de discussion est classé séparément. Le Slack de votre entreprise ne compte que comme une connexion entre collègues. Seul un chat Slack Connect avec une autre entreprise peut concerner un client. Les fils personnels, entre collègues uniquement, sensibles ou automatisés ne sont pas partagés, sauf si vous choisissez de les partager vous-même.

## Exigé par la Fleet

Un admin peut exiger l’**E-mail pro** et l’**Agenda pro** de tout le monde dans le domaine de la Fleet, sous **Exigé par la Fleet**, après avoir confirmé que l’entreprise en a informé ses employés. Comme dans n’importe quel CRM, les e-mails professionnels appartiennent à l’entreprise. Les connexions exigées indiquent « Exigé par » votre Fleet et ne peuvent pas être désactivées. Les fils que vous gardez privés le restent.

## Ce qui est partagé avec l’équipe

- Les fils de discussion avec des clients : les e-mails professionnels échangés avec des personnes extérieures à votre entreprise, pièces jointes comprises. Si votre boîte de réception ne peut pas fournir une pièce jointe, le fil est partagé sans elle et indique « non disponible ».
- Les réunions avec des clients : une courte ligne dans la **Chronologie**, pas la réunion elle-même.
- Les personnes, organisations et projets professionnels, avec une courte chronologie. Dans **Chronologie**, **Les miens** affiche vos copies. **Équipe** ajoute les éléments partagés avec vous par vos collègues. Les copies d’un même message ne comptent qu’une fois, et votre copie conserve ses actions. Survolez ou touchez **via … +3** pour voir tous les collègues qui ont partagé ce message.
- Une petite copie du logo d’une organisation et de la photo professionnelle d’une personne, obtenue depuis une recherche, Slack, LinkedIn, X, Salesflare ou Microsoft. Jamais de photo provenant de Google Contacts, WhatsApp, Telegram ou Facebook, ni de photo que vous avez modifiée ou supprimée.
- Sur un tableau Équipe, les réunions d’un projet, les notes Zoom, les conversations Intercom et les chats. Les éléments sensibles, comme les transactions, et les chats réservés aux collègues ne sont pas partagés.
- Le nombre et les dates des éléments du [brief d’équipe](fleet.md#brief-requests) d’un collègue.
- Les réponses lorsqu’un collègue demande qui connaît une personne ou souhaite obtenir le contexte d’une réunion. Consultez [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- Les [apprentissages de l’équipe](fleet.md#team-learnings) : la façon dont l’équipe travaille, sans nom ni détail sur les clients.

## Avant d’écrire à quelqu’un

Lorsque vous écrivez à un client avec qui un collègue vient d’échanger, une discrète ligne apparaît au-dessus de la zone de message, par exemple « Ada lui a envoyé un e-mail hier ». Elle s’affiche lorsque vous répondez dans votre [Boîte de réception](inbox.md), dans le brouillon d’une tâche et lors de la rédaction d’un [nouvel e-mail](email-composer.md). Touchez-la pour lire ce qui a été partagé. Elle ne retarde jamais l’envoi de votre message.

Elle s’affiche si un collègue est le dernier d’entre vous à avoir envoyé un e-mail à cette personne ou à l’avoir rencontrée au cours des 7 derniers jours, dans une conversation à laquelle vous ne participez pas. Dès que vous lui avez écrit ou que vous l’avez rencontrée depuis, la ligne disparaît.

Une réunion compte uniquement si toute l’équipe peut lire la réunion elle-même, par exemple une réunion sur un tableau partagé, et si votre collègue y était invité.

La ligne utilise uniquement les informations auxquelles toute l’équipe a déjà accès dans les comptes professionnels de l’entreprise associée à la Fleet. Une conversation que vous avez déplacée dans Personnel ne génère aucune ligne. Si deux Fleets utilisent le même domaine e-mail, la ligne s’affiche uniquement pour les comptes que vous avez associés à l’entreprise de cette Fleet. Un fil privé, personnel, sensible ou partagé avec des personnes précises ne génère aucune ligne. C’est aussi le cas si un collègue a quitté la Fleet ou a cessé le partage, ou si le partage est désactivé dans la Fleet.

## Exclu du partage automatique

- Les fils sensibles : achat ou vente d’une entreprise, investissements, négociations, RH et recrutement, sujets juridiques, santé, argent et sécurité. Même leur existence n’est pas partagée.
- Les e-mails automatisés : reçus, factures, alertes, newsletters et factures de fournisseurs.
- Les fils réservés aux collègues, les e-mails personnels et tout ce qui provient d’un compte personnel. Les éléments personnels ne sont jamais partagés, même si vous touchez Équipe.
- Tout élément que vous avez marqué **Garder privé**, ainsi que les tableaux et projets configurés sur « Vous uniquement ».
- Les personnes que vous avez classées dans Personnel, comme votre famille ou vos amis, et leurs e-mails. Un projet auquel ces personnes participent est tout de même partagé avec son tableau, mais sans elles.

Chaque fil est évalué en fonction de son contenu, et l’évaluation peut être erronée. Vérifiez ce qui serait partagé et utilisez **Garder privé** pour corriger le classement. Le partage d’un fil avec l’équipe ou des personnes précises annule son classement comme sensible. Vérifiez donc qui y aura accès.

## Partager un tableau avec des personnes choisies

Dans le menu **⋯** d’un tableau, touchez **Partager le tableau…**, puis choisissez des collègues. Eux seuls auront accès aux projets du tableau et à leur chronologie complète : e-mails, réunions et notes Zoom, conversations Intercom, chats, tâches et déplacements. Les éléments sensibles, comme les transactions, sont aussi partagés.

Les fils personnels et réservés aux collègues ne sont pas partagés, pas plus que ceux de votre famille et de vos amis, les e-mails automatisés et les connexions que vous n’avez pas sélectionnées.

- Un projet ajouté au tableau par la suite est aussi partagé. Si vous le retirez du tableau, le partage est annulé.
- Si vous retirez une personne du partage ou si vous ne choisissez personne, les éléments partagés sont supprimés de sa Machine.
- Pour partager un seul fil avec des personnes choisies, touchez son libellé, puis **Partager avec…**. Cela peut inclure des e-mails professionnels sensibles ou automatisés, mais jamais des fils personnels ou réservés aux collègues.

## En cas de doute, le partage attend

Quand votre Machine n’est pas sûre, elle ne partage rien. Les fils concernés attendent dans **Partager ceux-ci ?**, regroupés par type, par exemple « Échanges avec des partenaires et annonces », et accompagnés d’une suggestion :

- **Partager avec l’équipe** : tout le monde dans la Fleet.
- **Partager avec…** : uniquement les collègues que vous choisissez, par exemple un membre du tableau pour des discussions avec des investisseurs.
- **Garder privé** : le contenu reste visible par vous seul.

Un seul toucher suffit pour décider du sort d’un groupe entier. Ouvrez un groupe pour décocher les fils que vous souhaitez traiter un par un.

Les discussions sur l’achat, la vente ou l’investissement dans une entreprise, ainsi que les sujets de conseil d’administration, sont sensibles et ne sont donc pas proposées ici. Les échanges professionnels courants avec une entreprise partenaire concernent des clients.

## Avant le premier partage

Votre premier partage est effectué automatiquement une heure après que votre Machine vous en a informé. Pendant cette heure, ouvrez **Fleet**, puis **Ce qui est partagé** pour voir, par organisation, les fils de discussion avec des clients qui seraient partagés. Touchez **Garder privé** sur ceux que vous souhaitez exclure, ou **Partager maintenant** pour les partager sans attendre. Les admins voient qui n’a pas encore partagé ses éléments.

## Ce qui est partagé

Tant que le partage est activé, **Fleet** › **Ce qui est partagé** affiche tous les éléments : le nombre d’éléments par type, chaque fil partagé et la raison de son partage, ceux qui attendent sous **Partager ceux-ci ?**, ainsi que les éléments que vous gardez privés. Touchez un objet pour le lire. **Paramètres** et le libellé de chaque fil renvoient aussi à cette page.

Un nouveau fil avec un client attend une heure avant d’être partagé, afin que vous puissiez changer d’avis. Il est ensuite partagé dans la demi-heure. L’annulation du partage et l’action **Garder privé** sont répercutées auprès de votre équipe dans les 5 minutes.

## Annuler le partage

Touchez le libellé **Équipe** d’un fil, puis **Ne plus partager**. La Machine de chaque collègue supprime le fil, ses pièces jointes et les lignes associées dans la chronologie, ou le fait dès qu’elle est reconnectée. Quelqu’un a peut-être déjà lu le contenu.

L’action **Garder privé** sur une personne, une organisation ou un projet annule le partage de tout son contenu.

Si vous gardez privés deux fils concernant la même entreprise, votre Machine vous demande si vous souhaitez toujours garder cette entreprise privée.

## Qui peut voir ces éléments

Seules les Machines de vos collègues y ont accès. Le chiffrement est de bout en bout. The Machine Network les transmet, mais ne peut pas les lire.

## Rejoindre la Fleet et utiliser de nouveaux appareils

Un admin autorise chaque personne une seule fois. La demande apparaît dans **Tâches** pour tous les admins, et la première réponse est prise en compte. Ensuite, le partage ne nécessite plus d’autorisation.

D’ici là, le Graph et la Fleet de la nouvelle personne indiquent quels admins doivent répondre. **Les miens** et **Équipe** s’affichent quelques secondes après l’autorisation, sans actualiser la page.

La nouvelle Machine d’une personne déjà membre reçoit le Graph de l’équipe après 24 heures. En attendant, les admins peuvent toucher **Pas à eux** pour empêcher son ajout.

## Lorsqu’une personne quitte la Fleet

Elle ne reçoit plus rien à partir de ce moment. Ce qu’elle a partagé reste accessible à l’équipe. Un admin peut aussi **Retirer** une personne, puis **Partager à nouveau** plus tard.

## Désactiver le partage pour tout le monde

Un admin désactive **Partager le Graph dans cette Fleet** dans **Ce qui est partagé**. Aucun nouvel élément n’est partagé, et la page l’indique.

**Désactiver** conserve les éléments déjà reçus par les collègues. **Désactiver et retirer les données partagées** les supprime de toutes les Machines. Lorsque le partage est réactivé, chaque personne doit d’abord vérifier à nouveau les éléments.

## Arrêter de partager vos propres données

Désactivez vos connexions dans **Vos connexions**, sauf si la Fleet les exige. Les éléments qu’elles ont partagés sont retirés.

Consultez aussi [Fleets](fleet.md) et [Sécurité et confidentialité](security-and-privacy.md).
