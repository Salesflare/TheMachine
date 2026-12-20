---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: d2499e3d78ce8494
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support géré par votre équipe ou une offre que personne n’a demandée ne figurent généralement pas dans votre liste.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme un formulaire ou un problème, a abouti pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour au maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, avec d’abord les éléments dont l’échéance est demain ou avant. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le réaliser), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le récap d’une réunion ou le récap quotidien, une ligne indiquant qu’il s’agit seulement d’une lecture, sans action à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (plus bas).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et ceux sans réponse à **Toujours utile ?** (plus bas).
- **Promesses** : ce que vous avez promis et ce que les autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée comporte parfois une courte note sur un choix fait par votre Machine, comme la raison pour laquelle elle a choisi une autre heure. Appuyez sur la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes habituelles n’ont pas de note. Votre Machine utilise les sources propres au domaine de la tâche et exclut celles qui sont privées.

Après l’envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Si votre réponse doit être vérifiée, la tâche indique « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui fait seulement une promesse, comme « Je vous l’enverrai mardi », ne ferme pas la tâche. La confirmation d’envoi en indique la raison. **Ouvrir** mène à la tâche. La recherche la retrouve par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les éléments en retard ou à échéance demain ou avant, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, l’ordre est du plus récent au plus ancien. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son indicateur change. Dans les autres groupes ouverts, les éléments en retard ou à échéance demain ou avant s’affichent d’abord, puis les autres du plus récent au plus ancien. La barre latérale conserve le même ordre.

Juste après les éléments bientôt à échéance viennent les tâches les plus importantes. Celles qui perdent leur utilité passent à la fin. Votre Machine en juge selon ce qu’elle sait déjà : l’importance de la tâche, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et le risque que l’attente empire la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches qui ne sont pas bientôt à échéance. La mention **Contribue à :** et le nom de l’objectif s’affichent en dessous.

**Semble fait** signifie que votre Machine a trouvé un indice montrant que le travail est terminé. Tant qu’elle est ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne s’affichent jamais comme étant en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous la **Marquiez comme fait**.

Si un message indique que le travail a été fait avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite seulement une réponse se ferme automatiquement quand votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example pour sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est affichée sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de celle qui l’a écrit.

Une tâche qui attend encore quelqu’un d’autre, comme une vérification ou une réponse, indique l’étape après **En attente de :**. Elle reste dans **En attente des autres** jusqu’à ce qu’un nouveau message ou l’heure de son prochain suivi la fasse réapparaître. Pour attendre uniquement sa réponse, demandez qu’aucun rappel ne soit envoyé dans le chat de la tâche.

Une tâche en attente d’une date apparaît sous **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis une vérification, elle s’en charge à ce moment-là et vous communique le résultat. Voir [Mettre en attente](snooze.md).

C’est également le cas après que vous avez posé une question en retour : la tâche réapparaît le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique qui attend encore une réponse de votre part et propose le bouton **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son récapitulatif précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de source de la tâche pour rédiger votre propre relance. Une fois celle-ci envoyée, la tâche revient dans **En attente des autres** jusqu’à la prochaine vérification. Si vous deviez répondre, la tâche peut passer dans **Fait** lorsque la réponse règle la situation. Une réponse qui fait seulement une promesse ne ferme pas la tâche.

Lorsqu’une tâche porte sur un résultat à fournir par quelqu’un d’autre, comme un contrat signé, **Détails** indique le critère sous **Terminé quand**. L’envoi de votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement en indiquant le résultat et **Annuler**. Si rien n’arrive à temps pour relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour changer le critère de fin, dites-le dans le chat.

Avant de la fermer, votre Machine vérifie le résultat par rapport à ce qui a été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ferme la tâche uniquement si les éléments concordent et indique ce qu’elle a vérifié. En cas de différence, si la personne a ignoré votre accord ou si votre propre partie de l’échange n’est pas terminée, la tâche réapparaît et en précise la raison.

Lorsque la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à son message, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom doit figurer, votre Machine lit cette page au moment de relancer la personne. Si le résultat y figure et qu’il n’y était pas au début de l’attente, elle le vérifie de la même façon avant de fermer la tâche. Elle se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le lendemain matin de l’échéance. Sinon, la tâche réapparaît comme d’habitude, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles soient prioritaires après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu aucun nouveau message et que vous n’avez rien fait sur la tâche, par exemple envoyer un message dans le chat, la modifier ou la mettre en attente. La consulter ne compte pas.

Les tâches urgentes, bientôt à échéance et dont l’envoi est en cours restent dans Pour vous. Il en va de même des tâches importantes, de celles qui empirent avec l’attente, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque comme non nécessaires, après une seule confirmation, toutes les tâches de Plus anciennes. **Pas nécessaire** permet de le faire une par une, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et elle ne vous le demande plus. Si vous ne répondez pas dans la semaine suivante, elle se replie dans Revient plus tard et cesse d’être comptabilisée sur l’icône de l’application et dans le récap du matin. L’ouvrir, envoyer un message dans son chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté sans activité et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Lorsque rien ne nécessite votre attention, votre Machine fait une pause et votre liste reste vide. Pendant une vérification, elle se réveille et vous en informe. Si une vérification a échoué ou est en retard, sa ligne l’indique et propose **Vérifier maintenant**.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou une seule catégorie. Votre téléphone et votre ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à toutes les tâches. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et le nombre d’éléments qu’il couvre, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Appuyez dessus pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou que vous appuyez sur son **×**, il s’affiche sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent en même temps, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés sur une ligne avec leurs noms, en commençant par ce qui nécessite le plus votre attention. Appuyez sur un nom pour ouvrir l’élément correspondant, ou sur **Tout** avec leur nombre pour les afficher tous, y compris ceux dont le nom n’apparaît pas. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres avis ne sont jamais regroupés.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en cours, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche liée à un projet affiche le nom du projet sous son titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de changer de projet ou de retirer celui-ci. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** déplace une tâche vers votre autre domaine. Les sources qu’elle peut lire et les messages qu’elle peut envoyer changent avec elle. **Annuler** dans la note permet de la remettre à sa place.

Lorsqu’une tâche doit passer dans votre autre domaine et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et continue. Sinon, elle propose **Déplacer vers Travail** et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche ajoutée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est déterminé. D’ici là, elle n’appartient ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte professionnelle que vous avez classée comme Perso compte comme Perso. Les messages concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message de votre famille reçu à votre adresse professionnelle, est classée Perso dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte personnelle ou une [promesse](promises.md) concernant le travail, est classé Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit que vous avez choisi. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée là où se trouve la conversation, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche Perso de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une à une, dans l’ordre de la liste, en affichant chaque brouillon en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` lance le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme non nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton indique son raccourci clavier. Le bouton indique le temps nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre une zone de texte à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour passer à la suite pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours, avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous la zone de texte, appuyez dessus pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’y ajoutent dès qu’elles sont prêtes. À la fin, un récapitulatif indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Votre Machine vérifie les messages reçus dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont traités lors de la prochaine vérification, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, les vérifications indiquent « Suspendues pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous soyez absentée pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher son statut et **Détails**, qui ouvre Vérifications sous Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut de la liste : vous verrez ce qui a été lu lors de la dernière vérification et le résultat, avec **Vérifier maintenant**. Cette ligne indique également quand une vérification est prévue, a échoué ou est en retard. Vous pouvez aussi poser la question dans le chat.

LinkedIn, X et Salesflare gardent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle ne concerne que cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est reportée à un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche reportée à demain 08:30 ».

Appuyez sur la ligne pour afficher chaque fil d’e-mails, chaque chat et chaque notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison lorsque la vérification n’en a fourni qu’une vague. Appuyez sur un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers résultats s’affichent. Appuyez en dessous pour voir le reste. Un nombre après un nom, comme (3), indique combien de nouveaux messages ce chat contient. Une notification Android concernant un message déjà affiché ne s’affiche qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails de The Machine qui vous sont adressés, comme le récap du matin ou un avis de correction, ne sont jamais lus ni affichés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où le message du chat sera envoyé. Pour un groupe, elle le précise d’abord avec son nom et sa taille, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Un fil Slack dans un canal affiche le nom du canal sous **Où**. Un chat privé affiche la personne concernée.

Lorsqu’une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque également la conversation comme faite. Rouvrir la tâche la fait réapparaître. Un chat reste dans la Boîte de réception jusqu’à ce que vous le marquiez lui-même comme fait. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** précise ce qu’il faut changer : la façon de faire ou, une fois le brouillon prêt, les modifications à y apporter. Si vous laissez votre texte inachevé, il sera toujours là à votre retour. **Annuler** l’efface.

Après **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. La zone de texte se ferme et votre demande s’affiche sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message du chat de la tâche, qui peut aussi être une question). **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une courte explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le second brouillon ou conservez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est terminée. Sur un ordinateur, cette option s’affiche avec les autres boutons lorsqu’ils tiennent sur une ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut de **…**. La tâche quitte immédiatement la liste et le message propose **Annuler**. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le travail ailleurs, par exemple répondu dans Gmail ou Slack, ou participé à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre propre e-mail ou message de chat aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son domaine Travail ou Perso. Rien ne s’affiche sur la tâche. Ces informations font partie de votre [export de données](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour qu’elle soit faite autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si une modification était impossible, comme changer une échéance, la réponse vous le précise.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Prendre ça en charge** : confiez le résultat complet, pas seulement cette étape. Indiquez à quoi ressemble la réussite et quelles sont vos limites. Votre Machine établit un plan, prépare des tâches et assure le suivi jusqu’à ce que le résultat soit atteint ou que vous l’arrêtiez. Vous validez toujours chaque envoi. Voir [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** rétablit une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel élément survient, comme un nouveau message de la personne concernée, mais pas lorsque vous lui répondez. La tâche indique alors quand elle est réapparue et est classée comme nouvelle. La conversation reprend là où elle s’était arrêtée, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, l’échéance et les coordonnées de paiement fournies. Les factures réglées automatiquement, par exemple par prélèvement ou avec une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple si l’expéditeur confirme l’avoir reçu, la tâche se ferme automatiquement. **Annuler** la rétablit pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à fournir avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la rétablit pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que c’est déjà fait, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la rétablit pendant un jour.

Si quelqu’un a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est mis en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent change les plans, par exemple si une fête est déplacée ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche qui reste pertinente suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et en précise la raison. **Annuler** la rétablit pendant un jour.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend depuis le plus longtemps votre réponse. Cette réponse est rédigée en premier afin d’être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son état, son échéance, sa fréquence, les personnes concernées, l’organisation si la tâche porte sur l’une d’elles, mais jamais uniquement parce qu’une personne y travaille, le projet, Perso lorsque vous affichez toutes les tâches, ainsi que sa date de création. Appuyez sur un nom pour ouvrir la page de cette personne dans le Graph.

Vous trouverez sous **Détails** les indications précisant que vous avez ajouté la tâche vous-même, son domaine et la fréquence complète de ses répétitions. Lorsque The Machine travaille encore sur la tâche, par exemple « En préparation… » ou « Rédaction de 3 suivis… », un petit point clignote doucement à côté du texte. Il reste immobile si votre appareil limite les animations.

Un récapitulatif ou un brouillon long affiche ses premières lignes et se termine par « … ». **Afficher plus** ouvre la suite.

Le nom d’une personne et celui d’une organisation sont accompagnés de leur photo ou de leur logo lorsque le Graph en contient un, et de leurs initiales dans le cas contraire. Si un logo est illisible à cette taille, par exemple parce qu’il est blanc sur fond transparent ou qu’il s’agit d’un mot-symbole large, les initiales s’affichent également.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle s’affiche lorsque le dernier échange est ancien ou sans réponse et mentionne les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas plutôt que de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, appuyez sur Connecter à côté pour ouvrir cette connexion.

Un titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la manière dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

La ligne discrète au-dessus du brouillon indique le message d’origine et affiche le logo du service concerné. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat s’ouvre comme une conversation à laquelle vous pouvez répondre, avec sa zone de saisie, et un e-mail s’ouvre comme un fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination afin que vous voyiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsque le brouillon s’appuie sur l’intervention de quelqu’un ailleurs, comme la suggestion d’un collègue dans Slack, une ligne le précise, par exemple « Basé sur le message de Sam dans #ops ». Appuyez dessus pour lire ce message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages qui précèdent celui auquel la tâche se rapporte, puis les réponses qui le suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et sont ouverts dans la conversation, le chat ou le fil d’e-mails. **Afficher les messages précédents**, ou faites défiler vers le haut, pour afficher les messages plus anciens. Un e-mail affiche le reste de son fil, replié au-dessus et en dessous. **Retour à la tâche**, signalé par un chevron de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre à partir du même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et parcourir un e-mail pendant le chargement de ses images.

Voir [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, les destinataires Bcc ou une adresse de réponse différente. Si rien n’est à ajouter, cette section est vide.

Une réponse dans un fil Slack affiche également les messages envoyés avant le début du fil. **Ouvrir dans Slack** ou l’application propre au message se trouve dans le menu **⋮**.

**Détails** affiche le nom de la tâche, son projet et son domaine (appuyez sur l’un d’eux pour le modifier), sa fréquence, sa date de création, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise : son message d’origine se trouve sous **Détails**.

Les valeurs affichées dans leurs propres encadrés de code comportent un bouton **Copier**. Si la tâche est repliée, appuyez d’abord sur **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, y compris ses retours à la ligne.

Une tâche en attente indique le lien vers votre dernier message à la personne concernée, celui dont vous attendez la réponse : « E-mail à Pat · mar. ».

## Créer une tâche soi-même

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée selon les personnes et le sujet concernés. Elle retrouve également l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant de l’ajouter pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** dans le message les retire.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, par exemple un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez joindre uniquement des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Appuyez dessus pour l’agrandir.
