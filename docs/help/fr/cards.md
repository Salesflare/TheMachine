---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 351a064abe034536
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support prise en charge par votre équipe ou une proposition que personne n’a demandée ne figurent généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum, et votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche porte l’une de ces mentions : **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord votre décision ou une réponse ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant que le contenu est simplement à lire, sans rien à faire (**Fait** permet de le retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine, repliées (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape incombe à quelqu’un d’autre, repliées (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages [à envoyer plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note sur un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources de la zone de la tâche et exclut les sources privées.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** permet d’y accéder. La recherche retrouve une tâche par son titre ou son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues demain ou avant, puis les questions de votre Fleet, les relances d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Les autres groupes de tâches ouvertes affichent d’abord celles en retard ou dues demain ou avant, puis les autres de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

Après les tâches bientôt dues, viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent à la fin. Votre Machine en juge selon ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité de vos relations et le fait que l’attente empire la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches qui ne sont pas bientôt dues. Elle porte la mention **Contribue à :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche reste ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches n’apparaissent jamais comme étant en retard. Quand un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la marquiez comme terminée.

Si un message indique que le travail a été fait avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement quand votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas ne suffit pas à la fermer.

Quand un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » Le message est associé à l’adresse de son expéditeur, jamais au nom qu’il a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, pour une révision ou une réponse par exemple, indique l’étape concernée sous **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive. C’est aussi le cas après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique alors qui doit encore répondre.

Quand une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est prêt. Elle se ferme alors automatiquement et affiche le résultat ainsi que **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent, et indique ce qu’elle a vérifié. En cas de différence, si la personne a ignoré votre accord ou si votre propre partie de l’échange n’est pas terminée, la tâche revient et l’indique.

Si sa réponse figure déjà dans une autre tâche, par exemple une réponse à un message que vous lui avez envoyé, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne génère qu’une tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom sera cité, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure alors qu’il n’y figurait pas au début de l’attente, il est vérifié de la même façon avant la fermeture de la tâche. Votre Machine se contente de lire la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte à nouveau le matin suivant. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes s’affichent en premier après quelques jours d’absence. Une nouveauté signifie un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, bientôt dues ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente aggrave, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque toutes les tâches de Plus anciennes comme non nécessaires après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois. Vous pouvez **Annuler** cette action. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une fois la question **Toujours utile ?**. **Pas nécessaire** la ferme, avec **Annuler** pour revenir en arrière. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et elle n’est plus comptée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet inactif sans tâche ouverte peut générer une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’ensemble des tâches. Une alerte concernant votre Machine, comme un élément qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap, puis **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en cours, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et envoyer sont déplacés avec elle. **Annuler**, dans la note, permet de la remettre à sa place.

Quand une tâche doit passer dans votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et poursuit son cours. Sinon, elle affiche **Déplacer vers Travail**, et rien n’est déplacé tant que vous ne touchez pas ce bouton. Une tâche que vous avez créée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est identifié. En attendant, elle n’appartient ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Quand elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les messages destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message de votre famille reçu sur votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où la réponse est envoyée : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle qui a reçu l’e-mail. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une à une, dans l’ordre de la liste, avec chaque brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante. Vous pouvez annuler cette action. Sur un ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec votre texte. Vous pouvez passer à la suivante pendant la réécriture en appuyant sur Entrée. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un récap indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont ajoutés à la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la ligne des vérifications indique « Suspendues pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à une heure d’inactivité. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre les vérifications dans Connexions. Si des tâches sont ouvertes, cette option apparaît en haut de la liste sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Quand une nouvelle tâche attend un meilleur moment, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, et la tâche créée ou la raison pour laquelle le message n’a rien nécessité, comme « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique pas de raison si la vérification n’en a donné qu’une vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez sous ceux-ci pour voir le reste. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos réponses sont lues pour fournir du contexte et suivre les promesses, mais ne sont pas de nouveaux e-mails. Les e-mails envoyés par The Machine, comme le récap du matin ou une notification de correctif, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche sa prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. Pour un groupe, son type, son nom et sa taille sont indiqués en premier, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Dans un fil Slack, le nom du canal apparaît sous **Où**. Pour un chat privé, le nom de la personne s’affiche.

Quand une tâche est liée à une conversation de la [Boîte de réception](inbox.md), sa mise en attente met aussi la conversation en attente. Lorsque vous marquez comme terminée la dernière tâche ouverte, la conversation est marquée comme terminée. Rouvrir la tâche ou retirer sa mise en attente réactive la conversation.

**Demander des modifications** indique quoi modifier : la façon de procéder ou, une fois le brouillon prêt, ce qu’il faut changer dedans. Si vous laissez votre texte inachevé, il vous attend à votre retour. **Annuler** l’efface.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le deuxième brouillon ou conservez le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est réglée. Sur ordinateur, le bouton apparaît avec les autres quand ils tiennent sur une ligne. Sur téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et le message affiche **Annuler**. Faites glisser le message pour le fermer ou faites-le glisser hors de l’écran avec la souris. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir touché **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes de son domaine Travail ou Perso. Cela n’apparaît pas dans la tâche. Ces informations sont incluses dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit terminée autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si votre Machine n’a pas pu modifier un élément, comme une échéance, elle vous le dit.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la relire](ask-to-review.md).
- **Répéter…** : la tâche [revient régulièrement](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la… ». Le nouveau titre est conservé.

**Rouvrir** réactive une tâche fermée. Elle revient aussi automatiquement quand un événement nouveau survient, comme un nouveau message de la personne, mais pas lorsque vous lui répondez. La tâche indique alors qu’elle est de retour et est classée comme nouvelle. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche qui contient le montant, la date d’échéance et les informations de paiement fournies. Les factures payées automatiquement, par prélèvement ou avec une carte enregistrée, par exemple, ne deviennent pas des tâches. Quand un e-mail ultérieur indique que la facture est payée, comme une confirmation de paiement de l’expéditeur, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure donnée, comme une confirmation avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple parce que la personne a été sollicitée et a accepté, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est mis en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message récent modifie les plans, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met elle-même à jour ses tâches. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les principales actions : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Elle disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message d’accueil apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne dessous indique les personnes concernées, l’organisation quand le sujet porte sur une organisation, le projet, Travail ou Perso et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les personnes et les organisations affichent leur photo ou leur logo si le Graph en possède un, sinon leurs initiales. Un logo illisible à cette taille, comme du texte blanc sur fond transparent ou un mot-symbole large, est remplacé par l’initiale.

Parfois, une ligne discrète indique ce qui n’est pas connu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle apparaît quand le dernier échange avec une personne est ancien ou sans réponse et indique les canaux non connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Quand un canal non connecté est mentionné, l’option Connecter affichée à côté permet de le connecter.

Le titre indique ce qui doit être fait et ne change que si cela change. Une tâche terminée conserve son titre et indique comment elle s’est terminée en dessous, par exemple « Terminé : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine et affiche le logo du service correspondant. Touchez-la pour ouvrir cette conversation dans la même fenêtre que la Boîte de réception : un chat permet de répondre dans la conversation, avec le champ de saisie, et un e-mail s’affiche dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il est destiné. Vous voyez ainsi immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Quand le brouillon s’appuie sur la contribution de quelqu’un d’autre, par exemple une suggestion d’un collègue dans Slack, une ligne l’indique, comme « D’après Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages qui précèdent celui de la tâche et les réponses qui le suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent en vue détaillée, dans un chat ou un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, affiche les messages plus anciens. Dans un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, dans le menu **⋮** et marqué par une flèche de retour, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans la réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et adresses apparaissent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, l’e-mail s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, les destinataires en Cci ou une adresse de réponse différente. S’il n’y a rien à ajouter, aucun détail n’apparaît.

Une réponse dans un fil Slack affiche également les messages envoyés avant le début du fil. **Ouvrir dans Slack** ou l’application d’origine du message se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un de ces éléments pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message d’origine se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée dans le domaine approprié selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez la tâche avant d’en créer une autre : votre texte et vos choix seront conservés la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez une date ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient régulièrement. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit quand elle s’en occupe. Vous pouvez ajouter uniquement des fichiers : The Machine crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
