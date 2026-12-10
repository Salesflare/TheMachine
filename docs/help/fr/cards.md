---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à recevoir votre validation. Découvrez les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 759b7f8b1a211129
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, vous trouverez une dernière étape que vous avez confirmée, comme un formulaire ou un problème, et qui a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (une décision ou une réponse est nécessaire avant de continuer ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine est en train de s’en occuper) ou, pour un briefing de réunion ou le récap quotidien, une ligne précisant qu’il s’agit seulement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape dépend de quelqu’un d’autre sont repliées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partiront plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : vos promesses et celles des autres. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées sont marquées **Semble fait**.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui promet simplement de faire le travail, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche : « Envoyé. Tâche conservée. » **Ouvrir** vous y mène. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues demain ou avant arrivent en premier, puis les questions de votre Fleet, les suivis d’un tableau et enfin le reste. Au sein de chaque groupe, les plus récentes s’affichent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant arrivent en premier, puis le reste, des plus récentes aux plus anciennes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore fermée. **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais en retard. Quand un message l’indique, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous choisissiez **Marquer comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme également automatiquement. Une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne ferme pas la tâche.

Si un message vient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa véritable adresse, jamais sous le nom utilisé dans le message. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une révision ou une réponse, indique l’étape **En attente de :**. Elle reste dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. C’est aussi le cas après que vous avez posé une question : la tâche revient le matin avant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique alors qui doit encore répondre.

Quand une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est arrivé. Elle se ferme alors automatiquement et affiche le résultat avec **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît dans son chat avec **Écrivez une courte relance**. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien envoyé. Elle ne la ferme que si les éléments concordent, et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne a ignoré votre accord ou si votre propre partie d’un échange est toujours en cours, la tâche réapparaît et indique pourquoi.

Quand la réponse figure déjà dans une autre tâche, par exemple une réponse que vous attendiez, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une seule réponse correspond à une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît et qu’il n’y figurait pas au début de l’attente, votre Machine le vérifie de la même manière avant de fermer la tâche. Elle consulte seulement la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le matin suivant. Sinon, la tâche réapparaît comme d’habitude, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**. Ainsi, les nouvelles tâches apparaissent en premier après quelques jours d’absence. Une nouveauté désigne un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. La simple consultation ne compte pas.

Les tâches urgentes, bientôt dues et celles dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une seule confirmation. **Pas nécessaire** fait la même chose une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche sur laquelle personne n’a agi depuis une semaine pose une fois la question **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une autre semaine, elle est repliée dans Revient plus tard. Le nombre affiché sur l’icône de l’application et dans le récap du matin ne la prend alors plus en compte. Si vous l’ouvrez, envoyez un message dans son chat, la modifiez, la mettez en attente ou recevez un nouveau message, elle réapparaît.

Une fois par semaine, un projet devenu inactif et sans tâche ouverte peut donner lieu à une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et la liste reste vide. Pendant une vérification, elle se réveille et vous en informe. Si une vérification a échoué ou a pris du retard, la ligne l’indique et propose **Vérifier maintenant**.

Les filtres **Tout**, **Travail** et **Perso**, en haut de la barre latérale, affichent toutes les tâches ou seulement celles d’un type donné. Votre téléphone et votre ordinateur utilisent le même filtre. Quand Travail ou Perso est activé, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptait, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou touchez son **×**, il reste affiché sur tous vos appareils jusqu’au récap suivant.

Si aucun récap récent n’est disponible, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste ouvert, pour Travail et Perso ou seulement pour le filtre actif.

Une tâche associée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les sources qu’elle peut lire et les messages qu’elle peut envoyer changent aussi. **Annuler**, dans la note, permet de la remettre à son emplacement précédent.

Quand une tâche doit passer à votre autre domaine et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et se poursuit. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge avant que vous ne le touchiez. Une tâche ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que votre Machine sait où elle doit se trouver. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso compte comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Les tâches professionnelles qui arrivent sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, sont associées à Travail dès le départ.

Une tâche que vous avez vous-même déplacée ou classée reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, mais pas où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle qui a reçu l’e-mail. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, les parcourt une par une dans l’ordre de la liste. Chaque brouillon apparaît en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

Fait marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur un ordinateur, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le parcours. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche un champ à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec votre texte. Vous pouvez passer à la suivante pendant la réécriture en appuyant sur Entrée. Quand le nouveau brouillon est prêt, la tâche réapparaît à la fin du parcours, marquée **Nouveau brouillon**.

Une tâche qui vous pose une question est également incluse : **Répondre** permet de saisir votre réponse. Les tâches en cours de préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un décompte indique ce qui a été envoyé ou fermé, ainsi que ce qui est toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en environ 15 secondes. Elle vérifie les messages reçus dès qu’il y en a 40 ou dès que le plus ancien message d’une personne a attendu 15 minutes. Les newsletters, notifications et reçus sont inclus dans la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30. Vos tâches sont ainsi prêtes avant le récap du matin. Dans Connexions, la rubrique Vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher avec **Détails**, qui ouvre les vérifications dans Connexions. Si des tâches sont ouvertes, cette ligne apparaît en haut sur ordinateur. Elle ne s’affiche que pendant une vérification ou si une vérification a échoué ou pris du retard. Vous pouvez aussi poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche doit attendre le bon moment, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots du message, ainsi que la nouvelle tâche ou la raison pour laquelle aucune tâche n’a été créée. Par exemple : « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’a fourni qu’une raison vague. Touchez un élément pour le lire avec les messages précédents et suivants.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir les autres. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos réponses sont lues pour fournir du contexte et repérer des promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche la prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet de préciser ce qu’il faut changer : la façon de procéder ou, si un brouillon est prêt, ce qu’il faut modifier dans celui-ci. Si vous commencez à saisir du texte sans l’envoyer, il est conservé pour votre prochaine visite. **Annuler** l’efface.

**Marquer comme fait** indique que la tâche est traitée. Sur ordinateur, cette option apparaît avec les autres boutons s’ils tiennent sur une seule ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et un message propose **Annuler**. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus vite. La modification est conservée.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat envoyés à ses destinataires, ou une réunion à laquelle vous avez participé avec eux, sur les comptes liés à Travail ou Perso. Cela ne s’affiche pas dans la tâche. Ces informations figurent dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit faite autrement, indiquez-le dans son **Chat**. La réponse mentionne uniquement ce qui a changé, comme une mise en attente et sa durée. Si un changement n’a pas pu être effectué, comme celui d’une échéance, votre Machine vous le dit.

Dans le menu **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez une révision](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom**, sous **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple : « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et apparaît comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche avec le montant, la date d’échéance et les modalités de paiement indiquées sur la facture. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne sont pas concernées. Lorsqu’un e-mail ultérieur indique que la facture a été payée, par exemple si l’expéditeur confirme avoir reçu votre paiement, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos discussions récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Quand un nouveau message modifie le plan, par exemple si une fête se déroule dans un autre lieu ou si une réservation est annulée, The Machine met elle-même à jour ses tâches. Une tâche qui reste utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, un bref conseil vous présente les principales actions : **Demander des modifications** et **Pas nécessaire**. Il précise aussi que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message en haut de Tâches vous souhaite la bienvenue et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (et pas seulement parce qu’une personne y travaille), le projet, Travail ou Perso, ainsi que la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les personnes et les organisations sont accompagnées de leur photo ou de leur logo si le Graph en possède un, sinon de leurs initiales. Si un logo est difficile à lire à cette taille, par exemple s’il est blanc sur fond transparent ou s’il s’agit d’un long nom, les initiales s’affichent aussi.

Parfois, une ligne discrète indique ce qui est inconnu, par exemple « Dernier contact par e-mail il y a 12 jours, aucun échange depuis ». Elle apparaît si le dernier échange date ou est resté sans réponse, et signale les canaux non connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de deviner.

Si un canal non connecté est mentionné, **Connecter** à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si l’action à effectuer change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam a signé mardi ».

Une ligne discrète au-dessus du brouillon indique le message d’origine et affiche le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec un champ de saisie, ou un e-mail présenté dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour vous permettre de voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon fait suite à la contribution d’une personne dans un autre outil, comme une suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) apparaît comme une seule conversation, du plus ancien au plus récent : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses suivantes. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans un aperçu, dans un chat ou un fil d’e-mails. **Afficher les messages précédents**, ou faites défiler vers le haut, pour afficher les anciens messages. Le reste d’un fil d’e-mails est replié au-dessus et en dessous du message concerné. **Retour à la tâche**, dans le menu **⋮**, ferme le message et affiche la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les éléments absents de son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. Si aucun détail n’est à ajouter, rien ne s’affiche.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou l’application d’origine du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste compacte ; le message d’origine se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, elle est classée au bon endroit en fonction des personnes et du sujet. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant de créer la tâche, le texte et vos choix seront conservés pour la prochaine fois, mais pas les fichiers. **Supprimer**, dans le message, les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des raccourcis et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Faites une recherche par texte ou expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez même joindre uniquement des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de vignette. Touchez-la pour l’afficher en taille réelle.
