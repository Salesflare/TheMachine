---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ea848f450ed53e2d
---
Votre Machine lit tout ce qui est nouveau et ne crée une tâche que si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où se trouvent les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le concrétiser), **Vous attend** (elle nécessite d’abord votre décision ou une réponse ; quand le travail ne peut pas continuer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne précise qu’il suffit de lire, sans rien avoir à faire (**Fait** permet de la supprimer).
- **Plus anciennes** : tâches repliées qui n’ont rien de nouveau depuis une semaine (voir plus bas).
- **En attente des autres** : tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir plus bas).
- **Revient plus tard** : tâches mises en attente, messages qui [partiront plus tard](send-later.md) et tâches restées sans réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après un envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche toujours ouverte. » **Ouvrir** permet d’y accéder. La recherche retrouve une tâche par son titre ou par son destinataire, même dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou dues d’ici demain apparaissent d’abord, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son état change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain apparaissent d’abord, puis les autres par ordre de date, des plus récentes aux plus anciennes. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine voit que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore close. **Rouvrir** la remet dans votre liste, et votre Machine en tire des enseignements. Ces tâches ne sont jamais marquées en retard. Si un message l’indique, la tâche se clôt automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se clôt aussi automatiquement. Une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne clôt pas la tâche.

Si un message vient d’une adresse qui ressemble à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui dépend encore de quelqu’un d’autre, comme une validation ou une réponse, indique l’étape **En attente de :**. Elle se trouve dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. Il en va de même après une question que vous avez renvoyée : la tâche revient le matin précédant son échéance, le jour même à l’échéance si celle-ci est prévue plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Quand une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’affiche sous **Terminé quand**. Envoyer votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se clôt alors automatiquement, avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour modifier ce qui est considéré comme terminé, indiquez-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat avec ce qui a été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la clôt que si les éléments correspondent, et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne a passé outre votre accord ou si votre partie de l’échange n’est pas encore terminée, la tâche réapparaît et l’explique.

Si le résultat doit apparaître sur une page web publique mentionnée dans les messages, comme un article où votre nom sera cité, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, elle le vérifie de la même façon avant de clôturer la tâche. Elle consulte simplement la page comme n’importe quel visiteur, sans rien envoyer.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte de nouveau la page le lendemain matin de l’échéance. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes s’affichent en premier après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu aucun nouveau message ni aucune action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, bientôt dues ou dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes, après une confirmation. **Pas nécessaire** permet de le faire une par une, avec **Annuler**. Si quelque chose de nouveau se produit sur une tâche, elle revient dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôt, avec **Annuler**. **Garder** la conserve, et elle ne vous le demandera plus. Si vous ne répondez pas pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et elle n’est plus comptabilisée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. Ouvrir la tâche, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut recevoir une tâche avec une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine fait une pause et la liste reste vide. Pendant une vérification, elle se réveille et vous en informe. Si une vérification a échoué ou est en retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur conservent le même choix. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et le nombre d’éléments qu’il contenait, par exemple **Récap d’hier soir** · 12 terminés, 3 en cours. Appuyez dessus pour relire le récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou après avoir appuyé sur son **×**, il reste disponible sur tous vos appareils jusqu’au prochain récap.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour la catégorie sélectionnée.

Une tâche liée à un projet affiche son nom sous son titre. Appuyez dessus pour ouvrir le projet. L’option **Projet** dans **Détails** permet de le modifier ou de retirer la tâche du projet. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

L’option **Domaine** dans **Détails** déplace une tâche vers votre autre domaine. Les sources qu’elle peut consulter et les services depuis lesquels elle peut envoyer des messages changent avec elle. **Annuler** dans la note permet de la déplacer à nouveau.

Quand une tâche doit passer dans votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est transférée automatiquement et le travail reprend. Sinon, l’option **Déplacer vers Travail** apparaît et rien ne change tant que vous n’appuyez pas dessus. Une tâche ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est déterminé. En attendant, elle n’est ni Travail ni Perso et reste privée.

Une tâche peut toujours consulter les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée comme Perso est considérée comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où la tâche s’affiche et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond quand même depuis l’adresse professionnelle qui a reçu l’e-mail, et n’apparaît jamais dans un Fleet ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les traiter une par une, dans l’ordre de la liste, avec chaque brouillon en entier et les options **Envoyer**, **Faire**, **Demander des modifications**, **Mettre en attente** et **Ignorer**. Sur ordinateur, Entrée envoie le contenu affiché, `S` le met en attente, `→` l’ignore et Échap arrête le traitement. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

À la fin, le récapitulatif indique ce qui a été envoyé ou clôturé, ainsi que ce qui est encore en préparation.

Une tâche qui vous pose une question n’est incluse dans aucun des deux groupes : elle attend votre réponse, pas un appui.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités à la prochaine vérification, dans l’heure.

La nuit, entre 00:00 et 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Dans les Connexions, les vérifications affichent « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre les vérifications dans les Connexions. Si des tâches sont ouvertes, cette option se trouve en haut de la liste sur ordinateur. Une courte ligne s’affiche uniquement pendant une vérification, ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare conservent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent telles quelles. Si une nouvelle tâche attend un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Appuyez sur la ligne pour voir chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots du message, ainsi que la nouvelle tâche ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « Vous étiez en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a donné qu’une vague. Appuyez sur un élément pour le lire, avec les messages échangés autour.

Les 10 premiers éléments s’affichent. Appuyez en dessous pour voir les suivants. Le nombre affiché après un nom, comme (3), correspond au nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme votre récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme les autres.

## Les boutons

Une tâche affiche l’étape suivante, par exemple **Faire** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet d’indiquer ce qu’il faut changer : la manière de faire ou, une fois le brouillon prêt, les éléments à modifier. Si vous commencez à écrire sans finir, votre texte vous attendra à votre retour. **Annuler** le supprime.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, cette option se trouve avec les autres boutons quand ils tiennent sur une seule ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou pour une tâche qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte aussitôt la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser avec la souris pour la fermer plus vite. Le changement est conservé.

Pour la traiter autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse le précise.

Dans **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez éventuellement préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** dans **Détails** pour le modifier, ou demandez-le dans le chat, par exemple « Renomme-la en… ». Le titre que vous choisissez est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle revient également automatiquement si quelque chose de nouveau se produit, comme un nouveau message de la personne, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les modalités de paiement précisées sur la facture. Ce n’est pas le cas des factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée. Lorsqu’un e-mail ultérieur indique que la facture est payée, par exemple si l’expéditeur confirme avoir reçu votre paiement, la tâche se clôt automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’a d’utilité que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se clôt automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « Plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos discussions récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur montre que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se clôt automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec les options **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Quand un message plus récent modifie les plans, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met à jour ses tâches elle-même. Une tâche qui reste nécessaire suit les nouveaux plans. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et explique pourquoi. **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les principales actions : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. L’astuce disparaît définitivement quand vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message d’accueil s’affiche en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation lorsqu’il y en a une (pas simplement parce qu’une personne y travaille), le projet, la catégorie Travail ou Perso et la date de réception. Appuyez sur un nom pour ouvrir la page de cette personne dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en a un, et leurs initiales dans le cas contraire. Un logo difficile à lire à cette taille, par exemple un logo blanc sur fond transparent ou un mot-symbole large, est également remplacé par une initiale.

Parfois, une ligne discrète indique ce qui n’est pas connu, par exemple « Dernier contact par e-mail il y a 12 jours, rien depuis ». Elle s’affiche si le dernier échange avec cette personne est ancien ou sans réponse, et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Si un canal non connecté est mentionné, l’option Connecter à côté permet de le connecter.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée garde son titre, avec une indication sur sa fin en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour lire le fil. Le brouillon affiche le logo du service auquel il sera envoyé, pour vous permettre de voir tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une contribution reçue ailleurs, comme la suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Appuyez dessus pour lire le message. Il disparaît quand une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche sous la forme d’une seule conversation, du plus ancien au plus récent : les messages précédant celui concerné par la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages s’affichent à droite, comme dans l’application. Le message concerné par la tâche porte la mention « Cette tâche » et s’ouvre dans la conversation. **Afficher les messages précédents** ajoute les messages plus anciens. Le reste du fil d’un e-mail est replié au-dessus et en dessous du message concerné.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail** ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, l’e-mail s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. Si rien n’est à ajouter, cette section ne s’affiche pas.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. Le lien d’une tâche vers son propre message l’ouvre également ici, avec **Ouvrir dans Slack** en bas.

**Détails** affiche le nom, le projet, le domaine (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Appuyez sur le titre pour ouvrir le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve dans **Détails**.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne et celui que vous attendez : « E-mail à Pat · mar. »

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. La créer n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, elle est classée dans le domaine qui lui correspond, selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail faisant l’objet du suivi, même s’il date d’un certain temps.

Si vous fermez la tâche avant de l’ajouter, le texte et les choix saisis seront conservés pour la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les supprime.

- **Échéance** : saisissez une date ou une heure, comme « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône du calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez un texte ou un expéditeur. Chaque résultat indique sa source, son auteur et la date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les consulte lorsqu’elle s’en occupe. Vous pouvez ajouter des fichiers seuls : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit : appuyez dessus pour la voir en taille réelle.
