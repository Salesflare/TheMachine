---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4eb23ffe514ff9be
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou la résolution d’un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour au maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le finaliser), **Vous attend** (une décision ou une réponse de votre part est d’abord nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre le précise), **En préparation…** (votre Machine s’en occupe) ou, pour le compte rendu d’une réunion ou le récap quotidien, une ligne indiquant qu’il suffit de lire, sans rien faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont regroupées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont regroupées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Revient plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je vous l’envoie d’ici mardi », ne ferme pas la tâche : « Envoyé. Tâche maintenue ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve les tâches par leur titre ou par leur destinataire, y compris dans Revient plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues d’ici demain s’affichent d’abord, suivies des questions de votre Fleet, des suivis d’un tableau, puis du reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain s’affichent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore fermée. **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais signalées comme étant en retard. Lorsqu’un message indique qu’une tâche est terminée, elle se ferme automatiquement au bout d’un jour. Vous pouvez alors appuyer sur **Annuler**. Sinon, elle attend que vous appuyiez sur **Marquer comme fait**.

Une tâche que vous avez déjà réglée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme aussi automatiquement. En revanche, une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne la ferme pas.

Quand un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, pour une vérification ou une réponse par exemple, indique l’étape **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas lorsque vous avez posé une question en retour : la tâche revient le matin avant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin une fois l’échéance passée. Elle indique alors la personne qui doit encore répondre.

Si une tâche concerne un résultat qui doit être fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement et affiche le résultat, avec **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent et indique ce qu’elle a vérifié. En cas de différence, si la personne a ignoré votre validation ou si votre partie d’un échange n’est pas terminée, la tâche réapparaît et explique pourquoi.

Si la réponse de la personne se trouve déjà dans une autre tâche, par exemple une réponse que vous attendez, la tâche en attente se ferme à sa place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, alors qu’il n’y était pas lorsque la tâche est passée en attente, elle le vérifie de la même manière avant de fermer la tâche. Elle ne fait que consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le lendemain matin de l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérification effectuée » ou « Impossible d’ouvrir », ainsi que la page dans le chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes s’affichent en premier après quelques jours d’absence. Une nouveauté désigne un nouveau message sur la tâche ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une seule confirmation, comme le fait **Pas nécessaire** pour chaque tâche individuellement. Vous pouvez annuler avec **Annuler**. Toute nouveauté sur une tâche la fait réapparaître dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une fois la question **Toujours utile ?**. **Pas nécessaire** la ferme, avec **Annuler** pour revenir en arrière. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche en cours peut générer une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso**, en haut de la barre latérale, permettent d’afficher toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur utilisent le même choix. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il compte, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Appuyez dessus pour relire le récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou que vous appuyez sur son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet**, sous **Détails**, permet de modifier le projet ou de retirer la tâche du projet. Consultez [Tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, permet de déplacer une tâche vers votre autre domaine. Les sources que votre Machine peut consulter et les endroits où elle peut envoyer des messages sont déplacés avec elle. **Annuler** dans la note permet de la déplacer à nouveau.

Quand une tâche a besoin de votre autre domaine pour avancer et que tous les messages concernés en proviennent, elle y est déplacée automatiquement et reprend. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche que vous avez créée sans choisir Travail ou Perso est automatiquement affectée au domaine qui lui convient. En attendant, elle n’est associée à aucun des deux et reste privée.

Une tâche peut toujours consulter les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez classée comme Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message d’un membre de votre famille reçu sur votre adresse professionnelle, est personnelle dès le départ.

Le travail qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, est associé à Travail dès le départ.

Une tâche que vous avez déplacée ou attribuée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où la tâche s’affiche et avec qui elle est partagée, jamais où elle répond : la réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond quand même depuis l’adresse professionnelle à laquelle l’e-mail a été envoyé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, permet de les parcourir une par une, dans l’ordre de la liste. Le brouillon complet s’affiche, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante. Vous pouvez annuler avec Annuler. Sur ordinateur, Entrée envoie le contenu affiché, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

À la fin, un récapitulatif indique le nombre de tâches envoyées ou fermées, et celles qui sont toujours en préparation.

Les tâches qui vous posent une question sont exclues : elles attendent une réponse de votre part, pas un appui.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. La section Vérifications, sous Connexions, affiche « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absente depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher son statut et **Détails**, qui ouvre Vérifications sous Connexions. S’il y a des tâches ouvertes, l’option se trouve en haut sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou pris du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent en attente. Lorsqu’une nouvelle tâche est reportée à un moment plus opportun, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Appuyez sur la ligne pour voir chaque fil d’e-mails, chat et notification, accompagné de l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’en a pas créé, par exemple « En copie seulement, une collègue répond » ou « Réunion déjà prévue jeudi ». Si la vérification n’a trouvé qu’une raison vague, aucun motif n’est affiché pour le fil. Appuyez sur un élément pour le lire et voir le contexte de la conversation.

Les 10 premiers éléments s’affichent. Appuyez sous la liste pour voir les autres. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet de préciser ce qu’il faut changer : la façon de faire ou, quand un brouillon est prêt, ce qu’il faut modifier dans celui-ci. Si vous laissez votre demande inachevée, vous la retrouverez en revenant. **Annuler** la supprime.

**Marquer comme fait** signifie que la tâche est réglée. Sur ordinateur, le bouton se trouve avec les autres s’ils tiennent sur une ligne. Sur téléphone, il est visible pour une tâche prête sans brouillon ou une tâche qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte aussitôt la liste et un message propose **Annuler**. Faites glisser le message pour le fermer ou, avec la souris, déplacez-le hors de l’écran pour le fermer plus tôt. La modification est conservée.

Vous avez effectué la tâche ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir appuyé sur **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes Travail ou Perso correspondants. Cette information ne s’affiche pas dans la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour terminer la tâche autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, comme la mise en attente et sa durée. Si un changement n’a pas été possible, par exemple pour une échéance, la réponse vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à une collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une vérification](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalle régulier](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez aussi indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tient compte.

Appuyez sur le titre ou sur **Nom**, sous **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple : « Renomme-la en… ». Votre titre reste inchangé.

**Rouvrir** fait réapparaître une tâche fermée. Elle peut aussi revenir automatiquement lorsqu’un nouvel événement se produit, par exemple un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et reprend sa place parmi les nouvelles. La conversation reprend là où elle s’était arrêtée, même après plusieurs semaines.

Une facture que vous devez encore régler vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les informations de paiement indiquées sur la facture. Les factures réglées automatiquement, par prélèvement ou avec une carte enregistrée par exemple, ne deviennent pas des tâches. Si un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’a d’intérêt que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message reçu ensuite montre que la tâche est déjà terminée, par exemple si la demande a été faite et acceptée, elle se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message, avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message change les plans, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même à jour les tâches concernées. Une tâche toujours utile suit les nouveaux plans. Si elle ne nécessite plus aucune action, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** permet de la rétablir pendant un jour.

Pour vos premières tâches, un conseil rapide présente les actions clés : **Demander des modifications** et **Pas nécessaire**, et rappelle que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique la personne concernée, l’organisation si la tâche concerne une organisation (pas simplement parce que la personne y travaille), le projet, Travail ou Perso et la date de réception. Appuyez sur un nom pour ouvrir la page correspondante dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en possède un, sinon leurs initiales. Si un logo est illisible à cette taille, par exemple du texte blanc sur fond transparent ou un mot-symbole très large, l’initiale s’affiche aussi.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, aucun échange depuis ». Elle apparaît si le dernier échange avec la personne est ancien ou sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Quand un canal non connecté est indiqué, appuyez sur Connecter à côté pour ouvrir cette connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre et indique en dessous comment elle s’est terminée, par exemple « Terminée : Sam a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement dans le champ de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de la destination pour vous permettre de voir tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon reprend les indications d’une personne données ailleurs, par exemple la suggestion d’une collègue dans Slack, une ligne le précise, par exemple « Basé sur le message de Sam dans #ops ». Appuyez dessus pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une conversation, de la plus ancienne à la plus récente : les messages qui précèdent celui concerné par la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans l’aperçu, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents**, ou le fait de faire défiler vers le haut, ajoute les messages plus anciens. Le reste du fil d’un e-mail est replié au-dessus et en dessous. **Retour à la tâche**, dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses sont affichés comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, en Cci ou une autre adresse de réponse. S’il n’y a rien à ajouter, aucune information n’est affichée.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou dans l’application correspondante, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet, le domaine (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste concise : le message d’origine se trouve sous **Détails**.

Une tâche en attente indique un lien vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est placée au bon endroit selon la personne et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez la fenêtre avant d’ajouter la tâche, votre texte et vos choix seront là à votre retour, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, comme « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue également. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalle régulier. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez ajouter uniquement des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de vignette. Appuyez dessus pour l’agrandir.
