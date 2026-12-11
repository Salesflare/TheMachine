---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 16c4c591d1581b94
---
Votre Machine lit tous les nouveaux messages et ne crée une tâche que lorsqu’un élément nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les éléments à traiter d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le valider), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le briefing d’une réunion ou le récap quotidien, une ligne précisant qu’il suffit de lire, sans rien à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine, repliées (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre, repliées (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages à [envoyer plus tard](send-later.md) et celles sans réponse à la question **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche conservée. ». **Ouvrir** vous y mène. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou à échéance demain au plus tard apparaissent d’abord, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les plus récentes s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance demain au plus tard apparaissent d’abord, puis les autres, de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine a repéré un signe indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais en retard. Quand un message indique que le travail est fait, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous choisissiez **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme aussi automatiquement. En revanche, une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne la ferme pas.

Quand un message vient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne associée à l’adresse que vous avez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une relecture ou une réponse, indique l’étape après **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après une question que vous avez posée : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est passée. Elle indique alors qui la fait toujours attendre.

Lorsqu’une tâche dépend d’un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour changer ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments concordent, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie de l’échange est toujours en attente, la tâche réapparaît et explique pourquoi.

Quand la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à son intention, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Quand le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article qui doit parler de vous, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, il est vérifié de la même façon avant la fermeture de la tâche. Votre Machine ne fait que lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour mettre les tâches récentes en avant après quelques jours d’absence. Il n’y a pas de nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, par exemple envoyer un message dans le chat, la modifier ou la mettre en attente. La consulter ne compte pas.

Les tâches urgentes, celles dont l’échéance approche et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Une nouveauté sur l’une d’elles la remet dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve, et elle ne vous le demande plus. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine fait une pause et la liste reste vide. Pendant une vérification, elle se réactive et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur utilisent le même filtre. Lorsque Travail ou Perso est activé, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine, par exemple un composant qui redémarre sans arrêt, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et son contenu, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il apparaît sur tous vos appareils jusqu’au récap suivant.

S’il n’y a pas de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou seulement pour le filtre choisi.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. L’option **Projet** sous **Détails** permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

L’option **Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et d’où elle peut envoyer des messages changent avec elle. **Annuler** dans la notification la remet à sa place.

Quand une tâche a besoin de votre autre domaine pour continuer et que les messages dont elle provient s’y trouvent tous, elle y est déplacée automatiquement et le travail reprend. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne touchez pas cette option. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement une fois son domaine déterminé. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Quand elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez marquée comme Perso compte comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Le travail qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) liée au travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez un autre moyen.

Une telle tâche Perso répond tout de même depuis l’adresse professionnelle qui a reçu son e-mail et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, les parcourt une par une dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** termine la tâche et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche une zone de texte à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour continuer pendant la réécriture. Une fois le nouveau brouillon prêt, il revient à la fin du parcours, marqué **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation sont ajoutées dès qu’elles sont prêtes. À la fin, le récapitulatif indique le nombre de tâches envoyées ou terminées et celles encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus à la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont en pause : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la rubrique Vérifications affiche « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte toutes les sources sans attendre. S’il n’y a aucune tâche ouverte, touchez la ligne de votre Machine pour afficher son état et **Détails**, qui ouvre les vérifications sous Connexions. Si des tâches sont ouvertes, l’option apparaît en haut de l’écran sur ordinateur. Une courte ligne s’affiche à cet endroit uniquement pendant une vérification ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent en attente. Si une nouvelle tâche est retenue jusqu’à un moment plus approprié, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche retenue jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle le message n’en nécessitait pas, par exemple « Vous étiez en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’affiche aucune raison si la vérification n’en a indiqué qu’une vague. Touchez un élément pour le lire, avec les messages échangés autour.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir la suite. Le nombre après un nom, par exemple (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails envoyés par The Machine, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** précise ce qu’il faut changer : la façon de faire ou, une fois le brouillon prêt, les éléments à modifier. Si vous laissez votre texte inachevé, il sera toujours là à votre retour. **Annuler** le supprime.

**Marquer comme fait** indique que la tâche est traitée. Sur ordinateur, cette option apparaît avec les autres boutons quand ils tiennent sur une seule ligne. Sur téléphone, elle est directement visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte aussitôt la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser avec la souris pour le fermer plus tôt. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack, ou en assistant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat adressé aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, sur les comptes Travail ou Perso concernés. Cette information n’apparaît pas dans la tâche. Elle fait partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour que la tâche soit faite autrement, précisez-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, votre Machine vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la relire](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat, par exemple « Renomme-la en… ». Votre titre reste affiché.

**Rouvrir** rétablit une tâche fermée. Elle réapparaît aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est classée parmi les nouvelles. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement fournies. Les factures réglées automatiquement, comme un prélèvement automatique ou un paiement par carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’avait d’utilité que jusqu’à une heure précise, comme une confirmation à obtenir avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos discussions récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack ait fini de les lire. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez à nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Quand un message plus récent modifie les plans, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met à jour ses tâches automatiquement. Une tâche toujours nécessaire suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et la raison. **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les principales actions : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation si la tâche en concerne une (pas uniquement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de création. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en possède un, et leurs initiales sinon. Si un logo est illisible en petit, par exemple un logo blanc sur fond transparent ou un nom écrit en très grand, les initiales s’affichent aussi.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît si le dernier échange avec cette personne remonte à longtemps ou est resté sans réponse. Elle indique aussi les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Quand une ligne indique un canal qui n’est pas connecté, l’option Connecter à côté ouvre cette connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique le message d’origine et affiche le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement avec le champ de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon montre le logo de sa destination, pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon fait suite à la contribution de quelqu’un ailleurs, comme une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette indication disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche sous la forme d’une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte, puis les réponses suivantes. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la vue, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, ajoute les messages plus anciens. Dans un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, indiqué par un chevron retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés sous **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire un e-mail et le parcourir pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les éléments absents de son en-tête, comme les adresses complètes en Cc, les destinataires en Cci ou une adresse de réponse différente. S’il n’y a rien à ajouter, aucun détail ne s’affiche.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou l’application d’origine du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Touchez son titre pour ouvrir le chat. Une tâche terminée reste concise. Le message d’origine est accessible sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne et vers celui que vous attendez : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, sous **+** sur téléphone ou avec `N`) permet de créer une tâche pour n’importe quoi. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée au bon endroit selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez la tâche avant de l’ajouter, votre texte et vos choix seront encore là la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les supprime.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, par exemple un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté du trombone permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers peuvent suffire : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit. Touchez-la pour la voir en taille réelle.
