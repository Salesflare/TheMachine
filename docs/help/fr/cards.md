---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Voici ce que signifie chaque partie d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: af1e90e7d0662fb7
---
Votre Machine lit chaque nouveauté et crée une tâche uniquement si quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support pris en charge par votre équipe ou une proposition que personne n’a sollicitée n’apparaît généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme l’envoi d’un formulaire ou la résolution d’un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant un jour au maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les échéances d’aujourd’hui ou de demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le briefing d’une réunion ou le récap quotidien, une ligne indiquant qu’il s’agit simplement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches qui n’ont rien de nouveau depuis une semaine sont repliées ici, plus bas.
- **En attente des autres** : les tâches dont la prochaine étape incombe à quelqu’un d’autre sont repliées ici, plus bas.
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : vos engagements et ceux que d’autres personnes ont pris envers vous. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure à laquelle elles l’ont été, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée comporte parfois une courte note expliquant un choix de votre Machine, par exemple pourquoi elle a retenu un autre horaire. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes habituelles n’ont pas de note. Votre Machine utilise les sources liées au domaine de la tâche et exclut celles qui sont privées.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lundi. » Une réponse qui se contente de promettre que le travail sera fait, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y conduit. La recherche permet de retrouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord ce qui est en retard ou à échéance aujourd’hui ou demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à échéance aujourd’hui ou demain s’affichent d’abord, puis les autres de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

Après les tâches dont l’échéance approche, viennent celles qui comptent le plus. Celles qui perdent leur raison d’être apparaissent à la fin. Votre Machine évalue leur importance à partir de ce qu’elle sait déjà : leur importance, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le risque qu’une attente les aggrave ou les rende moins pertinentes. Aucun réglage ni coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux apparaît avant les autres tâches sans échéance proche, avec la mention **Aide :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et aide votre Machine à apprendre. Ces tâches ne sont jamais indiquées comme en retard. Lorsqu’un message montre que le travail est terminé, la tâche se clôt automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se clôt avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se clôt automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la clôturer.

Lorsqu’un message provient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est désignée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape concernée sous **En attente de :**. Elle se trouve dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

C’est également le cas lorsque vous avez posé une question en retour : la tâche revient le matin avant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique toujours qui doit répondre, et propose le bouton **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de la source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si vous deviez répondre, la tâche peut passer à **Fait** une fois la réponse envoyée. Une réponse qui se contente de promettre que le travail sera fait laisse la tâche ouverte.

Lorsqu’une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** indique **Terminé quand**. L’envoi de votre partie ne clôt pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se clôt automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de les relancer, elle revient avec **Rédiger une relance**. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de clôturer la tâche, votre Machine compare le résultat à ce qui a été convenu dans la conversation, comme le prix, le texte ou le lien envoyé. Elle ne la clôt que si tout correspond, et indique ce qu’elle a vérifié. Si un élément diffère, si votre accord n’a pas été demandé ou si votre propre partie d’un échange n’est pas terminée, la tâche réapparaît et l’indique.

Lorsque leur réponse figure déjà dans une autre tâche, par exemple une réponse qui leur est destinée, la tâche en attente se clôt à sa place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où vous serez cité, votre Machine consulte cette page au moment de relancer la personne. Si le résultat s’y trouve et qu’il n’y figurait pas au début de l’attente, votre Machine le vérifie de la même façon avant de clôturer la tâche. Elle ne fait que lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche revient comme auparavant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles soient prioritaires après quelques jours d’absence. Une nouveauté désigne un nouveau message dans la tâche ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, proches de leur échéance ou dont l’envoi est en cours restent dans Pour vous. Il en va de même pour les tâches importantes, celles que l’attente aggrave, celles pour lesquelles vous avez fait une promesse et celles qui contribuent à un objectif, sauf si elles perdent leur raison d’être. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une confirmation, tout comme **Pas nécessaire** le fait une par une, avec **Annuler**. Toute nouveauté dans une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la clôture, avec **Annuler**. **Garder** la conserve, et elle ne vous le demande plus. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard et n’est plus comptabilisée sur l’icône de l’app ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Lorsque rien ne nécessite votre intervention, votre Machine se met en veille et la liste reste vide. Pendant les vérifications, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, une ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’un type donné. Votre téléphone et votre ordinateur affichent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à toutes les tâches. Une alerte concernant votre Machine elle-même, par exemple un élément qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou fermé en touchant son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent en haut de la liste, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés sur une ligne qui les nomme, en commençant par celui qui nécessite le plus votre intervention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec le nombre d’éléments pour tous les afficher, y compris ceux dont le nom n’apparaît pas. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

Sans récap récent, la liste affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste ouvert, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le supprimer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les éléments qu’elle peut lire et envoyer sont déplacés avec elle. **Annuler** sur la note la remet à sa place initiale.

Lorsqu’une tâche doit passer dans votre autre domaine et que tous les messages concernés s’y trouvent, elle s’y déplace automatiquement et continue. Sinon, elle propose **Déplacer vers Travail**, et rien ne bouge tant que vous ne touchez pas ce bouton. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement une fois que votre Machine a déterminé où elle doit aller. D’ici là, elle n’est associée ni à Travail ni à Perso, et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez désignée comme Perso compte comme Perso. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche liée à votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est considérée comme Perso dès le départ.

Le travail qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est considéré comme Travail dès le départ.

Une tâche que vous avez déplacée ou associée manuellement à un domaine y reste toujours. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, mais jamais où la réponse est envoyée : elle est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche Perso de ce type répond toujours depuis l’adresse professionnelle à laquelle l’e-mail a été envoyé, et n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

S’il y a au moins deux tâches en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les parcourir une par une, dans l’ordre de la liste, avec leur brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire clôturent la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton indique son raccourci clavier. Le bouton indique la durée estimée à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. La tâche affiche ensuite **Réécriture…** avec vos indications. Appuyez sur Entrée pour continuer pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est proposée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question apparaît aussi dans le parcours : **Répondre** permet de répondre. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le nombre d’éléments envoyés ou clôturés s’affiche, ainsi que ceux encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent sous environ 15 secondes. Elle vérifie les messages reçus dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont ajoutés à la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, les vérifications indiquent « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher ses **Détails**, qui ouvrent les vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut : vous verrez le contenu lu lors de la dernière vérification et le résultat, avec **Vérifier maintenant**. Cet emplacement indique aussi quand une vérification est prévue, a échoué ou est en retard. Vous pouvez également poser la question dans le chat.

LinkedIn, X et Salesflare ont leur propre rythme.

## Dernière vérification

Après une vérification ayant lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est mise de côté jusqu’à un moment plus opportun, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise de côté jusqu’à demain 08:30 ».

Touchez la ligne pour consulter chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle aucun suivi n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison lorsque la vérification n’a fourni qu’une raison vague. Touchez un élément pour le lire avec le contexte de la conversation.

Les 10 premiers éléments s’affichent. Touchez la ligne en dessous pour voir les autres. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour fournir du contexte et repérer les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou une notification de résolution, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre une tâche en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où le message de chat sera envoyé. Pour un groupe, elle l’indique d’abord avec son nom et le nombre de membres, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le nom du canal apparaît sous **Où**. Pour un chat privé, le nom de la personne s’affiche.

Lorsqu’une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque aussi la conversation comme terminée. Rouvrir la tâche fait réapparaître la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** indique ce que vous pouvez modifier : la façon de procéder ou, une fois le brouillon prêt, ce qu’il faut changer dans celui-ci. Si vous laissez votre texte inachevé, il sera là à votre retour. **Annuler** le supprime.

Après **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert tel que vous l’avez laissé. La zone se ferme et votre demande apparaît sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon est conservé avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le deuxième brouillon, ou conservez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est terminée. Sur un ordinateur, l’option est avec les autres boutons lorsqu’ils tiennent sur une seule ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche disparaît immédiatement de la liste et un message propose **Annuler**. Faites glisser le message pour le fermer ou faites-le glisser hors de l’écran avec la souris. Le changement est conservé.

Vous avez effectué l’action ailleurs, comme répondre dans Gmail ou Slack ou assister à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe l’action effectuée ailleurs à la tâche : votre propre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, sur les comptes Travail ou Perso associés. L’action n’apparaît pas dans la tâche. Elle fait partie de votre [export des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour la faire terminer autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, la réponse vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tient compte.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la… ». Votre titre est conservé.

**Rouvrir** fait réapparaître une tâche clôturée. Elle réapparaît également automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de leur part, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est classée comme nouvelle. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les modalités de paiement fournies sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se clôt automatiquement. **Annuler** permet de la rétablir pendant un jour.

Une tâche qui n’a d’intérêt que jusqu’à une heure précise, comme une confirmation avant une réunion, se clôt automatiquement une fois cette heure passée. Elle est déplacée dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Lorsqu’un message ultérieur indique que la tâche est déjà terminée, par exemple parce qu’une demande a reçu une réponse positive, la tâche se clôt automatiquement. **Annuler** permet de la rétablir pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche le message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le projet, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même à jour ses tâches. Une tâche qui reste pertinente suit le nouveau projet. S’il n’y a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire », son chat indique « Mis à jour : » et explique pourquoi, et **Annuler** permet de la rétablir pendant un jour.

À l’apparition de vos premières tâches, un bref conseil présente les principales actions : **Demander des modifications**, **Pas nécessaire**, et le fait que rien n’est envoyé tant que vous n’avez pas appuyé sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier, afin qu’elle soit prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation lorsqu’elle est pertinente (et non simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de réception. Touchez un nom pour ouvrir la page de cette personne dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en possède un, et leurs initiales sinon. Si un logo est illisible en petit, par exemple un logo blanc sur fond transparent ou un long nom stylisé, les initiales s’affichent aussi.

Une ligne discrète indique parfois ce que vous ne savez pas, comme « Dernier contact il y a 12 jours par e-mail ; aucun échange depuis ». Elle apparaît lorsque le dernier échange est ancien ou sans réponse et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ignore au lieu de deviner.

Lorsqu’un canal non connecté est mentionné, touchez **Connecter** à côté pour ouvrir la connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, et indique en dessous comment elle s’est terminée, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec sa zone de saisie, ou un e-mail présenté dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de la destination pour que vous voyiez tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon fait suite à une contribution envoyée ailleurs, comme la suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire ce message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui qui concerne la tâche, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent directement dans un chat ou un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’ajouter les anciens messages. Le reste du fil d’un e-mail est replié au-dessus et en dessous. **Retour à la tâche**, avec une flèche de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers sur la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre à cet endroit, sur le même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, et non sous forme de texte brut `<mailto:…>`.

Lisez et faites défiler un e-mail pendant que ses images continuent de charger.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les titres de conversation longs, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, l’e-mail s’ouvre dans l’app Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses Cc complètes, les Bcc ou une autre adresse de réponse. Si rien n’est à ajouter, aucun détail ne s’affiche.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou ouvrir le message dans son app, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet, le domaine (touchez-en un pour le modifier), votre dernière note et le résultat d’un agent de programmation. Le titre ouvre le chat. Une tâche terminée reste succincte : le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans leur propre bloc de code ont un bouton **Copier**. Si la tâche est repliée, touchez d’abord **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, sauts de ligne compris.

Une tâche « En attente de » renvoie à votre dernier message envoyé à la personne concernée, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée automatiquement en fonction des personnes et du sujet concernés. Votre Machine retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant de l’ajouter, votre texte et vos choix sont conservés pour la prochaine fois, mais pas les fichiers. **Supprimer** le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône du calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné : un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur un téléphone, touchez l’appareil photo à côté pour prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez n’ajouter que des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
