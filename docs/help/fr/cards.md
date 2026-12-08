---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 847134ee9ae0ee93
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement quand quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : tout en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou la résolution d’un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour au maximum. Votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le réaliser), **Vous attend** (elle nécessite d’abord votre décision ou votre réponse ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre le précise), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant que le contenu est à lire, sans action à faire (**Fait** la retire de la liste).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir plus bas).
- **En attente des autres** : les tâches repliées dont la prochaine étape revient à quelqu’un d’autre (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et ceux qui n’ont pas reçu de réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec le moment où elles ont été terminées, comme « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lundi. » Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche par son titre ou par le destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues demain ou avant, puis les questions de votre Fleet, les suivis d’un tableau et enfin les autres tâches. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant apparaissent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore clôturée. **Rouvrir** la remet dans votre liste, et votre Machine en tient compte pour la suite. Ces tâches n’apparaissent jamais comme en retard. Quand cette mention apparaît sur un message, la tâche se clôture automatiquement après un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôture également automatiquement. Une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne clôture pas la tâche.

Quand un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, comme une relecture ou une réponse, indique l’étape **En attente de :**. Elle apparaît dans **En attente des autres**, dans une section repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez posé une question en retour : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Quand une tâche porte sur un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique dans **Terminé quand**. L’envoi de votre partie ne clôture pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se clôture automatiquement avec ce résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier les critères de fin, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle clôture la tâche uniquement si les éléments correspondent, et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne n’a pas attendu votre accord ou si votre partie d’un échange est toujours en cours, la tâche réapparaît et en précise la raison.

Quand la réponse de l’autre personne figure déjà sur une autre tâche, par exemple une réponse à son message, la tâche en attente se clôture à la place et renvoie vers l’autre tâche, avec **Annuler**, afin qu’une seule réponse ne crée qu’une seule tâche.

Quand le résultat doit apparaître sur une page web publique citée dans les messages, comme un article qui vous mentionnera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, et qu’il n’y figurait pas au début de l’attente, la page est vérifiée de la même façon avant la clôture. Votre Machine se contente de lire la page comme n’importe quel visiteur, sans rien envoyer.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le matin suivant l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes soient prioritaires après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a aucun nouveau message sur la tâche et que vous n’avez rien fait dessus, comme envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles dont l’échéance approche et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque toutes les tâches de Plus anciennes comme non nécessaires après une seule confirmation, tout comme **Pas nécessaire** le fait tâche par tâche, avec **Annuler**. Si une tâche reçoit du nouveau, elle revient dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une fois la question : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une autre semaine, la tâche est repliée dans Revient plus tard, et elle n’est plus prise en compte dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet inactif qui ne contient aucune tâche ouverte peut générer une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous en informe. Si une vérification a échoué ou est en retard, une ligne l’indique, avec **Vérifier maintenant** juste en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type donné. Le même filtre s’applique sur votre téléphone et votre ordinateur. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le titre de votre dernier récap du matin ou du soir et les éléments qu’il a comptés, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Appuyez dessus pour relire le récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou appuyez sur son **×**, il reste disponible sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste en cours, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de changer de projet ou de retirer la tâche du projet. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** permet de déplacer une tâche vers votre autre domaine. Les éléments qu’elle peut lire et les messages qu’elle peut envoyer suivent le déplacement. **Annuler** sur la note permet de la remettre à sa place.

Quand une tâche doit passer dans votre autre domaine pour avancer et que tous les messages concernés s’y trouvent, elle s’y déplace et reprend automatiquement. Sinon, elle affiche **Déplacer vers Travail** et rien ne change tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement dès qu’elle trouve sa place. En attendant, elle n’appartient ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Quand elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails liés à une autre de vos entreprises alimentent les tâches de cette entreprise, et une tâche qui concerne votre vie personnelle, comme un message familial envoyé à votre adresse professionnelle, est classée dans Perso dès le départ.

Le travail qui arrive sur un compte personnel, comme un message d’un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est classé dans Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où elle apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche personnelle de ce type répond quand même depuis l’adresse professionnelle qui a reçu son e-mail, et elle n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches attendent votre intervention, **Passer en revue** dans l’en-tête de Pour vous vous les présente une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie ce qui est affiché, `S` met en attente, `→` ignore et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

À la fin, le bilan indique ce qui a été envoyé ou clôturé, et ce qui est encore en préparation.

Les tâches qui vous posent une question ne sont pas incluses : elles attendent votre réponse, pas un appui.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en environ 15 secondes. La vérification a lieu dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, les notifications et les reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis traités ensemble à 06:30 pour que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la vérification indique « Suspendue pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher son état et **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, l’option se trouve en haut sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qui a été trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Quand une nouvelle tâche est reportée à un moment plus adapté, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Appuyez sur la ligne pour voir chaque fil d’e-mails, chat et notification, accompagné de l’icône de sa source : l’auteur, l’objet ou les premiers mots, puis la nouvelle tâche ou la raison pour laquelle rien n’a été nécessaire, comme « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’affiche pas de raison quand la vérification n’a fourni qu’une réponse vague. Appuyez sur un élément pour le lire, ainsi que les messages échangés autour.

Les 10 premiers éléments s’affichent ; appuyez en dessous pour voir le reste. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme votre récap du matin ou une notification de résolution, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet d’indiquer ce qu’il faut changer : la façon de procéder ou, lorsqu’un brouillon est prêt, les modifications à y apporter. Si vous commencez à écrire sans terminer, votre texte vous attendra à votre retour. **Annuler** l’efface.

**Marquer comme fait** indique que la tâche est traitée. Sur ordinateur, l’option apparaît avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou pour une tâche qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser avec la souris pour le fermer plus vite. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos propres e-mails ou messages de chat envoyés aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes Travail ou Perso de la tâche. Cette information n’apparaît pas sur la tâche. Elle est incluse dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour la traiter autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si une modification n’a pas pu être effectuée, par exemple celle de l’échéance, votre Machine le précise.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une relecture](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tient compte pour la suite.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple : « Renomme-la en … ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle réapparaît aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. Elle indique alors quand elle est revenue et est classée comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche qui reprend le montant, la date d’échéance et les informations de paiement indiquées sur la facture. Ce n’est pas le cas des factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée. Lorsqu’un e-mail ultérieur indique que la facture est payée, par exemple quand l’expéditeur confirme avoir reçu votre paiement, la tâche se clôture automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se clôture automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les conversations de groupe, et attend que Slack les ait lues. Si un message ultérieur montre que la tâche est déjà faite, par exemple si quelqu’un a été sollicité et a répondu oui, elle se clôture automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création du brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message change les plans, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche qui reste nécessaire suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et précise pourquoi. **Annuler** la fait réapparaître pendant un jour.

Pour vos premières tâches, un bref conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, le haut de la page Tâches vous souhaite la bienvenue et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique la personne concernée, l’organisation si la tâche en concerne une, mais pas simplement parce que quelqu’un y travaille, le projet, Travail ou Perso, et la date de réception. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, sinon leurs initiales. Un logo illisible en petit, par exemple un logo blanc sur fond transparent ou un long nom stylisé, est également remplacé par une initiale.

Une ligne discrète indique parfois une information manquante, comme « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît quand le dernier échange avec cette personne remonte à longtemps ou reste sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Si un canal non connecté est indiqué, appuyez sur **Connecter** à côté pour ouvrir sa connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche elle-même change. Une tâche terminée conserve son titre et indique en dessous comment elle s’est terminée, par exemple « Fait : Sam a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour lire le fil. Le brouillon affiche le logo du service où il sera envoyé, pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Quand le brouillon reprend une suggestion reçue ailleurs, par exemple celle d’un collègue sur Slack, une ligne l’indique, comme « D’après Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui ont suivi. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application. Le message associé à la tâche porte la mention « Cette tâche » et s’ouvre directement à son emplacement. **Afficher les messages précédents** ajoute les messages plus anciens. Le reste d’un fil d’e-mails apparaît replié au-dessus et au-dessous du message concerné.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail** ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail indiquent uniquement les informations absentes de son en-tête, comme les adresses complètes en copie, les destinataires en copie cachée ou une autre adresse de réponse. S’il n’y a rien à ajouter, cette section est vide.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. Le lien d’une tâche vers son propre message l’ouvre également ici, avec **Ouvrir dans Slack** en bas.

**Détails** affiche le nom, le projet et le domaine de la tâche, que vous pouvez modifier en appuyant dessus, ainsi que votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste compacte ; le message d’origine se trouve sous **Détails**.

Une tâche en attente indique un lien vers votre dernier message à la personne, celui dont vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant d’ajouter la tâche : votre texte et vos choix seront conservés la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les retire.

- **Échéance** : saisissez une date ou une heure, comme « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message que The Machine peut consulter. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour retirer un fichier.

Les fichiers restent associés à la tâche, et The Machine les lit pour s’en occuper. Les fichiers seuls suffisent : The Machine crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Appuyez dessus pour l’afficher en taille réelle.
