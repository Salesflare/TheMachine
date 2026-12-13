---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6be41160097731b5
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend une action de votre part, en commençant par ce qui est dû d’ici demain. Chaque tâche porte l’une de ces mentions : **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le valider), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre le précise), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une mention indiquant qu’il s’agit simplement d’un élément à lire, sans action à effectuer (**Fait** permet de le retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont masquées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont masquées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [seront envoyés plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à la question **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Terminé il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui se contente de promettre que le travail sera fait, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche : « Envoyé. Tâche conservée ouverte. » **Ouvrir** vous y mène. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues d’ici demain s’affichent d’abord, suivies des questions de votre Fleet, des suivis d’un tableau, puis du reste. Dans chaque groupe, les plus récentes s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain s’affichent d’abord, puis les autres, de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

Juste après les tâches bientôt dues viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent à la fin. Votre Machine évalue leur importance à partir de ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le fait que l’attente empire la situation ou rende la tâche moins pertinente. Rien à configurer, et aucun coût supplémentaire lié à l’IA.

Quand les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs apparaît avant les autres tâches qui ne sont pas bientôt dues. Elle porte la mention **Contribue à :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant qu’elle est encore ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais marquées en retard. Quand un message confirme que le travail est terminé, la tâche se ferme automatiquement après un jour, avec la possibilité de **Annuler**. Sinon, elle attend que vous la **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec la possibilité de **Annuler**, et la notification est annulée.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme aussi automatiquement. En revanche, une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne la ferme pas.

Quand un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne à l’adresse que vous avez déjà, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une validation ou une réponse, indique **En attente de :** suivi de l’étape concernée. Elle apparaît dans **En attente des autres**, masquée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive. Il en va de même après que vous avez posé une question en retour : la tâche réapparaît le matin avant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Quand une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** indique **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement avec le résultat et la possibilité de **Annuler**. Si rien n’arrive au moment de les relancer, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si tout correspond, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie de l’échange n’est pas terminée, la tâche réapparaît et indique pourquoi.

Quand la réponse attendue figure déjà dans une autre tâche, par exemple une réponse à un message envoyé, la tâche en attente se ferme à la place et renvoie vers l’autre, avec la possibilité de **Annuler**. Ainsi, une seule réponse crée une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure, et qu’il n’y figurait pas au début de l’attente, elle le vérifie de la même façon avant de fermer la tâche. Elle se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles soient prioritaires après quelques jours d’absence. Il n’y a pas de nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, par exemple envoyer un message dans le chat, la modifier ou la mettre en attente. La consulter ne compte pas.

Les tâches urgentes, bientôt dues et dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente risque d’aggraver, de celles pour lesquelles vous avez fait une promesse et de celles qui contribuent à un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque toutes les tâches de Plus anciennes comme non nécessaires après une confirmation, comme le fait **Pas nécessaire** pour chaque tâche, avec la possibilité de **Annuler**. Toute nouveauté sur une tâche la remet dans Pour vous.

Une tâche que personne n’a touchée depuis une semaine pose une fois la question **Toujours utile ?**. **Pas nécessaire** la ferme, avec la possibilité de **Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une semaine de plus, elle passe dans Revient plus tard et cesse d’être comptabilisée sur l’icône de l’application et dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la réactive.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, la ligne l’indique, avec **Vérifier maintenant** juste en dessous.

Les vues **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur conservent le même choix. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la vue complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : dans **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois que vous l’ouvrez ou touchez son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour la vue sélectionnée.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Voir [Tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources que votre Machine peut lire et les services depuis lesquels elle peut envoyer des messages changent aussi. **Annuler** dans la notification permet de la remettre à sa place.

Quand une tâche nécessite votre autre domaine et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et peut continuer. Sinon, l’option **Déplacer vers Travail** s’affiche et rien ne bouge tant que vous ne l’avez pas sélectionnée. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine trouve le domaine auquel elle appartient. En attendant, elle n’est associée ni à Travail ni à Perso, et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Quand elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez indiquée comme Perso est considérée comme personnelle. Les e-mails concernant une autre de vos entreprises alimentent les tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est personnelle dès le départ.

Une tâche professionnelle reçue sur un compte personnel, par exemple un message d’un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) concernant le travail, est professionnelle dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez un autre moyen.

Une tâche personnelle de ce type répond quand même depuis l’adresse professionnelle à laquelle son e-mail est arrivé. Elle n’apparaît jamais dans une Fleet Travail ou dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les traiter une par une, dans l’ordre de la liste, avec le brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec la possibilité d’annuler. Sur un ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le traitement. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** remplace les boutons par un champ de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. La tâche affiche alors **Réécriture…** avec votre texte. Vous pouvez passer à la suivante pendant la réécriture. Quand le nouveau brouillon est prêt, la tâche revient à la fin de la séquence avec la mention **Nouveau brouillon**.

Une tâche qui vous pose une question est aussi incluse : **Répondre** permet de saisir votre réponse. Les tâches encore en préparation sont ajoutées dès qu’elles sont prêtes. À la fin, le nombre d’éléments envoyés ou fermés et de ceux encore en préparation est indiqué.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la vérification suivante, dans l’heure.

La nuit, entre 00:00 et 06:30, les vérifications sont suspendues. Les nouveaux messages sont quand même lus et conservés, puis traités ensemble à 06:30, pour que vos tâches soient prêtes avant le récap du matin. Dans Connexions, les vérifications affichent « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher les vérifications, avec **Détails** qui ouvre Vérifications sous Connexions. S’il y a des tâches ouvertes, l’option se trouve en haut de la liste sur un ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou lorsqu’une vérification a échoué ou a pris du retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent telles quelles. Quand une nouvelle tâche attend un moment plus propice, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche retenue jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, et la nouvelle tâche ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification a donné une raison trop vague. Touchez un élément pour le lire, avec les messages échangés autour.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir le reste. Un chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche l’étape suivante, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Quand une tâche est liée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met aussi la conversation en attente. Marquer comme terminée la dernière tâche ouverte marque la conversation comme terminée. Rouvrir la tâche ou la sortir de l’attente réactive la conversation.

**Demander des modifications** permet de préciser ce qui doit changer : la façon de procéder ou, une fois le brouillon prêt, les changements à y apporter. Si vous laissez votre texte inachevé, il sera toujours là à votre retour. **Annuler** le supprime.

**Marquer comme fait** signifie que la tâche est traitée. Sur un ordinateur, l’option apparaît avec les autres boutons s’il y a assez de place sur une ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche disparaît aussitôt de la liste et un message propose **Annuler**. Faites glisser le message pour le masquer ou faites-le glisser avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez effectué la tâche ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après avoir sélectionné **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre propre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son côté Travail ou Perso. L’association n’apparaît pas dans la tâche. Elle fait partie de votre [export de données](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour la terminer autrement, indiquez-le dans son **Chat**. La réponse précise uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse vous le signale.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en … ». Le titre que vous choisissez est conservé.

**Rouvrir** réactive une tâche fermée. Elle se réactive aussi automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. Elle indique alors quand elle a été réactivée et apparaît parmi les nouvelles tâches. Le chat reprend là où vous l’aviez laissé, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les informations de paiement fournies sur la facture. Ce n’est pas le cas des factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée. Quand un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur qui confirme qu’il a reçu votre règlement, la tâche se ferme automatiquement. **Annuler** permet de la réactiver pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure définie, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la réactiver pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un apparaisse comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la réactiver pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente et affiche : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez à nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Quand un message plus récent modifie le programme, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours pertinente suit le nouveau programme. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat affiche « Mis à jour : » suivi de la raison, et **Annuler** permet de la réactiver pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé tant que vous n’avez pas appuyé sur **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique de qui il s’agit, l’organisation quand la tâche la concerne, et pas simplement parce qu’une personne y travaille, le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo s’il y en a un dans le Graph, et leurs initiales sinon. Si un logo est illisible en petit, par exemple du texte blanc sur fond transparent ou un nom très large, l’initiale s’affiche aussi.

Une ligne discrète indique parfois ce qui n’est pas connu, par exemple « Dernier contact par e-mail il y a 12 jours ; aucune nouvelle depuis ». Elle s’affiche quand le dernier échange avec la personne remonte à longtemps ou est resté sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine vous dit ce qu’elle ne sait pas au lieu de faire des suppositions.

Quand une ligne indique un canal qui n’est pas connecté, l’option Connecter juste à côté permet de le connecter.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique dessous comment elle s’est terminée, par exemple « Terminé : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat s’ouvre comme un chat auquel vous pouvez répondre, avec le champ de saisie, et un e-mail s’affiche dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il sera envoyé. Vous voyez ainsi tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une contribution reçue ailleurs, par exemple d’une suggestion d’un collègue sur Slack, une ligne le précise, comme « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette référence disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui ont suivi. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages concernés par la tâche portent la mention « Cette tâche » et s’ouvrent dans l’aperçu, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, ajoute les messages plus anciens. Le reste du fil d’un e-mail est masqué au-dessus et en dessous. **Retour à la tâche**, indiqué par un chevron de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont masqués derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses apparaissent comme des liens, jamais sous la forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images chargent encore.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez.

Les **Détails** d’un e-mail n’affichent que les informations absentes de son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. S’il n’y a rien à ajouter, aucun détail n’apparaît.

Une réponse dans un fil Slack affiche aussi les messages précédant le début du fil. **Ouvrir dans Slack**, ou dans l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche, que vous pouvez modifier en touchant l’un d’eux, ainsi que votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise : le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie à votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel élément. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, elle est classée là où elle doit être, selon la personne et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant d’ajouter la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les enlève.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit quand elle s’en occupe. Les fichiers peuvent suffire à eux seuls : elle crée la tâche à partir d’un fichier PDF ou texte. Une photo s’affiche en petit : touchez-la pour la voir en grand.
