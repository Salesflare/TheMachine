---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2a58ce1b061025be
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver vos tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : tout en haut, la dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les échéances de demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et les boutons **Faire** ou **Envoyer** permettent de passer à l’action), **Vous attend** (une décision ou une réponse de votre part est nécessaire. Si le travail ne peut pas continuer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le récap d’une réunion ou le récap quotidien, une ligne indiquant que vous n’avez qu’à le lire, sans rien à faire (**Fait** permet de le retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après votre envoi, une brève note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet simplement d’effectuer le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche conservée. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou à échéance demain ou avant s’affichent en premier, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, la plus récente apparaît en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance demain ou avant apparaissent en premier, suivies des plus récentes. La barre latérale conserve le même ordre.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs passe avant les autres tâches sans échéance proche. La mention **Contribue à :** et l’objectif apparaissent en dessous.

**Semble fait** signifie que votre Machine a repéré un signe indiquant que le travail est terminé. Tant que la tâche reste ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais considérées comme en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme également automatiquement. Une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne la ferme pas.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche vous le signale clairement : « Ce n’est pas Sam Lee. » L’expéditeur est présenté avec sa propre adresse, jamais avec le nom qu’il a utilisé. Votre Machine vérifie ce type de message auprès de la personne à l’adresse que vous connaissez déjà, jamais auprès de son auteur.

Une tâche qui attend encore quelqu’un d’autre, par exemple une vérification ou une réponse, indique l’étape concernée après **En attente de :**. Elle se trouve dans **En attente des autres**, dans une section repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. Il en va de même après que vous avez posé une question : elle revient le matin précédant son échéance, à la date de l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin une fois l’échéance passée. Elle indique alors la personne dont elle dépend encore.

Lorsqu’une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique après **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si tout correspond et indique ce qu’elle a vérifié. En cas de différence, si votre accord a été ignoré ou si votre partie de l’échange est toujours en attente, la tâche réapparaît et vous en indique la raison.

Lorsque la réponse se trouve déjà dans une autre tâche, par exemple une réponse à votre message, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page web publique mentionnée dans les messages, comme un article qui doit parler de vous, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, alors qu’il n’y était pas lorsque la tâche a commencé à attendre, il est vérifié de la même façon avant la fermeture. Votre Machine se contente de lire la page, comme n’importe quelle personne qui la consulte, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte de nouveau le matin suivant l’échéance. Sinon, la tâche réapparaît comme auparavant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes apparaissent en premier après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu aucun nouveau message ni aucune action de votre part sur la tâche, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles dont l’échéance approche et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une confirmation, comme le fait **Pas nécessaire** pour une tâche, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Si vous ne répondez pas pendant une semaine supplémentaire, la tâche est repliée dans Revient plus tard. Elle n’est alors plus comptée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Lorsque rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, la ligne l’indique et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur utilisent le même filtre. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’ensemble des tâches. Une alerte concernant votre Machine, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : dans **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap. Le bouton **Copier** permet de le coller où vous voulez. Une fois ouvert ou après avoir touché son **×**, il reste disponible sur tous vos appareils jusqu’au prochain récap.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en cours, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet**, dans **Détails**, permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, dans **Détails**, déplace une tâche vers votre autre espace. Les sources qu’elle peut lire et les canaux depuis lesquels elle peut envoyer des messages changent aussi. **Annuler** dans la note permet de la déplacer à nouveau.

Lorsqu’une tâche a besoin de votre autre espace pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge avant que vous ne touchiez le bouton. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement une fois que son espace a été identifié. Jusque-là, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre espace, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte e-mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche qui concerne votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, est considéré comme professionnel dès le départ.

Une tâche que vous avez déplacée ou attribuée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle à laquelle son e-mail est arrivé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque deux tâches ou plus sont en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les traiter une par une, dans l’ordre de la liste. Chaque brouillon s’affiche en entier avec les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

Le bouton Fait marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le processus. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** remplace les boutons par un champ de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec votre texte. Vous pouvez passer à la suivante avec Entrée pendant la réécriture. Lorsque le nouveau brouillon est prêt, il réapparaît à la fin du parcours, avec la mention **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : le bouton **Répondre** vous permet d’y répondre. Les tâches en cours de préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récap indique ce qui a été envoyé ou fermé, ainsi que ce qui est toujours en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès que 40 sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. La page Vérifications, dans Connexions, indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absente depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** consulte toutes les sources sans attendre. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher les vérifications, avec **Détails**, qui ouvre Vérifications dans Connexions. S’il y a des tâches ouvertes, l’option se trouve en haut de la page sur ordinateur. Une courte ligne s’affiche pendant une vérification, ou si l’une d’elles a échoué ou pris du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est mise en attente jusqu’à un meilleur moment, par exemple jusqu’au récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mail, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, puis la nouvelle tâche ou la raison pour laquelle rien n’a été nécessaire, par exemple « Vous étiez en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’a fourni qu’une réponse vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez en dessous pour afficher le reste. Le nombre qui suit un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une seule fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails de The Machine qui vous sont destinés, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Lorsqu’une tâche est associée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met aussi la conversation en attente. Marquer comme terminée la dernière tâche ouverte marque la conversation comme terminée. Rouvrir la tâche ou mettre fin à sa mise en attente réaffiche la conversation.

**Demander des modifications** vous permet d’indiquer ce qui doit changer : la façon de faire ou, une fois le brouillon prêt, ce qu’il faut modifier dedans. Si vous laissez votre texte inachevé, vous le retrouverez à votre retour. **Annuler** le supprime.

**Marquer comme fait** signifie que la tâche est terminée. Sur ordinateur, ce bouton apparaît avec les autres si la place le permet sur une seule ligne. Sur téléphone, il est visible sur une tâche prête sans brouillon ou sur une tâche qui vous pose une question. Dans les autres cas, il se trouve en haut du menu **…**. La tâche est immédiatement retirée de la liste et un message propose **Annuler**. Faites glisser le message pour le fermer, ou faites-le glisser hors de l’écran avec la souris, pour le fermer plus tôt. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat envoyés aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes associés à Travail ou Perso. Cette information n’apparaît pas dans la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour procéder autrement, dites-le dans le **Chat** de la tâche. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse vous le signale.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient selon une certaine fréquence](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom**, dans **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat de la tâche, par exemple : « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** réaffiche une tâche fermée. Elle peut aussi réapparaître automatiquement lorsqu’un nouvel événement survient, par exemple un nouveau message de cette personne, mais pas lorsque vous lui répondez. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Son chat reprend là où vous en étiez, même après plusieurs semaines.

Une facture que vous devez payer vous-même, depuis n’importe quel pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement figurant sur la facture. Les factures réglées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur confirmant la réception, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’a d’importance que jusqu’à une heure donnée, par exemple une confirmation à envoyer avant une réunion, se ferme automatiquement une fois ce délai passé. Elle est déplacée dans **Fait / écarté** avec la mention « Plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les discussions de groupe, et attend que Slack ait fini de les lire. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a accepté, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met à jour ses tâches automatiquement. Une tâche toujours nécessaire suit le nouveau plan. Une tâche qui n’a plus rien à faire est déplacée dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » suivi de la raison, et **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions clés : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Elle disparaît définitivement dès que vous utilisez le bouton correspondant ou appuyez sur ×.

Le premier jour, un message d’accueil apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier afin d’être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (et pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales dans le cas contraire. Un logo difficile à lire à cette taille, comme un logo blanc sur un fond transparent ou un nom affiché en grand, est remplacé par l’initiale.

Une ligne discrète précise parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle apparaît lorsque le dernier échange avec cette personne remonte à longtemps ou reste sans réponse. Elle signale également les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas plutôt que de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, le bouton Connecter à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre, avec la raison de sa clôture en dessous, par exemple « Terminé : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine et affiche le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat que vous pouvez traiter directement, avec son champ de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il sera envoyé, pour que vous voyiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon tient compte d’une contribution reçue ailleurs, par exemple la suggestion d’un collègue dans Slack, une ligne le précise, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages précédant celui auquel la tâche se rapporte et les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent directement dans un chat ou un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, affiche les messages plus anciens. Dans un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, accessible avec une flèche de retour dans le menu **⋮**, ferme la conversation et réaffiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers sur la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent sous forme de liens, jamais comme du texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant le chargement de ses images.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les titres de conversation longs, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte alors la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, l’e-mail s’ouvre dans l’app Gmail si elle est installée.

Les **Détails** d’un e-mail n’affichent que les informations absentes de son en-tête, comme les adresses complètes des destinataires en copie, les destinataires en copie cachée ou une adresse de réponse différente. Rien ne s’affiche s’il n’y a rien à ajouter.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou ouvrir dans l’app d’origine du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet, l’espace (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste concise ; le message d’origine se trouve dans **Détails**.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne, celui dont vous attendez la réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez pas **Travail** ou **Perso**, elle est attribuée au bon espace selon les personnes concernées et le sujet. Elle retrouve aussi l’e-mail auquel elle donne suite, même s’il est ancien.

Fermez le formulaire avant de créer la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les enlève.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures ». Vous pouvez aussi écrire dans votre langue. L’icône du calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon une certaine fréquence. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son auteur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers suffisent à eux seuls : The Machine crée une tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
