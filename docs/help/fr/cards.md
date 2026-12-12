---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à recevoir votre accord. Découvrez ce que signifie chaque partie d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b3ea8b4f8d0c03
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement quand quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut de la liste, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû pour demain. Chaque tâche porte l’un de ces statuts : **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le finaliser), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous indique laquelle), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant que vous n’avez qu’à lire, sans rien faire (**Fait** la retire de la liste).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir plus bas).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et ceux qui n’ont pas reçu de réponse à la question **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de leur fin, comme « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, comme « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui se contente de promettre que le travail sera fait, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y mène. La recherche permet de trouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues pour demain apparaissent d’abord, suivies des questions de votre Fleet, des suivis d’un tableau, puis du reste. Au sein de chaque groupe, les plus récentes s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et lorsqu’elle est terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues pour demain apparaissent d’abord, puis le reste, des plus récentes aux plus anciennes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais signalées comme en retard. Quand un message indique que le travail est terminé, la tâche se ferme automatiquement après un jour, avec la possibilité d’**Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail a été fait avant la première notification prévue, la tâche se ferme avec la possibilité d’**Annuler**, et la notification est annulée.

Une tâche que vous avez déjà gérée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme aussi automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Si un message vient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne associée à l’adresse que vous connaissez déjà, jamais auprès de son expéditrice.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape **En attente de :**. Elle se trouve dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez posé une question : la tâche revient le matin qui précède l’échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin une fois l’échéance passée. Elle indique alors qui doit encore répondre.

Quand une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est là. Elle se ferme alors automatiquement avec le résultat et la possibilité d’**Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche revient et son chat propose **Écrivez une courte relance**. Pour modifier les critères de fin, indiquez-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui a été convenu dans son fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ferme la tâche uniquement si tout correspond et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne a ignoré votre approbation ou si votre partie d’un échange n’est pas terminée, la tâche réapparaît et indique pourquoi.

Quand la réponse se trouve déjà sur une autre tâche, par exemple une réponse à la personne, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec la possibilité d’**Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat apparaît sur la page et qu’il n’y figurait pas lorsque la tâche est passée en attente, elle le vérifie de la même manière avant de fermer la tâche. Elle se contente de consulter la page, comme n’importe quelle personne qui la visite, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une fois de plus le lendemain matin. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles apparaissent en premier après quelques jours d’absence. Une nouveauté signifie un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, bientôt dues et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme **Pas nécessaire** le fait individuellement, avec la possibilité d’**Annuler**. Une nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec la possibilité d’**Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une semaine de plus, elle est repliée dans Revient plus tard, et elle n’est plus comptée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet devenu inactif et qui n’a aucune tâche ouverte peut recevoir une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, une ligne l’indique, avec **Vérifier maintenant** juste en dessous.

**Tout**, **Travail** et **Perso** en haut de la barre latérale permettent d’afficher toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur affichent le même choix. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à toutes les tâches. Une alerte concernant votre Machine elle-même, comme un élément qui ne cesse de redémarrer, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou fermé en touchant son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso ou uniquement la catégorie sélectionnée.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les sources qu’elle peut consulter et les moyens d’envoi disponibles sont déplacés avec elle. **Annuler**, dans le message de confirmation, la remet à sa place.

Quand une tâche a besoin de l’autre domaine pour avancer et que tous les messages concernés s’y trouvent, elle y est automatiquement déplacée et le travail reprend. Sinon, **Déplacer vers Travail** s’affiche et rien ne bouge tant que vous ne le touchez pas. Une tâche que vous avez créée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est déterminé. D’ici là, elle n’est classée ni dans Travail ni dans Perso et reste privée.

Une tâche peut toujours consulter les messages dont elle provient. Si elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie privée, par exemple un message de votre famille envoyé à votre adresse professionnelle, est classée dans Perso dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est classé dans Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où elle apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée là où se trouve la conversation, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche classée dans Perso répond quand même depuis l’adresse professionnelle à laquelle son e-mail est arrivé, et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Quand au moins deux tâches sont en attente, **Passer en revue**, dans l’en-tête de Pour vous, les parcourt une par une dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec la possibilité d’Annuler. Sur un ordinateur, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique la durée estimée à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** ouvre une zone de texte à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Elle affiche alors **Réécriture…** avec votre texte. Entrée passe à la suivante pendant la réécriture. Lorsque le nouveau brouillon est prêt, la tâche réapparaît à la fin du parcours avec la mention **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet d’envoyer votre réponse. Les tâches encore en préparation s’ajoutent au parcours dès qu’elles sont prêtes. À la fin, un récap indique le nombre de tâches envoyées ou fermées et celles qui sont encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les infolettres, notifications et reçus sont pris en compte lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Dans Connexions, la section des vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler la page dans l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous soyez absentée pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher avec **Détails**, qui ouvre la section des vérifications dans Connexions. S’il y a des tâches ouvertes, cette option se trouve en haut sur un ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou en cas d’échec ou de retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est mise de côté pour attendre le bon moment, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise de côté jusqu’à demain 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification avec l’icône de la source : l’expéditrice, l’objet ou les premiers mots, ainsi que la tâche associée ou la raison pour laquelle le message n’en nécessitait pas, comme « En copie uniquement, une collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a trouvé qu’une vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir le reste. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Sur Android, une notification concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Quand une tâche est liée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met aussi la conversation en attente. Marquer comme faite la dernière tâche ouverte marque la conversation comme terminée. Rouvrir la tâche ou la retirer de la liste d’attente fait réapparaître la conversation.

**Demander des modifications** indique ce qu’il faut changer : la façon de faire ou, une fois le brouillon prêt, les éléments à modifier dans celui-ci. Si vous commencez à écrire sans terminer, votre texte vous attendra à votre retour. **Annuler** l’efface.

**Marquer comme fait** signifie que le sujet est réglé. Sur un ordinateur, cette option apparaît avec les autres boutons s’il y a assez de place sur la ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche disparaît aussitôt de la liste, avec la possibilité d’**Annuler** dans le message. Faites glisser le message pour le fermer, ou faites-le glisser avec la souris pour le fermer plus tôt. Le changement est conservé.

Vous avez réglé le sujet ailleurs, par exemple en répondant dans Gmail ou Slack, ou lors d’une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé à ces personnes, ou une réunion avec elles à laquelle vous avez participé, sur les comptes Travail ou Perso concernés. Cette information n’apparaît pas sur la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour que la tâche soit faite autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément, comme une échéance, n’a pas pu être modifié, la réponse vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à une collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la réviser](ask-to-review.md).
- **Répéter…** : la tâche [revient selon une fréquence définie](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle peut aussi revenir automatiquement quand quelque chose de nouveau se produit, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est classée parmi les nouvelles. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les modalités de paiement mentionnées sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditrice confirmant la réception de votre paiement, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à donner avant une réunion, se ferme automatiquement une fois cette heure passée. Elle est déplacée dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant d’indiquer qu’un message ou un transfert destiné à quelqu’un est prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les discussions de groupe, puis attend que Slack les ait lus. Si un message ultérieur montre que le sujet est déjà réglé, par exemple que la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un message plus récent modifie les plans, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire est déplacée dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, un court conseil vous présente les principales actions : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Un conseil disparaît définitivement lorsque vous utilisez le bouton correspondant ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend le plus longtemps votre réponse. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (pas uniquement parce qu’une personne y travaille), le projet, Travail ou Perso, ainsi que la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les personnes et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales sinon. Si un logo est illisible à cette taille, par exemple du texte blanc sur fond transparent ou un mot-symbole très large, l’initiale s’affiche aussi.

Une ligne discrète indique parfois ce qui n’est pas connu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît lorsque le dernier échange avec la personne date de longtemps ou reste sans réponse, et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ignore au lieu de faire des suppositions.

Quand la ligne mentionne un canal qui n’est pas connecté, **Connecter** à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine avec le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour que vous voyiez tout de suite s’il s’agit d’une réponse dans Slack ou d’un e-mail.

Si le brouillon tient compte de la contribution de quelqu’un ailleurs, comme la suggestion d’une collègue dans Slack, une ligne le précise, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’affichent dans l’aperçu, le chat et le fil d’e-mails. **Afficher les messages précédents** ou faire défiler vers le haut affiche les messages plus anciens. Dans un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, signalé par un chevron de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Lisez et faites défiler un e-mail pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les éléments absents de son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une adresse de réponse différente. Si rien n’est à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages qui ont précédé l’ouverture du fil. **Ouvrir dans Slack** ou l’application d’origine du message se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste succincte ; le message d’origine se trouve sous **Détails**.

Une tâche indiquant « En attente de » renvoie à votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, sous **+** sur un téléphone ou avec `N`) permet de créer une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée là où elle doit l’être, selon la personne et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date de longtemps.

Fermez la fenêtre avant d’ajouter la tâche : votre texte et vos choix seront conservés la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône du calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon une fréquence définie. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditrice. Chaque résultat indique sa source, son expéditrice et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). × retire un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Il suffit d’ajouter des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en miniature. Touchez-la pour l’agrandir.
