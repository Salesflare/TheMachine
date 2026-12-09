---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: bdd24291e4f8b73e
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement lorsque quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de continuer), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant qu’il s’agit simplement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : tâches repliées, sans nouveauté depuis une semaine (voir ci-dessous).
- **En attente des autres** : tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : tâches mises en attente, messages qui [partent plus tard](send-later.md) et tâches sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : vos promesses et celles des autres envers vous. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui ne fait que promettre d’effectuer le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche laissée ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve les tâches par leur titre ou par leur destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues demain ou avant s’affichent en premier, puis les questions de votre Fleet, les relances d’un tableau et le reste. Dans chaque groupe, les plus récentes s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et lorsqu’elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant s’affichent d’abord, puis les autres, des plus récentes aux plus anciennes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine constate que la tâche est terminée, comme « PR #3451 fusionnée », mais qu’elle n’a pas encore été fermée. **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais considérées comme en retard. Lorsqu’un message le confirme, la tâche se ferme automatiquement au bout d’un jour et vous pouvez **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme également automatiquement. Une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est affichée sous sa véritable adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de la personne qui a écrit.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une relecture ou une réponse, indique l’étape **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive. C’est aussi le cas après que vous avez renvoyé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin une fois l’échéance passée. Elle indique toujours qui doit répondre.

Lorsqu’une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement et affiche le résultat avec **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient avec **Écrivez une courte relance** dans son chat. Pour modifier les critères de fin, indiquez-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, par exemple le prix, le texte ou le lien que vous avez envoyé. Elle ne ferme la tâche que si les éléments correspondent, et indique ce qu’elle a vérifié. En cas de différence, si la personne a omis de demander votre accord ou si votre partie de l’échange n’est pas terminée, la tâche revient et précise pourquoi.

Lorsque la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse que vous lui avez envoyée, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, mais pas au moment où la tâche a commencé à attendre, elle le vérifie de la même façon avant de fermer la tâche. Elle se contente de lire la page comme n’importe quel visiteur et n’envoie jamais rien.

Si le résultat ne figure pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le lendemain matin. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans le chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes s’affichent en premier après quelques jours d’absence. Une nouveauté signifie un nouveau message sur la tâche ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires, après une seule confirmation, toutes les tâches de Plus anciennes, comme le fait **Pas nécessaire** pour une tâche à la fois. Vous pouvez **Annuler**. Une nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme. Vous pouvez **Annuler**. **Garder** la conserve et la question ne s’affichera plus. Si vous ne répondez pas pendant une autre semaine, la tâche est repliée dans Revient plus tard. Elle n’est alors plus comptabilisée dans le nombre sur l’icône de l’application ni dans le récap du matin. La consulter, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait revenir.

Une fois par semaine, un projet devenu inactif et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’une catégorie. Le téléphone et l’ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’affichage général. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso : elle apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre affichage : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom du dernier récap du matin ou du soir et les éléments comptabilisés, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Touchez-la pour relire ce récap. Vous pouvez le **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste disponible sur tous vos appareils jusqu’au prochain récap.

Si aucun récap récent n’est disponible, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou seulement pour la catégorie choisie.

Une tâche associée à un projet affiche le nom de celui-ci sous son titre. Touchez-le pour ouvrir le projet. L’option **Projet** sous **Détails** permet de le modifier ou de retirer la tâche du projet. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

L’option **Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources auxquelles elle peut accéder en lecture et en envoi changent avec elle. **Annuler** dans la notification permet de la déplacer à nouveau.

Quand une tâche a besoin de votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est transférée automatiquement et se poursuit. Sinon, l’option **Déplacer vers Travail** s’affiche et rien ne change tant que vous ne la touchez pas. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine sait où elle doit se trouver. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez étiquetée Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un membre de votre famille qui écrit à votre adresse professionnelle, est personnelle dès le départ.

Une tâche professionnelle qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où une tâche s’affiche et avec qui elle est partagée, mais pas où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle à laquelle l’e-mail a été envoyé. Elle n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les parcourir une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie le contenu affiché, `S` le met en attente, `→` passe à la tâche suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

À la fin, le récapitulatif indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

Les tâches qui vous posent une question sont exclues de ce parcours : elles attendent une réponse de votre part, pas un clic.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont ajoutés à la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont en pause : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30. Vos tâches sont ainsi prêtes avant le récap du matin. La section Vérifications sous Connexions indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher son état et **Détails**, qui ouvre les vérifications sous Connexions. Si des tâches sont ouvertes, cette option se trouve en haut sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification ou lorsqu’une vérification a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche est retenue jusqu’à un moment plus opportun, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche retenue jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « Vous étiez seulement en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a donné qu’une vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir les autres. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** vous permet de préciser ce que vous souhaitez changer : la façon de procéder ou, une fois le brouillon prêt, ce qu’il faut modifier dans celui-ci. Si vous commencez à écrire sans terminer, votre texte vous attendra à votre retour. **Annuler** l’efface.

**Marquer comme fait** indique que la tâche est traitée. Sur ordinateur, cette option s’affiche avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche disparaît aussitôt de la liste et une notification vous propose **Annuler**. Balayez la notification ou faites-la glisser hors de l’écran avec la souris pour fermer la tâche plus rapidement. Le changement est conservé.

Vous avez effectué la tâche ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de votre espace Travail ou Perso. Ces informations ne s’affichent pas sur la tâche. Elles sont incluses dans votre [export des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour terminer la tâche autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si votre Machine n’a pas pu modifier un élément, comme une échéance, elle vous le dit.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une relecture](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en … ». Votre titre est conservé.

**Rouvrir** réactive une tâche fermée. Elle revient aussi automatiquement lorsqu’il se passe quelque chose de nouveau, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est triée comme une nouvelle tâche. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les modalités de paiement mentionnées sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur confirme avoir reçu votre paiement, la tâche se ferme automatiquement. Vous pouvez **Annuler** pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». Vous pouvez **Annuler** pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos échanges récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. Vous pouvez **Annuler** pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création du brouillon, **Envoyer** est mis en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent change le programme, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche qui reste d’actualité suit le nouveau programme. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et la raison. Vous pouvez **Annuler** pendant un jour.

Pour vos premières tâches, un bref conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Le conseil disparaît définitivement lorsque vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend depuis le plus longtemps votre réponse. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation lorsqu’elle est pertinente (pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, ainsi que la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales dans le cas contraire. Un logo difficile à lire en petit, par exemple du texte blanc sur fond transparent ou un long nom, est également remplacé par l’initiale.

Une ligne discrète indique parfois les informations manquantes, par exemple « Dernier contact par e-mail il y a 12 jours, rien depuis. » Elle apparaît si votre dernier échange avec cette personne date ou n’a pas reçu de réponse, et signale les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, l’option Connecter à côté permet de le connecter.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre et précise en dessous comment elle s’est terminée, par exemple « Terminée : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique le message dont il provient, avec le logo du service concerné. Touchez-la pour lire le fil de discussion. Le brouillon affiche le logo de sa destination : vous voyez tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte de la contribution d’une personne ailleurs, par exemple une suggestion d’un collègue dans Slack, une ligne le précise, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne au plus récent : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application. Le message associé à la tâche porte la mention « Cette tâche » et s’affiche directement. **Afficher les messages précédents** ajoute les messages plus anciens. Les autres messages du fil d’e-mails sont repliés au-dessus et au-dessous de celui concerné.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, les destinataires en Cci ou une adresse de réponse différente. S’il n’y a rien à ajouter, cette section ne s’affiche pas.

Une réponse dans un fil Slack affiche également les messages envoyés avant le début du fil. Le lien d’une tâche vers le message associé l’ouvre aussi ici, avec **Ouvrir dans Slack** dans son menu **⋮**.

**Détails** indique le nom, le projet et le domaine de la tâche (touchez-en un pour le modifier), votre dernière note et le résultat d’un agent de programmation. Touchez son titre pour ouvrir le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie au dernier message que vous leur avez envoyé, celui dont vous attendez la suite : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche sur n’importe quel sujet. La création n’envoie rien. Si vous ne choisissez pas **Travail** ou **Perso**, la tâche est classée au bon endroit selon les personnes et le sujet concernés. Elle retrouve également l’e-mail auquel elle fait suite, même s’il date.

Si vous fermez le formulaire avant de l’ajouter, le texte saisi et vos choix seront conservés pour la prochaine fois. Les fichiers ne le seront pas. **Supprimer** dans le message permet de les retirer.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône du calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez ajouter uniquement des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’afficher en grand.
