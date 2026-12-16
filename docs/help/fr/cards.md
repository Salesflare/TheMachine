---
title: Tâches
area: cards
summary: Une tâche par chose qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 89216e783d12a640
---
Votre Machine lit tout ce qui est nouveau et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support gérée par votre équipe ou une proposition que personne n’a demandée ne figurent généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le signalement d’un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant un jour maximum. Votre téléphone en est aussi informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de continuer), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un compte rendu de réunion ou le récap quotidien, une ligne indiquant qu’il s’agit simplement d’une lecture, sans action à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont repliées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont repliées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de leur fin, par exemple « Fait il y a 5 min ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note sur un choix fait par votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes habituelles n’ont pas de note. Elle utilise les sources propres au domaine de la tâche et exclut les sources qui sont privées.

Après votre envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui se contente de promettre le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche laissée ouverte. » **Ouvrir** vous y conduit. La recherche trouve une tâche à partir de son titre ou de son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues demain ou avant, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et quand elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Juste après les tâches bientôt dues viennent celles qui comptent le plus. Celles qui perdent leur raison d’être apparaissent en dernier. Votre Machine évalue cela à partir de ce qu’elle sait déjà : l’importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux apparaît avant les autres tâches qui ne sont pas bientôt dues, avec **Aide :** et le nom de l’objectif en dessous.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant qu’elle est encore ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais affichées comme en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme faite**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un simple émoji ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne la ferme pas.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une vérification ou une réponse, indique **En attente de :** suivi de l’étape concernée. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

C’est aussi le cas après que vous avez posé une question en retour : la tâche réapparaît le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est passée. Elle indique qui doit encore répondre, et son bouton est **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de la source de la tâche pour rédiger votre propre relance. Une fois celle-ci envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si c’est vous qui deviez répondre, la tâche peut passer à **Fait** lorsque votre réponse règle la situation. Une réponse qui se contente de promettre le travail laisse la tâche ouverte.

Quand une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique dans **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est disponible. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment où il faut relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans la conversation, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent, et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne a ignoré votre accord ou si votre partie de l’échange est encore en attente, la tâche réapparaît et indique pourquoi.

Lorsque la réponse de l’autre personne figure déjà sur une autre tâche, par exemple une réponse qui lui est adressée, la tâche en attente se ferme à la place et renvoie vers cette autre tâche, avec **Annuler**, afin qu’une seule réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît alors qu’il n’y figurait pas au début de l’attente, elle le vérifie de la même façon avant de fermer la tâche. Elle se contente de lire la page, comme le ferait n’importe quel visiteur, et n’envoie jamais rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le lendemain matin de l’échéance. Sinon, la tâche réapparaît comme précédemment, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les tâches récentes apparaissent en premier après quelques jours d’absence. Une nouveauté correspond à un nouveau message dans la tâche ou à une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, bientôt dues ou dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec l’attente, de celles que vous avez promises et de celles qui font avancer un objectif, sauf si elles perdent leur raison d’être. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Une nouveauté dans l’une d’elles la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne s’affiche plus. Sans réponse pendant une autre semaine, elle est repliée dans Revient plus tard et son nombre n’est plus pris en compte sur l’icône de l’application ni dans le récap du matin. L’ouverture de la tâche, un message dans le chat, une modification, une mise en attente ou un nouveau message la fait réapparaître.

Une fois par semaine, un projet inactif qui n’a aucune tâche ouverte peut recevoir une tâche indiquant une prochaine étape précise, trois par semaine au maximum. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et la liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, sa ligne l’indique, avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type. Votre téléphone et votre ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’affichage complet. Une alerte concernant votre Machine, par exemple un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre affichage : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et son contenu, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire le récap, avec **Copier** pour le coller où vous voulez. Une fois que vous l’avez ouvert ou que vous avez touché son **×**, il reste sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent en même temps, comme le récap, les étapes de configuration, une étape importante, une offre ou les tâches Tout juste fait, ils sont regroupés dans une ligne qui les nomme, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** accompagné de leur nombre pour les afficher tous, y compris ceux dont le nom n’est pas visible. Trois éléments ou moins restent affichés individuellement. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

En l’absence de récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en cours, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le retirer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources qu’elle peut lire et les destinataires auxquels elle peut écrire changent aussi. **Annuler** sur la note permet de la remettre à son emplacement précédent.

Quand une tâche nécessite votre autre domaine pour avancer et que les messages dont elle provient s’y trouvent tous, elle y est déplacée automatiquement et continue. Sinon, **Déplacer vers Travail** s’affiche et rien ne bouge avant que vous le touchiez. Une tâche que vous avez ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès qu’elle trouve sa place. D’ici là, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso compte comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise, tandis qu’une tâche qui concerne votre vie personnelle, par exemple un membre de votre famille qui écrit à votre adresse professionnelle, est personnelle dès le départ.

Le travail qui vous arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) liée au travail, est associé à Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, mais jamais où la réponse est envoyée : elle est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé et n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Lorsque deux tâches ou plus sont en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les parcourir une par une, dans l’ordre de la liste, avec leur brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton indique son raccourci clavier. Le bouton indique le temps que cela prend à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions, et Entrée passe à la suite pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche réapparaît à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le compte indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en 15 secondes environ. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou qu’un message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus à la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont en pause : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30 afin que vos tâches soient prêtes avant le résumé du matin. Sous Connexions, la ligne des vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans un chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher, avec **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut : vous verrez ce que la dernière vérification a lu et son résultat, avec **Vérifier maintenant**. Cette section indique aussi quand une vérification est en cours, a échoué ou a pris du retard. Vous pouvez également poser la question dans le chat.

LinkedIn, X et Salesflare conservent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà dans votre liste restent telles quelles. Lorsqu’une nouvelle tâche attend un meilleur moment, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle rien n’était nécessaire, par exemple « En copie uniquement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison lorsque la vérification n’a donné qu’une explication vague. Touchez un élément pour le lire avec le contexte de la conversation.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir le reste. Le chiffre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails envoyés par The Machine, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails de facturation, concernant votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche sa prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre une tâche en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où le message de chat sera envoyé. Pour un groupe, elle indique d’abord son nom et sa taille, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Un fil Slack dans un canal affiche le canal sous **Où**. Un chat privé affiche la personne.

Quand une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque aussi la conversation comme terminée. Rouvrir la tâche réaffiche la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** vous indique ce qu’il faut modifier : la manière de faire ou, une fois le brouillon prêt, les changements à y apporter. Si vous laissez le texte inachevé, vous le retrouverez à votre retour. **Annuler** le supprime.

Après **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. Vos instructions apparaissent sous **J’applique vos modifications…**, à l’endroit où vous les avez saisies. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une courte explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou gardez le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que c’est réglé. Sur un ordinateur, cette option apparaît avec les autres boutons lorsqu’ils tiennent sur une ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Balayez le message ou faites-le glisser avec la souris pour le fermer plus tôt. Le changement est conservé.

Vous l’avez fait ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, sur les comptes de votre côté Travail ou Perso. Ces éléments ne s’affichent pas dans la tâche. Ils font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour la terminer autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si elle n’a pas pu modifier quelque chose, comme une échéance, elle vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient selon un rythme défini](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Le titre choisi est conservé.

**Rouvrir** réaffiche une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche qui indique le montant, l’échéance et les coordonnées de paiement fournies. Les factures réglées automatiquement, par prélèvement ou avec une carte enregistrée, ne créent pas de tâche. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur confirmant la réception, la tâche se ferme automatiquement. **Annuler** la réaffiche pendant un jour.

Une tâche qui n’a d’intérêt que jusqu’à une heure donnée, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois ce moment passé. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la réaffiche pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Si un message ultérieur indique que la tâche est déjà terminée, par exemple parce qu’une demande a été faite et acceptée, la tâche se ferme automatiquement. **Annuler** la réaffiche pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message modifie les plans, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met ses tâches à jour automatiquement. Une tâche qui reste pertinente suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et la raison. **Annuler** la réaffiche pendant un jour.

Lors de vos premières tâches, un court conseil présente les actions essentielles : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue s’affiche en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation si la tâche en concerne une (et pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Un nom ou une organisation affiche sa photo ou son logo si le Graph en a un, sinon ses initiales. Un logo difficile à lire à cette taille, par exemple du texte blanc sur fond transparent ou un nom écrit sur une longue ligne, est remplacé par l’initiale.

Parfois, une ligne discrète indique ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail ; aucun échange depuis ». Elle apparaît quand votre dernier échange avec la personne remonte à longtemps ou n’a pas reçu de réponse. Elle indique aussi les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, **Connecter** à côté ouvre la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique dessous comment elle s’est terminée, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message d’origine et affiche le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec le champ de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service où il sera envoyé, pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Quand le brouillon tient compte d’informations fournies ailleurs, par exemple d’une suggestion d’un collègue dans Slack, une ligne le signale, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Une conversation (Slack, WhatsApp, Telegram, Intercom…) s’affiche en un seul fil, de la plus ancienne à la plus récente : les messages qui précèdent celui concerné par la tâche et les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages s’affichent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la vue, qu’il s’agisse d’un chat ou d’un fil d’e-mails. **Afficher les messages précédents**, ou le défilement vers le haut, permet d’ajouter les messages plus anciens. Le reste du fil d’e-mails est replié au-dessus et en dessous du message. **Retour à la tâche**, indiqué par une flèche de retour dans le menu **⋮**, ferme le message et réaffiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers sur la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire un e-mail et le faire défiler pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour savoir comment afficher les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en copie, les adresses en copie cachée ou une autre adresse de réponse. S’il n’y a rien à ajouter, rien ne s’affiche.

Une réponse dans un fil Slack affiche aussi les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou dans l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet, le domaine (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Touchez le titre pour ouvrir le chat. Une tâche terminée reste concise ; le message d’origine se trouve sous **Détails**.

Une tâche « En attente de » renvoie au dernier message que vous leur avez envoyé, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet d’ajouter une tâche pour n’importe quoi. La créer n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée selon ce qu’elle concerne et les personnes impliquées. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il date de longtemps.

Fermez le formulaire avant d’ajouter la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message permet de les supprimer.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône du calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon un rythme défini. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, Slack, Teams, WhatsApp, Telegram ou de tout autre message disponible dans The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur un téléphone, l’icône de l’appareil photo permet de prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Il suffit des fichiers : elle peut créer la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
