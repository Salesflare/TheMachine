---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Comprendre les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6c862ce72a8fddad
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : tout en haut, la dernière étape que vous avez confirmée, comme un formulaire envoyé ou un problème résolu, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour au maximum, et votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû pour demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous indique laquelle), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indique qu’il suffit de lire, sans rien faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches qui n’ont rien de nouveau depuis une semaine sont repliées en dessous.
- **En attente des autres** : les tâches dont la prochaine étape dépend de quelqu’un d’autre sont repliées en dessous.
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous permet d’y accéder. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues pour demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et quand elle est terminée : seule son indication change. Dans les autres groupes ouverts, les tâches en retard ou dues pour demain apparaissent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que c’est terminé, par exemple « PR #3451 fusionnée », mais que la tâche n’est pas encore clôturée. **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais affichées comme en retard. Quand un message l’indique, la tâche se clôture automatiquement après un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôture aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne clôture pas la tâche.

Quand un message vient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » Elle affiche la personne sous sa véritable adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne qui possède l’adresse que vous connaissez déjà, jamais auprès de son expéditeur.

Une tâche qui attend encore quelqu’un d’autre, par exemple pour une relecture ou une réponse, indique l’étape sous **En attente de**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. Même chose après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Quand une tâche porte sur un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne clôture pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôture alors automatiquement et indique le résultat, avec **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat avec ce qui avait été convenu dans la conversation, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la clôture que si tout correspond, et précise ce qu’elle a vérifié. Si quelque chose diffère, si la personne n’a pas attendu votre accord ou si votre propre partie d’un échange est toujours en cours, la tâche réapparaît et indique pourquoi.

Quand la réponse de l’autre personne se trouve déjà dans une autre tâche, par exemple une réponse à son intention, la tâche en attente se clôture à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Quand le résultat doit apparaître sur une page web publique mentionnée dans les messages, par exemple un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y était pas au début de l’attente, votre Machine le vérifie de la même façon avant de clôturer la tâche. Elle ne fait que consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le lendemain matin. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour faire passer les nouvelles en premier après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu ni nouveau message ni action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Une nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve et la question ne revient plus. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et son nombre sur l’icône de l’application ainsi que dans le récap du matin cesse d’être comptabilisé. Si vous l’ouvrez, envoyez un message dans son chat, la modifiez ou la mettez en attente, ou si un nouveau message arrive, elle réapparaît.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut donner lieu à une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, sa ligne l’indique et affiche **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur utilisent le même filtre. Quand Travail ou Perso est sélectionné, **Tout afficher** rétablit la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et le nombre d’éléments comptabilisés, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois que vous l’ouvrez ou touchez son **×**, il reste accessible sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en cours, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de retirer la tâche du projet. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche dans votre autre domaine. Les sources qu’elle peut lire et les endroits où elle peut envoyer des messages changent avec elle. **Annuler** dans la notification la remet à sa place.

Quand une tâche a besoin de votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne touchez pas ce bouton. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve où elle doit se trouver. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages venant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : la réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle qui a reçu l’e-mail, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches attendent, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon en entier, et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie ce qui est affiché, `S` met en attente, `→` ignore et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

À la fin, le récap indique ce qui a été envoyé ou clôturé, et ce qui est toujours en préparation.

Les tâches qui vous posent une question n’en font pas partie : elles attendent votre réponse, pas un clic.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus dans la prochaine vérification, dans l’heure qui suit.

La nuit, entre 00:00 et 06:30, les vérifications sont en pause : les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. La section Vérifications, sous Connexions, indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent comme d’habitude jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** lance immédiatement la vérification de toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, cette option se trouve tout en haut sur ordinateur. Une courte ligne s’affiche pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qui a été trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Quand une nouvelle tâche est gardée pour un moment plus opportun, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil de discussion, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison quand la vérification n’en a donné qu’une vague. Touchez un élément pour le lire, avec les messages autour.

Les 10 premiers éléments s’affichent. Touchez le bouton en dessous pour voir le reste. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android pour un message déjà affiché n’apparaît qu’une fois. La ligne reste visible 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche indique la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet de préciser ce qu’il faut changer : la façon de procéder ou, une fois le brouillon prêt, les éléments à modifier dans celui-ci. Si vous commencez à écrire sans terminer, votre texte sera toujours là à votre retour. **Annuler** le supprime.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, le bouton se trouve avec les autres quand ils tiennent sur une ligne. Sur téléphone, il est directement visible pour une tâche prête sans brouillon ou pour une tâche qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte aussitôt la liste, avec **Annuler** dans le message. Faites glisser le message pour le fermer ou, avec une souris, faites-le glisser hors de l’écran. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir utilisé **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre propre e-mail ou message de chat envoyé à ses destinataires, ou une réunion avec eux à laquelle vous avez participé, sur les comptes associés à son côté Travail ou Perso. Rien ne s’affiche dans la tâche. Ces informations font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour terminer la tâche autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si votre Machine n’a pas pu modifier quelque chose, comme une échéance, elle vous le dit.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la relire](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** rétablit une tâche clôturée. Elle réapparaît aussi automatiquement quand quelque chose de nouveau se produit, par exemple si la personne vous envoie un nouveau message, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement indiquées sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Quand un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur indique l’avoir reçu, la tâche se clôture automatiquement. **Annuler** la rétablit pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à obtenir avant une réunion, se clôture automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la rétablit pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un apparaisse comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se clôture automatiquement. **Annuler** la rétablit pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Quand un message plus récent change le plan, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et la raison. **Annuler** la rétablit pendant un jour.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Elle disparaît définitivement dès que vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de la page Tâches et indique qui attend votre réponse depuis le plus longtemps. Le brouillon de cette réponse est préparé en premier, pour être prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (pas uniquement parce que quelqu’un y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans Graph.

Les noms et les organisations affichent leur photo ou leur logo quand Graph en a un, et leurs initiales dans le cas contraire. Si un logo est difficile à lire à cette taille, par exemple du texte blanc sur un fond transparent ou un mot-symbole large, l’initiale apparaît aussi.

Parfois, une ligne discrète indique ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, aucun échange depuis ». Elle apparaît quand le dernier échange avec cette personne est ancien ou sans réponse, et signale les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Quand un canal non connecté est mentionné, le bouton Connecter à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée garde son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique le message dont il provient, avec le logo du service correspondant. Touchez-la pour lire le fil. Le brouillon affiche le logo de sa destination, pour que vous voyiez tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Quand le brouillon tient compte des suggestions d’une personne dans un autre endroit, par exemple celles d’un collègue dans Slack, une ligne l’indique, par exemple « Inspiré par Sam dans #ops ». Touchez-la pour lire le message. Cette indication disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui dont parle la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application. Le message concerné par la tâche porte la mention « Cette tâche » et s’ouvre directement. **Afficher les messages précédents** ajoute les messages plus anciens. Un e-mail affiche le reste du fil, replié au-dessus et en dessous.

Un message s’ouvre de la même façon depuis la recherche, Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses Cc complètes, le champ Cci ou une adresse de réponse différente. Si rien n’est à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. Le lien d’une tâche vers son propre message ouvre aussi ce message ici, avec **Ouvrir dans Slack** dans son menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Le titre de la tâche ouvre le chat. Une tâche terminée reste compacte ; le message d’origine se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quoi. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche va au bon endroit selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant d’ajouter la tâche, votre texte et vos choix seront conservés à la prochaine ouverture, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, de Slack, Teams, WhatsApp, Telegram ou de tout autre message que The Machine peut lire. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa provenance, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit quand elle s’en occupe. Les fichiers peuvent suffire : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
