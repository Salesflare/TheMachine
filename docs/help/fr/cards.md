---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez ce que signifie chaque partie d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 22988daf81ab94ec
---
Votre Machine lit chaque nouveauté et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

## Où trouver vos tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû au plus tard demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord votre décision ou une réponse ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un résumé de réunion ou le récap quotidien, une ligne précise qu’il n’y a rien à faire, seulement à lire (**Fait** permet de la fermer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont regroupées ici (voir plus bas).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont regroupées ici (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Après votre envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche laissée ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues au plus tard demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues au plus tard demain apparaissent d’abord, puis les autres de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

**Semble fait** signifie que votre Machine estime que la tâche est terminée, par exemple « PR #3451 fusionnée », mais qu’elle n’est pas encore fermée. **Rouvrir** la remet dans votre liste, et votre Machine en tire des enseignements. Ces tâches ne sont jamais signalées comme en retard. Quand un message l’indique, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Une tâche que vous avez déjà traitée vous-même, par exemple en répondant dans Gmail ou Slack, se ferme aussi automatiquement. Une réponse qui annonce une pièce jointe alors qu’il n’y en a pas ne ferme pas la tâche.

Quand un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une vérification ou une réponse, indique l’étape après **En attente de :**. Elle apparaît dans **En attente des autres**, dans un groupe replié au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître. Il en va de même après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si l’échéance est passée. Elle indique alors qui doit encore répondre.

Quand une tâche porte sur un résultat qu’une autre personne doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de les relancer, la tâche réapparaît avec **Écrivez une courte relance** dans son chat. Pour changer ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne ferme la tâche que si tout correspond, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre propre partie de l’échange n’est pas terminée, la tâche réapparaît et l’explique.

Quand la réponse attendue figure déjà sur une autre tâche, par exemple une réponse à votre message, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Quand le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article qui doit vous citer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y figurait pas au début de l’attente, elle le vérifie de la même façon avant de fermer la tâche. Elle ne fait que lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le matin suivant l’échéance. Sinon, la tâche réapparaît comme d’habitude, avec la mention « Vérifiée » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes apparaissent en premier après quelques jours d’absence. Une nouveauté désigne un nouveau message concernant la tâche ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. La consulter ne compte pas.

Les tâches urgentes, bientôt dues ou dont l’envoi est en cours restent dans Pour vous. **Tout écarter** marque toutes les tâches de Plus anciennes comme non nécessaires après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et elle ne vous le demandera plus. Sans réponse pendant une autre semaine, elle est regroupée dans Revient plus tard, et elle n’est plus comptée sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut donner lieu à une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, une ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur utilisent le même filtre. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’affichage complet. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans arrêt, n’est ni Travail ni Perso : elle apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La rangée en haut de la liste indique le titre de votre dernier récap du matin ou du soir et ce qu’il a comptabilisé, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou après avoir touché son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

En l’absence de récap récent, la rangée affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou seulement pour le filtre choisi.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de changer de projet ou de retirer la tâche du projet. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et envoyer changent aussi. **Annuler** dans la note permet de la déplacer à nouveau.

Quand une tâche a besoin de votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et le travail continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne touchez pas ce bouton. Une tâche que vous avez créée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est déterminé. D’ici là, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un membre de votre famille qui écrit à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) liée au travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où la réponse est envoyée : elle est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail est arrivé, et elle n’apparaît jamais dans un Fleet Travail ou dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, permet de les traiter une par une dans l’ordre de la liste. Chaque brouillon s’affiche en entier, avec **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur un ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le processus. L’en-tête indique le temps nécessaire à votre rythme, par exemple « environ 2 min ».

**Demander des modifications** affiche une zone de texte à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec votre texte. Vous pouvez passer à la suivante avec Entrée pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin du parcours, avec la mention **Nouveau brouillon**.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** envoie votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récapitulatif indique ce qui a été envoyé ou fermé et ce qui est toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la vérification suivante, dans l’heure.

La nuit, entre 00:00 et 06:30, les vérifications sont en pause : les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30. Vos tâches sont ainsi prêtes avant le récap du matin. Dans Connexions, la ligne des vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre les vérifications dans Connexions. Si des tâches sont ouvertes, le bouton se trouve en haut de la liste sur ordinateur. Une courte ligne s’affiche à cet endroit uniquement pendant une vérification ou si l’une d’elles a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare conservent leur propre rythme.

## Dernière vérification

Après une vérification ayant lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent en attente comme avant. Si une nouvelle tâche attend un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise de côté jusqu’à demain 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification, accompagné de l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Aucun motif ne s’affiche si la vérification n’en a fourni qu’un de vague. Touchez un élément pour le lire, avec son contexte.

Les 10 premiers résultats s’affichent. Touchez sous ces résultats pour voir le reste. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou une notification de correctif, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche indique la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

**Demander des modifications** permet de préciser ce qu’il faut changer : la manière de faire ou, une fois le brouillon prêt, les modifications à y apporter. Si vous laissez votre texte inachevé, il sera toujours là à votre retour. **Annuler** le supprime.

**Marquer comme fait** signifie que la tâche est traitée. Sur ordinateur, le bouton apparaît avec les autres quand ils tiennent sur une seule ligne. Sur téléphone, il est directement visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut de **…**. La tâche disparaît immédiatement de la liste, avec **Annuler** dans le message. Faites disparaître le message d’un balayage ou faites-le glisser hors de l’écran avec la souris pour le fermer plus vite. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : vos e-mails ou messages de chat envoyés aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes liés à son domaine Travail ou Perso. Cette information ne s’affiche pas dans la tâche. Elle fait partie de votre [exportation des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour la faire d’une autre façon, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme une mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, elle vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalle régulier](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom**, sous **Détails**, pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple : « Renomme-la en … ». Le titre que vous choisissez est conservé.

**Rouvrir** rétablit une tâche fermée. Elle réapparaît aussi automatiquement en cas de nouveauté, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors qu’elle est réapparue et est classée comme nouvelle. Le chat reprend là où vous en étiez, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les modalités de paiement figurant sur la facture. Les factures payées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Quand un e-mail ultérieur indique qu’elle a été payée, par exemple si l’expéditeur confirme la réception de votre paiement, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois ce délai passé. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos discussions récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur montre que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche qui reste utile suit le nouveau plan. Si elle ne nécessite plus aucune action, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » avec la raison, et **Annuler** permet de la rétablir pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Elle disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne dessous indique qui est concerné, l’organisation s’il y en a une (pas uniquement parce que la personne y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Un nom et une organisation affichent leur photo ou leur logo si le Graph en possède un, sinon leurs initiales. Un logo illisible en petit, par exemple blanc sur fond transparent ou sous forme de mot-symbole horizontal, est remplacé par une initiale.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis. » Elle s’affiche si votre dernier échange avec cette personne remonte à longtemps ou est resté sans réponse. Elle peut aussi indiquer les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine vous dit ce qu’elle ne sait pas au lieu de deviner.

Quand la ligne indique un canal non connecté, touchez **Connecter** à côté pour ouvrir la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service correspondant. Touchez-la pour ouvrir cette conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre en tant que tel et permet d’y répondre dans la zone de saisie ; un e-mail s’ouvre dans son fil, avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour voir tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une suggestion formulée ailleurs par quelqu’un, comme un collègue sur Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. La ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui qui concerne la tâche, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent directement dans le chat ou le fil d’e-mails. **Afficher les messages précédents**, ou faites défiler vers le haut, pour afficher des messages plus anciens. Dans un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, accompagné d’une flèche de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre directement sur le message concerné. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont regroupés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail auquel il est arrivé. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail n’affichent que les informations absentes de son en-tête, comme les adresses Cc complètes, Cci ou une adresse de réponse différente. Si aucune information ne s’ajoute, cette section est vide.

Une réponse dans un fil Slack affiche également les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne concernée, celui dont vous attendez la réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, elle est classée au bon endroit selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date de longtemps.

Si vous fermez la fenêtre avant d’ajouter la tâche, votre texte et vos choix seront conservés pour la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalle régulier. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Faites une recherche par texte ou par expéditeur. Chaque résultat indique son origine, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour retirer un fichier.

Les fichiers restent associés à la tâche, et The Machine les lit pendant qu’elle s’en occupe. Il suffit des fichiers : elle peut remplir la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
