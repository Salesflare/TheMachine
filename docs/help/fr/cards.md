---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez ce que signifie chaque partie d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1ea4d89ae3368946
---
Votre Machine lit tous les nouveaux messages et ne crée une tâche que si quelque chose nécessite votre attention. Une seule tâche par sujet, même s’il s’étend sur plusieurs messages.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, la dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, avec d’abord les échéances d’aujourd’hui ou de demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le mettre en œuvre), **Vous attend** (elle nécessite d’abord votre décision ou votre réponse ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne précisant qu’il s’agit uniquement d’une lecture, sans action à effectuer (**Fait** la fait disparaître).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine, repliées (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre, repliées (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure à laquelle elles ont été terminées, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Laissé ouvert. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche à partir de son titre ou du destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou à échéance aujourd’hui ou demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou à échéance aujourd’hui ou demain s’affichent d’abord, puis les autres, de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais signalées comme en retard. Quand un message indique que le travail est terminé, la tâche se ferme automatiquement après un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail a été fait avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme également automatiquement. Une réponse indiquant qu’un fichier est joint alors que ce n’est pas le cas ne la ferme pas.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une révision ou une réponse, indique l’étape **En attente de**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après une question que vous avez posée en retour : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est passée. Elle indique alors la personne dont elle attend toujours une réponse.

Lorsqu’une tâche attend un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’affiche sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement en indiquant le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie d’un échange est toujours en attente, la tâche réapparaît et en indique la raison.

Si la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à son intention, la tâche en attente se ferme à la place et renvoie vers cette autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment où elle doit relancer la personne. Si le résultat y figure, alors qu’il n’y figurait pas au début de l’attente, elle le vérifie de la même façon avant de fermer la tâche. Elle consulte uniquement la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le lendemain matin. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page concernée dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes apparaissent en premier après quelques jours d’absence. Une nouveauté désigne un nouveau message dans la tâche ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, celles dont l’échéance approche et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes, après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté dans une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et elle ne pose plus la question. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et le nombre affiché sur l’icône de l’application ainsi que le récap du matin ne la comptabilisent plus. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet devenu inactif, sans tâche ouverte, peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique et affiche **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou un seul type. Votre téléphone et votre ordinateur utilisent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’affichage complet. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre affichage : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le titre de votre dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Appuyez dessus pour relire ce récap, puis sur **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou appuyez sur son **×**, il reste accessible sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [Tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les sources que la tâche peut lire et les canaux depuis lesquels elle peut envoyer des messages changent avec elle. **Annuler**, dans la note, permet de la remettre à sa place.

Lorsqu’une tâche doit passer dans votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et reprend. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous n’avez pas appuyé dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est identifié. D’ici là, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte professionnelle que vous avez étiquetée Perso compte comme Perso. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise, tandis qu’une tâche concernant votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est associée à Perso dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, par exemple un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) concernant le travail, est associée à Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où la tâche s’affiche et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche Perso de ce type répond tout de même depuis l’adresse professionnelle à laquelle l’e-mail a été envoyé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, les parcourt une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour passer à la suivante pendant la réécriture. Lorsque le nouveau brouillon est prêt, la tâche revient à la fin du parcours et porte la mention **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet d’envoyer votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récap indique le nombre de tâches envoyées ou terminées et le nombre de celles encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30. Vos tâches sont ainsi prêtes avant le récap du matin. Dans Connexions, Vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour la voir, avec **Détails**, qui ouvre Vérifications dans Connexions. S’il y a des tâches ouvertes, cette ligne apparaît en haut de la liste sur ordinateur. Elle ne s’affiche que pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Cette ligne ne concerne que cette vérification : les tâches déjà présentes dans votre liste ne changent pas. Si une nouvelle tâche attend le bon moment, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche retenue jusqu’à demain 08:30 ».

Appuyez sur la ligne pour consulter chaque fil d’e-mails, chat et notification, accompagné de l’icône de sa source. Vous verrez qui a écrit, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a fourni qu’une vague. Appuyez sur un élément pour le lire avec le contexte de la conversation.

Les 10 premiers éléments s’affichent. Appuyez sous la liste pour voir les autres. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** vous invite à préciser ce qu’il faut changer : la façon de faire ou, lorsqu’un brouillon est prêt, les modifications à y apporter. Si vous laissez votre texte inachevé, vous le retrouverez à votre retour. **Annuler** le supprime.

**Marquer comme fait** indique que la tâche est traitée. Sur ordinateur, le bouton s’affiche avec les autres quand ils tiennent sur une ligne. Sur téléphone, il est visible pour les tâches prêtes sans brouillon ou celles qui vous posent une question. Sinon, il se trouve en haut du menu **…**. La tâche disparaît immédiatement de la liste et un message propose **Annuler**. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus rapidement. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack, ou pendant une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes associés à Travail ou Perso. Ces informations ne s’affichent pas dans la tâche. Elles font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour la terminer autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si un élément ne peut pas être modifié, comme une échéance, votre Machine vous le dit.

Dans le menu **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez aussi préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom**, sous **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple « Renomme-la en… ». Le titre choisi est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle peut aussi revenir automatiquement en cas de nouveauté, comme un nouveau message de l’autre personne, mais pas après votre propre réponse. La tâche indique alors sa date de retour et est classée comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les modalités de paiement mentionnées sur la facture. Les factures payées automatiquement, par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois cette heure passée. Elle est déplacée dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos échanges récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a reçu la demande et répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la rédaction de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Quand un message plus récent modifie le programme, par exemple si une fête est déplacée ou une réservation annulée, The Machine met elle-même à jour ses tâches. Une tâche toujours utile suit le nouveau programme. Si elle n’a plus rien à faire, elle est déplacée dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et la raison, et **Annuler** permet de la rétablir pendant un jour.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Appuyez sur un nom pour ouvrir la page correspondante dans le Graph.

Les noms et les organisations sont accompagnés d’une photo ou d’un logo si le Graph en possède un, sinon de leurs initiales. Un logo difficile à lire en petite taille, par exemple blanc sur fond transparent ou sous la forme d’un long mot-symbole, est remplacé par une initiale.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît si votre dernier échange avec cette personne remonte à longtemps ou est resté sans réponse, et signale les canaux non connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Si la ligne indique un canal non connecté, appuyez sur **Connecter** à côté pour ouvrir la connexion correspondante.

Le titre décrit l’action à effectuer et ne change que si celle-ci change. Une tâche terminée conserve son titre, suivi de la façon dont elle s’est terminée, par exemple « Fait : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec la zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination, pour vous permettre de voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon reprend une suggestion formulée ailleurs, par exemple par un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Appuyez dessus pour lire le message. Cette indication disparaît si une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une conversation unique, du plus ancien message au plus récent : les messages précédant celui dont parle la tâche, puis les réponses suivantes. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’affichent dans la vue, le chat et le fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, affiche les messages plus anciens. Les autres messages du fil d’e-mails sont repliés au-dessus et en dessous. **Retour à la tâche**, dans le menu **⋮** avec une flèche de retour, ferme le message et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, joignez un fichier avec le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre sur le même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais en texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les éléments qui ne figurent pas dans son en-tête, comme les adresses complètes en Cc, en Cci ou une autre adresse de réponse. Si aucun complément n’est disponible, la section est vide.

Une réponse dans un fil Slack affiche également les messages qui ont précédé le début du fil. **Ouvrir dans Slack**, ou ouvrir le message dans l’application correspondante, se trouve dans le menu **⋮**.

**Détails** affiche le nom de la tâche, son projet et son domaine (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Appuyez sur son titre pour ouvrir le chat. Une tâche terminée reste compacte ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui qui attend une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée dans le domaine qui correspond à la personne et au sujet. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant d’ajouter la tâche, votre texte et vos choix seront conservés pour la prochaine fois, mais pas les fichiers. **Supprimer**, dans le message, permet de les retirer.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue aussi. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, un e-mail, Slack, Teams, WhatsApp, Telegram ou tout autre message auquel The Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers seuls suffisent : elle complète la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en miniature. Appuyez dessus pour la voir en taille réelle.
