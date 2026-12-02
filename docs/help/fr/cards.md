---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 45c17ccf8e8c68d6
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant une journée maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les échéances d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le concrétiser), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne précisant qu’il n’y a rien à faire, seulement à lire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et ceux qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de clôture, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui ne fait que promettre le travail, comme « Je vous l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y mène. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord ce qui est en retard ou à échéance d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, les tâches sont classées de la plus récente à la plus ancienne. Une tâche garde sa place pendant que votre Machine la prépare et quand elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance d’ici demain apparaissent d’abord, puis les autres de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore clôturée. **Rouvrir** la remet dans votre liste, et votre Machine en tire des enseignements. Ces tâches ne sont jamais signalées comme en retard. Quand cette mention apparaît dans un message, la tâche se clôt automatiquement au bout d’une journée, avec **Annuler**. Sinon, elle attend que vous la passiez en **Marquer comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôt elle aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne clôt pas la tâche.

Quand un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne qui possède l’adresse que vous avez déjà, jamais auprès de son auteur.

Une tâche qui attend encore quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape en **En attente de :**. Elle se trouve dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez renvoyé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore intervenir.

Quand une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt alors automatiquement, avec le résultat et **Annuler**. Si rien n’arrive au moment de les relancer, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine vérifie le résultat par rapport à ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne clôt la tâche que si les éléments correspondent, et précise ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre propre partie de l’échange est toujours en attente, la tâche réapparaît et l’indique.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment de les relancer. Si le résultat y figure alors qu’il n’y était pas au début de l’attente, elle le vérifie de la même façon avant de clôturer la tâche. Elle consulte simplement la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le lendemain matin de l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes apparaissent en premier après quelques jours d’absence. Rien de nouveau signifie aucun nouveau message à son sujet et aucune action de votre part, comme un message dans le chat, une modification ou une mise en attente. La consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Tout nouvel élément concernant une tâche la remet dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une seule fois la question **Toujours utile ?** **Pas nécessaire** la clôt, avec **Annuler**. **Garder** la conserve et la question ne réapparaît plus. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et son nombre n’est plus inclus dans l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté sans activité et sans tâche ouverte peut donner lieu à une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se repose et laisse la liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, une ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou une seule catégorie. Votre téléphone et votre ordinateur appliquent le même filtre. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’ensemble. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et son contenu, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Appuyez dessus pour relire ce récap. **Copier** permet de le coller où vous voulez. Une fois ouvert ou après avoir appuyé sur son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en cours, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de changer de projet ou de retirer la tâche du projet. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et depuis lesquels elle peut envoyer des messages sont déplacés avec elle. **Annuler** dans la note permet de la remettre à sa place.

Quand une tâche doit passer dans votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace et continue automatiquement. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est identifié. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte professionnelle que vous avez définie comme Perso compte comme Perso. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est Perso dès le départ.

Le travail qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, est associé à Travail dès le départ.

Une tâche que vous avez déplacée ou placée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche Perso de ce type répond quand même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les traiter une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer**, **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie le contenu affiché, `S` le met en attente, `→` l’ignore et Échap arrête le processus. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

À la fin, le récapitulatif indique ce qui a été envoyé ou clôturé et ce qui est toujours en préparation.

Les tâches qui vous posent une question ne sont pas incluses : elles attendent votre réponse, pas un appui.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Elle vérifie les nouveaux messages dès que 40 messages sont en attente ou qu’un message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la section Vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher les vérifications et **Détails**, qui ouvre Vérifications sous Connexions. S’il y a des tâches ouvertes, cette option se trouve en haut de la page sur ordinateur. Une courte ligne apparaît uniquement pendant une vérification, ou lorsqu’une vérification a échoué ou pris du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche attend un moment plus opportun, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Appuyez sur la ligne pour voir chaque fil d’e-mail, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’en nécessitait pas, par exemple « En copie seulement, une collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a fourni qu’une vague. Appuyez sur un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Appuyez sous ceux-ci pour voir le reste. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché ne s’affiche qu’une seule fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme votre récap du matin ou un avis de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet de préciser ce qu’il faut changer : la façon de procéder ou, une fois le brouillon prêt, les modifications à y apporter. Si vous laissez votre texte inachevé, il vous attendra à votre retour. **Annuler** le supprime.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, cette option apparaît avec les autres boutons quand ils tiennent sur une ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche quitte aussitôt la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus vite. La modification est conservée.

Vous avez effectué la tâche ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant une journée après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes liés à son domaine Travail ou Perso. Cette information n’apparaît pas dans la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour que la tâche soit réalisée autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse le précise.

Sous **…** :

- **Transférer…** : confiez la tâche à une collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient selon une fréquence définie](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Le titre que vous choisissez est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle réapparaît aussi automatiquement en cas de nouvel événement, par exemple un nouveau message de leur part, mais pas après votre propre réponse. La tâche indique alors la date de sa réapparition et est classée parmi les nouvelles. Le chat reprend là où il en était, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les détails de paiement fournis sur la facture. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur confirmant sa réception, la tâche se clôt automatiquement. **Annuler** la fait réapparaître pendant une journée.

Une tâche qui n’est utile que jusqu’à une heure précise, par exemple une confirmation à fournir avant une réunion, se clôt automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant une journée.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur confirme que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, elle se clôt automatiquement. **Annuler** la fait réapparaître pendant une journée.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours nécessaire suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et la raison, et **Annuler** la fait réapparaître pendant une journée.

Lors de vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous indique que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches. Il indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (et pas uniquement parce qu’une personne y travaille), le projet, Travail ou Perso et la date de réception. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Les noms et organisations affichent leur photo ou leur logo si le Graph en possède un, et leurs initiales dans le cas contraire. Si un logo est illisible en petit, par exemple s’il est blanc sur fond transparent ou s’il s’agit d’un long nom stylisé, l’initiale s’affiche aussi.

Parfois, une ligne discrète indique une information manquante, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis. » Elle apparaît si votre dernier échange avec cette personne est ancien ou sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de deviner.

Quand un canal non connecté est mentionné, **Connecter** à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre, avec le résultat en dessous, par exemple « Terminé : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique le message d’origine, avec le logo du service concerné. Appuyez dessus pour lire le fil. Le brouillon affiche le logo de sa destination : vous voyez ainsi immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon s’appuie sur la contribution de quelqu’un d’autre, par exemple une suggestion d’une collègue dans Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application. Le message associé à la tâche porte la mention « Cette tâche » et s’affiche directement. **Afficher les messages précédents** ajoute les messages plus anciens. Dans un e-mail, le reste du fil est replié au-dessus et au-dessous du message.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail** ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, les destinataires Bcc ou une autre adresse de réponse. S’il n’y a rien à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. Le lien de la tâche vers son propre message l’ouvre également ici, avec **Ouvrir dans Slack** en bas.

**Détails** affiche le nom, le projet et le domaine de la tâche (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste compacte ; le message d’origine se trouve sous **Détails**.

Une tâche « En attente de » renvoie à votre dernier message destiné à la personne concernée, celui dont vous attendez la suite : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est placée dans le domaine qui lui correspond, selon la personne concernée et le sujet. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date d’il y a longtemps.

Fermez le formulaire avant de l’ajouter pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les supprime.

- **Échéance** : saisissez une date ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans la langue de votre choix. L’icône du calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon une fréquence définie. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son auteur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers seuls suffisent : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Appuyez dessus pour l’afficher en taille réelle.
