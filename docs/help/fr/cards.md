---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à recevoir votre accord. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c0eb7f4797d44259
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support pris en charge par votre équipe ou une proposition que personne n’a demandée ne figurent généralement pas dans votre liste.

## Où trouver vos tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou la résolution d’un problème, s’est effectuée pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant une journée au maximum. Votre téléphone en est aussi averti.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui arrive à échéance aujourd’hui ou demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le concrétiser), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous indique laquelle), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant qu’il s’agit simplement d’une lecture, sans rien à faire (**Fait** permet de la clôturer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape revient à quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de clôture, par exemple « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note qui explique un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources du domaine concerné par la tâche et ignore celles qui sont privées.

Après un envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard, jusqu’à lundi. » Une réponse qui promet seulement de faire le travail, comme « Je vous l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y conduit. La recherche permet de trouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord ce qui est en retard ou arrive à échéance aujourd’hui ou demain, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou arrivant à échéance aujourd’hui ou demain apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Juste après les tâches qui arrivent bientôt à échéance viennent celles qui comptent le plus. Celles qui perdent leur raison d’être apparaissent à la fin. Votre Machine évalue leur importance selon ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et le risque que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs apparaît avant les autres tâches qui ne sont pas imminentes, avec **Aide :** et le nom de l’objectif en dessous.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est encore ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches n’apparaissent jamais comme étant en retard. Lorsqu’un message indique que le travail est terminé, la tâche se clôt automatiquement au bout d’une journée, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se clôt avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se clôt automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas ne suffit pas à la clôturer.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de l’expéditeur.

Une tâche qui attend encore quelqu’un d’autre, par exemple une révision ou une réponse, indique **En attente de :** et l’étape concernée. Elle se trouve dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. Il en va de même après que vous avez posé une question en retour : la tâche réapparaît le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est passée. Elle indique alors qui la fait encore attendre.

Lorsqu’une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui a été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne clôt la tâche que si tout correspond, et indique ce qu’elle a vérifié. En cas de différence, si la personne n’a pas attendu votre accord ou si votre partie d’un échange est encore en attente, la tâche réapparaît et l’indique.

Si la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à un message que vous lui avez envoyé, la tâche en attente se clôt à la place et renvoie vers l’autre tâche, avec **Annuler**, afin qu’une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y était pas lorsque la tâche est passée en attente, votre Machine le vérifie de la même manière avant de clôturer la tâche. Elle se contente de consulter la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat ne figure pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche réapparaît comme d’habitude, avec « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes apparaissent en premier après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu aucun nouveau message ni aucune action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. Il en va de même pour les tâches importantes, celles que l’attente aggrave, celles que vous avez promises et celles qui contribuent à un objectif, sauf si elles perdent leur raison d’être. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve et la question ne réapparaît plus. Sans réponse pendant une autre semaine, elle se replie dans Revient plus tard et n’est plus comptabilisée sur l’icône de l’application ni dans le récap du matin. L’ouvrir, écrire dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté sans activité et sans tâche ouverte peut générer une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, la ligne l’indique et affiche **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur conservent le même choix. Quand Travail ou Perso est activé, **Tout afficher** permet de revenir à l’ensemble des tâches. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre option : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et le nombre d’éléments qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Touchez-la pour relire le récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou fermé en touchant son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Si aucun récap récent n’est disponible, la ligne indique **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour l’option sélectionnée.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources que votre Machine peut lire et les messages qu’elle peut envoyer changent avec elle. **Annuler** sur la note la déplace à nouveau.

Lorsqu’une tâche nécessite votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et se poursuit. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne la touchez pas. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve le domaine correspondant. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises vont dans les tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est personnelle dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, relève du domaine Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous en choisissez une autre.

Une telle tâche personnelle répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches vous attendent, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer**, **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

Fait marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur un ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. Le bouton indique la durée à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec vos mots. Vous pouvez appuyer sur Entrée pour passer à la suivante pendant la réécriture. Quand le nouveau brouillon est prêt, il réapparaît à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est proposée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** vous permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un récap indique ce qui a été envoyé ou clôturé et ce qui est toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la vérification indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez inactive depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre les vérifications dans Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut : vous verrez ce qui a été lu lors de la dernière vérification et ce qui en est ressorti, avec **Vérifier maintenant**. La ligne indique aussi quand une vérification a lieu, échoue ou prend du retard. Vous pouvez également le demander dans un chat.

LinkedIn, X et Salesflare conservent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche attend un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’en a pas généré, par exemple « En copie uniquement, un collègue répond » ou « Réunion déjà prévue pour jeudi ». Un fil n’indique pas de raison si la vérification n’en a fourni qu’une vague. Touchez un élément pour le lire, avec les messages qui l’entourent.

Les 10 premiers résultats s’affichent. Touchez sous ces résultats pour voir la suite. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Le décompte inclut uniquement les e-mails qui vous sont adressés. Vos réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou un avis de résolution, ne sont jamais lus ni affichés. Les e-mails de facturation, d’essai ou d’invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche sa prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique à qui un message de chat sera envoyé. Pour un groupe, elle l’indique d’abord avec son nom et le nombre de personnes, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal figure sous **Où**. Pour un chat privé, la personne est indiquée.

Lorsqu’une tâche est associée à une conversation de la [Boîte de réception](inbox.md), sa mise en attente met aussi la conversation en attente. Marquer la dernière tâche ouverte comme terminée marque la conversation comme terminée. Rouvrir la tâche ou retirer sa mise en attente rétablit la conversation.

**Demander des modifications** indique ce que vous souhaitez changer : la façon de procéder ou, une fois le brouillon prêt, les éléments à modifier. Si votre texte reste en partie saisi, il sera toujours là à votre retour. **Annuler** l’efface.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le deuxième brouillon ou gardez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est terminée. Sur un ordinateur, l’option apparaît avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et un message propose **Annuler**. Balayez le message ou faites-le glisser avec la souris pour le fermer plus vite. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple répondu dans Gmail ou Slack, ou assisté à une réunion ? Pendant un jour après avoir sélectionné **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, sur les comptes de son domaine Travail ou Perso. Rien n’apparaît sur la tâche. Ces informations font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour procéder autrement, dites-le dans le **Chat** de la tâche. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si la modification n’a pas pu être faite, comme un changement de date d’échéance, votre Machine vous le dit.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une révision](ask-to-review.md).
- **Répéter…** : la tâche [revient selon un rythme défini](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche. Vous pouvez aussi le demander dans son chat, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle réapparaît aussi automatiquement en cas de nouveauté, par exemple un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. La conversation reprend là où elle s’était arrêtée, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant son montant, sa date d’échéance et les modalités de paiement. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur confirmant la réception, la tâche se clôt automatiquement. **Annuler** la rétablit pendant un jour.

Une tâche qui n’a d’intérêt que jusqu’à une heure précise, par exemple une confirmation à fournir avant une réunion, se clôt automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la rétablit pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un apparaisse comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les conversations de groupe, et attend que Slack les ait lus. Si un message ultérieur montre que la tâche est déjà terminée, par exemple parce que la personne a été sollicitée et a accepté, la tâche se clôt automatiquement. **Annuler** la rétablit pendant un jour.

Si une autre personne a écrit dans la même conversation après la création du brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et la raison. **Annuler** la rétablit pendant un jour.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant d’appuyer sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier afin d’être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique la personne concernée, l’organisation s’il y en a une (jamais uniquement parce que quelqu’un y travaille), le projet, Travail ou Perso et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo lorsque le Graph en contient un, et leurs initiales dans les autres cas. Un logo illisible à cette taille, par exemple blanc sur fond transparent ou un nom très large, est remplacé par l’initiale.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît si votre dernier échange avec la personne remonte à longtemps ou est resté sans réponse, et signale les canaux non connectés, comme WhatsApp. Votre Machine indique ce qu’elle ignore au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, **Connecter** à côté permet d’établir la connexion.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre, avec son issue en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine avec le logo du service. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement, avec la zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour vous montrer tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon fait suite à l’intervention d’une personne ailleurs, par exemple une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) est affiché comme une seule conversation, de la plus ancienne à la plus récente : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses qui le suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la vue, le chat ou le fil d’e-mails. **Afficher les messages précédents**, ou le défilement vers le haut, permet d’ajouter les messages plus anciens. Le reste du fil d’e-mails est replié au-dessus et en dessous du message concerné. **Retour à la tâche**, signalé par une flèche de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent sous forme de liens, jamais sous forme de texte brut `<mailto:…>`.

Lisez et faites défiler un e-mail même pendant le chargement de ses images.

Voir [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeur et les grands tableaux.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses de Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses complètes en copie, les adresses en copie cachée ou une adresse de réponse différente. S’il n’y a rien à ajouter, cette section est absente.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou ouvrir l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente » renvoie à votre dernier message à la personne, celui dont vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée au bon endroit selon la personne et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant de créer la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône du calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon un rythme défini. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, de Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Effectuez une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et la date du message.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). × retire un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à eux seuls : votre Machine crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’afficher en grand.
