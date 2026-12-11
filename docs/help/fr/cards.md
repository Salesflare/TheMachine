---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a2eab6dd955c0f8f
---
Votre Machine lit chaque nouveauté et crée une tâche uniquement quand quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, la dernière étape que vous avez confirmée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les éléments dus d’ici demain. Chaque tâche affiche **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le concrétiser), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant qu’il suffit de le lire, sans rien faire (**Fait** permet de le retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape dépend de quelqu’un d’autre sont repliées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui se contente de promettre de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Conservé comme tâche ouverte. » **Ouvrir** vous y mène. La recherche permet de trouver une tâche par son titre ou par le destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues d’ici demain, puis les questions de votre Fleet, ensuite les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes sont en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seule son indication change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain viennent d’abord, puis les autres sont classées de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore clôturée. **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais considérées comme en retard. Quand un message l’indique, la tâche se clôture automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquer comme fait**.

Une tâche que vous avez déjà réglée vous-même, par exemple en répondant dans Gmail ou Slack, se clôture aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne clôture pas la tâche.

Quand un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa véritable adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne à l’adresse que vous connaissez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape en question avec **En attente de**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive. C’est également le cas après une question que vous avez renvoyée : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si elle est dépassée. Elle indique alors la personne dont elle attend toujours une réponse.

Quand une tâche concerne un résultat à fournir par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôture pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôture alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour changer les critères de clôture, indiquez-le dans le chat.

Avant de la clôturer, votre Machine compare le résultat avec ce qui a été convenu dans le fil de discussion, par exemple le prix, le texte ou le lien que vous avez envoyé. Elle ne clôture la tâche que si les éléments correspondent, et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne n’a pas attendu votre accord ou si votre partie d’un échange est toujours en attente, la tâche réapparaît en expliquant pourquoi.

Quand la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à son intention, la tâche en attente se clôture à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Quand le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et que ce n’était pas le cas au début de l’attente, elle le vérifie de la même manière avant de clôturer la tâche. Elle consulte uniquement la page, comme n’importe quel visiteur, et n’envoie jamais rien.

Si le résultat ne figure pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le lendemain matin. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles restent en tête après quelques jours d’absence. Une nouveauté signifie un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. La simple consultation ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme inutiles toutes les tâches de Plus anciennes après une seule confirmation, comme **Pas nécessaire** le fait pour chaque tâche individuellement, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Si vous ne répondez pas pendant une autre semaine, elle est repliée dans Revient plus tard, et elle n’est plus comptabilisée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la réactive.

Une fois par semaine, un projet qui n’a pas avancé et ne comporte aucune tâche ouverte peut recevoir une tâche indiquant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, sa ligne l’indique avec **Vérifier maintenant** juste en dessous.

**Tout**, **Travail** et **Perso**, en haut de la barre latérale, permettent d’afficher toutes les tâches ou un seul type. Votre téléphone et votre ordinateur affichent le même choix. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un élément qui ne cesse de redémarrer, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre catégorie : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et son nombre d’éléments, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Appuyez dessus pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois que vous l’avez ouvert ou que vous avez appuyé sur son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Si aucun récap récent n’est disponible, la ligne indique **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en attente, pour Travail et Perso, ou uniquement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche son nom sous le titre. Appuyez dessus pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche dans votre autre domaine. Les éléments qu’elle peut lire et d’où elle peut envoyer des messages changent avec elle. **Annuler** dans la note permet de la remettre à sa place.

Quand une tâche doit passer dans votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et reprend. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement une fois son domaine déterminé. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez étiquetée Perso est considérée comme Perso. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche liée à votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est considérée comme Perso dès le départ.

Une activité professionnelle reçue sur un compte personnel, par exemple un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est considérée comme Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, mais jamais l’endroit où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche Perso de ce type répond toujours depuis l’adresse professionnelle qui a reçu son e-mail. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Quand plusieurs tâches sont en attente, **Passer en revue**, dans l’en-tête de Pour vous, permet de les parcourir une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

Fait marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie ce qui est à l’écran, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** remplace les boutons par un champ de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec votre texte. Appuyez sur Entrée pour passer à la suite pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin du parcours avec la mention **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet d’envoyer votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récap indique le nombre de tâches envoyées ou clôturées, ainsi que celles qui sont toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. La section Vérifications sous Connexions indique « Suspendues pour la nuit, reprise à 06:30 ». Cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou appuyez sur une tâche pendant la nuit pour reprendre les vérifications normalement, jusqu’à une heure d’inactivité. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher les **Détails** et ouvrir Vérifications sous Connexions. S’il y a des tâches ouvertes, l’option se trouve en haut de la page sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou lorsqu’une vérification a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent en attente. Si une nouvelle tâche attend le bon moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche en attente jusqu’à demain 08:30 ».

Appuyez sur la ligne pour voir chaque fil d’e-mails, chat et notification, accompagné de l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’a nécessité aucune action, comme « Vous étiez seulement en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique pas de raison si la vérification n’en a trouvé qu’une vague. Appuyez sur un élément pour le lire avec les messages autour.

Les 10 premiers éléments s’affichent. Appuyez sous la liste pour voir les autres. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà dans la liste ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails de votre Machine, comme le récap du matin ou un avis de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** vous invite à préciser ce qu’il faut changer : la façon de faire, ou, si un brouillon est prêt, les changements à y apporter. Si vous laissez votre texte inachevé, vous le retrouverez en revenant. **Annuler** le supprime.

**Marquer comme fait** indique que la tâche est réglée. Sur ordinateur, ce bouton apparaît avec les autres quand ils tiennent sur une ligne. Sur téléphone, il est visible sur une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche disparaît immédiatement de la liste, avec **Annuler** dans le message. Faites glisser le message pour le fermer, ou faites-le glisser avec la souris, pour le clôturer plus rapidement. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat adressé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes liés à Travail ou Perso. Cela ne s’affiche pas dans la tâche. Ces données font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit faite autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une date d’échéance, elle vous le dit.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une révision](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom**, sous **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple « Renomme-la en … ». Votre titre reste inchangé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle revient aussi automatiquement quand quelque chose de nouveau se produit, comme un nouveau message de la personne, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est classée comme nouvelle. La conversation reprend là où elle s’était arrêtée, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement qu’elle contient. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Si un e-mail ultérieur indique que la facture a été payée, par exemple si l’expéditeur confirme la réception de votre paiement, la tâche se clôture automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’a de raison d’être que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se clôture automatiquement une fois cette heure passée. Elle apparaît dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant d’indiquer qu’un message ou un transfert destiné à quelqu’un est prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lues. Si un message ultérieur montre que la tâche est déjà terminée, par exemple si la demande a été faite et acceptée, la tâche se clôture automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Quand un message plus récent change le programme, par exemple si une fête est déplacée ou une réservation annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau programme. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce vous présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Le brouillon de cette réponse est préparé en premier, pour qu’il soit prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation quand il y en a une (et pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso et la date de création. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Les personnes et organisations sont accompagnées de leur photo ou de leur logo s’il y en a un dans le Graph, ou de leurs initiales. Si un logo est illisible à cette taille, par exemple du texte blanc sur un fond transparent ou un long nom, les initiales s’affichent aussi.

Parfois, une ligne discrète indique ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle s’affiche si le dernier échange est ancien ou sans réponse, et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de deviner.

Quand un canal non connecté est mentionné, l’option Connecter à côté permet de le connecter.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il est destiné, pour que vous voyiez tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte de l’avis de quelqu’un dans une autre conversation, par exemple une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Appuyez dessus pour lire le message. Il disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages avant celui lié à la tâche, puis les réponses après. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent en affichage, dans un chat ou un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’ajouter des messages plus anciens. Les autres messages d’un e-mail sont repliés au-dessus et en dessous du message concerné. **Retour à la tâche**, avec une flèche de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre sur le même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses sont cliquables, jamais présentés sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant le chargement de ses images.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’app Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement ce qui ne figure pas dans son en-tête, comme les adresses complètes en Cc, en Cci ou une adresse de réponse différente. S’il n’y a rien à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages qui ont précédé le début du fil. **Ouvrir dans Slack**, ou dans l’app d’origine du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (appuyez sur un élément pour le modifier), votre dernière note et le résultat d’un agent de codage. Le titre ouvre le chat. Une tâche terminée reste compacte : le message d’origine se trouve dans **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message envoyé à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, elle est classée selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous la fermez avant de l’ajouter, votre texte et vos choix seront toujours là à votre prochaine visite. Les fichiers, eux, ne seront pas conservés. **Supprimer** dans le message les retire.

- **Échéance** : saisissez une date ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans la langue de votre choix. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo situé à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). × permet d’en retirer un.

Les fichiers restent associés à la tâche, et The Machine les lit lorsqu’elle s’en occupe. Les fichiers seuls suffisent : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Appuyez dessus pour l’afficher en taille réelle.
