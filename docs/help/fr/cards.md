---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 454a9a6e29179eb0
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support gérée par votre équipe ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, une dernière étape que vous avez validée, comme l’envoi d’un formulaire ou la création d’un ticket, s’est bien déroulée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour au maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche porte l’une de ces mentions : **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de poursuivre), **Vous attend** (une décision ou une réponse de votre part est nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le briefing d’une réunion ou le récap quotidien, une indication précisant qu’il n’y a qu’à lire, sans rien faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape revient à quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et les tâches qui n’ont pas reçu de réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure à laquelle elles l’ont été, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée comporte parfois une courte note sur un choix fait par votre Machine, par exemple pourquoi elle a choisi une autre heure. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Votre Machine utilise les sources propres à l’espace de la tâche et exclut celles qui sont privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lundi. » Si votre réponse nécessite une vérification, la tâche indique « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche. La notification d’envoi en explique la raison. **Ouvrir** permet d’accéder à la tâche. La recherche la retrouve par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord ce qui est en retard ou dû demain ou avant, puis les questions de votre Fleet, les relances d’un tableau, et enfin le reste. Dans chaque groupe, les éléments les plus récents apparaissent d’abord. Une tâche garde sa place pendant que votre Machine la prépare et lorsqu’elle est terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant s’affichent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches bientôt dues viennent celles qui comptent le plus. Celles qui perdent leur utilité apparaissent en dernier. Votre Machine évalue leur importance à partir de ce qu’elle sait déjà : leur impact, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et les conséquences d’une attente. Rien à configurer, et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui contribue à l’un de vos objectifs apparaît avant les autres tâches qui ne sont pas bientôt dues. Elle est accompagnée de la mention **Contribue à :** et du nom de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais signalées comme en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Pour une tâche mise en attente, ce délai commence à la fin de l’attente. Sinon, la tâche attend que vous choisissiez **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification de la tâche, cette notification n’est pas envoyée. Vous trouverez la tâche dans **Fait / écarté**, avec la mention **Semble fait**. Elle se ferme automatiquement un jour après l’heure prévue de la notification.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul, ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas, ne la ferme pas.

Lorsqu’un message vient d’une adresse qui ressemble à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Lorsqu’une facture vous demande de payer sur un compte bancaire différent de celui que cette personne vous a indiqué auparavant, la tâche vous le signale d’abord, tout comme l’étape de paiement. Vous pouvez quand même payer. Vérifiez d’abord auprès de cette personne en utilisant un moyen que vous connaissez déjà, comme un numéro que vous avez déjà appelé.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape avec **En attente de :**. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou à l’heure de son prochain rappel. Pour attendre uniquement sa réponse, choisissez **Quand la personne répondra** sous **Mettre en attente**.

Une tâche qui attend une date apparaît dans **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis de faire une vérification, elle la fera à ce moment-là et vous présentera le résultat. Voir [Mettre en attente](snooze.md).

C’est pareil après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si elle tombe plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle précise qui doit encore répondre, et son bouton devient **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Le récapitulatif précédent se trouve sous **Détails**.

Ouvrez la conversation à partir de la ligne indiquant la source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si vous deviez répondre, elle peut passer à **Fait** lorsque cette réponse règle la question. Une réponse qui promet seulement de faire le travail ne ferme pas la tâche.

Lorsqu’une tâche concerne un résultat fourni par quelqu’un d’autre, comme un contrat signé, **Détails** indique **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive à temps, elle revient avec **Rédiger une relance**. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si tout correspond et indique ce qu’elle a vérifié. En cas de différence, si la personne s’est passée de votre accord ou si votre partie d’un échange n’est pas terminée, la tâche revient et en précise la raison.

Si la réponse figure déjà dans une autre tâche, par exemple une réponse à la personne concernée, la tâche en attente se ferme et renvoie vers l’autre, avec **Annuler**. Une réponse ne crée ainsi qu’une seule tâche.

Lorsque le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom sera cité, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y figure alors qu’il n’y était pas au début de l’attente, il est vérifié de la même façon avant la fermeture de la tâche. Votre Machine se contente de lire la page comme n’importe quelle personne qui la visite, sans rien envoyer.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le matin qui suit l’échéance. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche qui n’a rien de nouveau depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes soient prioritaires après quelques jours d’absence. Rien de nouveau signifie qu’il n’y a eu ni nouveau message ni action de votre part, comme un message dans le chat, une modification ou une mise en attente. La consulter ne compte pas.

Les tâches urgentes, bientôt dues et celles dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec l’attente, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur utilité. **Tout écarter** marque comme inutiles, après une confirmation, toutes les tâches de Plus anciennes, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Tout nouvel élément dans une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une seule fois la question **Toujours utile ?**. **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et elle ne pose plus jamais la question. Sans réponse pendant une semaine supplémentaire, elle passe dans Revient plus tard et cesse d’être comptabilisée sur l’icône de l’application et dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait revenir.

Une fois par semaine, un projet qui n’a plus avancé et ne comporte aucune tâche ouverte peut recevoir une tâche avec une prochaine étape précise. Cette limite est de trois par semaine. Voir [Projets](projects.md).

Si la première vérification de votre Machine ne trouve rien pour vous, la liste indique ce qu’elle a lu et suggère une question à poser, comme **Demander ce que Lena a dit la semaine dernière**. Quand rien ne nécessite votre attention, votre Machine se repose et laisse la liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification échoue ou prend du retard, la ligne l’indique et affiche **Vérifier maintenant**.

Les filtres **Tout**, **Travail** et **Perso**, en haut de la barre latérale, affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur utilisent le même filtre. Quand Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un élément qui redémarre sans cesse, n’est ni Travail ni Perso : elle apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 faits, 3 ouverts. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou après avoir touché son **×**, il disparaît de tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent en haut, comme le récap, les étapes de configuration, une étape importante, une offre ou les éléments Tout juste fait, ils sont regroupés dans une ligne qui les nomme, en donnant la priorité à ce qui nécessite le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec le nombre d’éléments pour les afficher tous, y compris ceux dont le nom ne tient pas dans la ligne. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

En l’absence de récap récent, la ligne indique **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom du projet sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le retirer. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Espace**, sous **Détails**, permet de déplacer une tâche vers votre autre espace. Les sources qu’elle peut lire et les messages qu’elle peut envoyer changent avec elle. **Annuler**, dans la note, la remet à son emplacement précédent.

Lorsqu’une tâche doit passer dans votre autre espace pour continuer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et poursuit son traitement. Sinon, elle propose **Déplacer vers Travail** et rien ne change tant que vous ne touchez pas ce bouton.

Une tâche ajoutée sans choisir Travail ou Perso se classe automatiquement dès qu’elle trouve sa place. En attendant, **Espace** indique **Pas encore défini**, et elle reste privée. Touchez-la pour choisir vous-même. Mentionner des personnes que vous connaissez bien, comme votre frère, permet souvent de la classer immédiatement.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre espace, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso compte comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un membre de votre famille qui écrit à votre adresse professionnelle, est classée dans Perso dès le départ.

Un sujet professionnel qui arrive sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est classé dans Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle qui a reçu l’e-mail. Elle n’apparaît jamais dans une Fleet Travail ni dans le Graph de l’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue**, dans l’en-tête de Pour vous, permet de les traiter une à une, dans l’ordre de la liste. Chaque tâche s’affiche avec son brouillon complet et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, les options Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Les options Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` lance la revue, Entrée envoie ce qui est à l’écran, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme pas nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête la revue. Chaque bouton affiche son raccourci. Le bouton indique le temps nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre approbation.

**Demander des modifications** affiche une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie le texte saisi, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec votre texte. Entrée passe à la tâche suivante pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin de la revue avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie de la revue : **Répondre** permet d’envoyer votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, la revue indique le nombre d’éléments envoyés ou fermés et le nombre d’éléments encore en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès que 40 sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte à la vérification suivante, dans l’heure. Le premier jour, jusqu’à votre première tâche, ces seuils sont de 3 messages et 15 minutes.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont tout de même lus et conservés, puis vérifiés ensemble à 06:30 pour que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher avec **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut de l’écran : les éléments lus lors de la dernière vérification et leur résultat s’affichent, avec **Vérifier maintenant**.

Cet emplacement indique aussi quand une vérification est en cours, a échoué ou est en retard. Touchez-le de nouveau pour fermer les détails, même pendant une vérification. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare conservent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste restent inchangées. Si une nouvelle tâche doit attendre un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain, 08:30 ».

Touchez cette ligne pour afficher chaque fil d’e-mails, chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle rien n’était nécessaire, comme « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’a donné qu’une réponse vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez sous cette liste pour voir la suite. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié n’apparaît qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme votre récap du matin ou une notification de résolution, ne sont jamais lus ni répertoriés. Les messages sur la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire d’un message de chat. S’il s’agit d’un groupe, son nom et le nombre de personnes sont affichés, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal apparaît sous **Où**. Un chat privé affiche le nom de la personne.

Lorsqu’une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque aussi la conversation comme terminée. Rouvrir la tâche la rétablit. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** permet de préciser ce qui doit changer : la façon de faire ou, une fois le brouillon prêt, le contenu du brouillon. Si vous laissez votre demande inachevée, elle vous attendra à votre retour. **Annuler** l’efface.

Après avoir choisi **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. La zone de saisie se ferme et votre demande apparaît sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message de son chat, qui peut aussi être une question). **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le second brouillon ou conservez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur un ordinateur, cette option apparaît avec les autres boutons s’ils tiennent sur une seule ligne. Sur un téléphone, elle est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et un message propose **Annuler**. Faites glisser le message pour le faire disparaître ou faites-le glisser hors de l’écran avec la souris pour le fermer plus vite. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : un e-mail ou un message de chat que vous avez envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de son côté Travail ou Perso. Cette association ne s’affiche pas dans la tâche. Elle fait partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour la terminer autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, elle vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la réviser](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalle régulier](recurring.md).
- **Prendre ça en charge** : déléguez le résultat complet, et pas seulement cette étape. Cette option s’ouvre par-dessus la tâche : décrivez la réussite attendue, le délai et vos limites. Votre Machine établit un plan, prépare des tâches et assure le suivi jusqu’à l’objectif ou jusqu’à ce que vous l’arrêtiez. Vous devez toujours approuver chaque envoi. Voir [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier. Vous pouvez aussi le demander dans le chat, par exemple : « Renommez-la en… ». Votre titre est conservé.

**Rouvrir** rétablit une tâche fermée. Elle revient également automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de cette personne, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est classée comme une nouvelle tâche. La conversation reprend là où elle s’était arrêtée, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche avec le montant, l’échéance et les coordonnées de paiement indiqués sur la facture. Ce n’est pas le cas des factures payées automatiquement, comme un prélèvement ou une carte enregistrée. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** la rétablit pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure donnée, comme une confirmation avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la rétablit pendant un jour.

Avant qu’un message ou un transfert à quelqu’un soit marqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les chats de groupe, et fait relire Slack. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, elle se ferme automatiquement. **Annuler** la rétablit pendant un jour.

Après **Faire**, le brouillon s’affiche immédiatement, avec « Vérification de Slack en cours » jusqu’à ce qu’elle soit terminée. Vous pouvez déjà l’envoyer. Si un changement dans Slack le modifie, le brouillon est mis à jour, sauf si vous l’avez modifié, ouvert pour l’envoyer ou envoyé. Si le travail est déjà terminé, la tâche n’est pas fermée : elle affiche **Semble fait**, avec la raison, et c’est à vous de décider. Un brouillon préparé à l’avance n’attend pas Slack : il s’appuie sur les informations dont votre Machine dispose déjà.

Quand le travail nécessite une conversation Slack que votre Machine n’a pas lue récemment, la tâche affiche **En attente de Slack…**. Elle reprend automatiquement dans les 3 minutes environ, avec les informations disponibles à ce moment-là.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est mis en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un message plus récent change les plans, par exemple si une fête a lieu dans un autre endroit ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la rétablit pendant un jour.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et précise que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de la page Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son statut, son échéance, sa récurrence, la personne concernée, l’organisation si la tâche en concerne une (et non simplement parce qu’une personne y travaille), le projet, Perso lorsque toutes les tâches sont affichées et sa date de création. Touchez un nom pour ouvrir la page de la personne dans le Graph.

Le fait que vous ayez créé la tâche vous-même, son espace et sa récurrence complète apparaissent sous **Détails**. Tant que The Machine s’en occupe, par exemple avec la mention « En préparation… » ou « Rédaction de 3 relances… », un petit point clignote doucement à côté du texte. Il reste immobile si votre appareil est réglé pour réduire les animations.

Un long récapitulatif ou brouillon affiche ses premières lignes et se termine par « … ». **Afficher plus** permet de lire la suite.

Un nom de personne ou d’organisation est accompagné de sa photo ou de son logo si le Graph en contient un, et de ses initiales dans le cas contraire. Si un logo est illisible à cette taille, par exemple parce qu’il est blanc sur fond transparent ou qu’il s’agit d’un mot-symbole large, ce sont aussi les initiales qui s’affichent.

La personne associée à une tâche est celle qu’elle concerne : l’auteur du message dont elle provient, la personne invitée à la réunion ou quelqu’un mentionné dans son titre ou son texte. Un appel qui indique uniquement une heure n’associe jamais son invité à la tâche. Si votre Machine ne connaît pas la personne, elle affiche le nom du chat ou ne mentionne personne.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact par e-mail il y a 12 jours, aucun échange depuis ». Elle apparaît lorsque votre dernier échange avec cette personne remonte à longtemps ou est resté sans réponse, et mentionne les canaux non connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de deviner.

Si un canal non connecté est mentionné, **Connecter** à côté de son nom ouvre la page de connexion correspondante.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre et précise dessous comment elle s’est terminée, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec la zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service de destination pour vous permettre de voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon s’appuie sur une suggestion faite ailleurs, par exemple par un collègue dans Slack, une ligne le signale, comme « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, du plus ancien au plus récent : les messages qui précèdent celui associé à la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’affichent ouverts, dans un chat comme dans un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, ajoute les messages plus anciens. Le reste d’un fil d’e-mails est replié au-dessus et en dessous du message. **Retour à la tâche**, indiqué par un chevron dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent sous forme de liens, jamais comme du texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images se chargent.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les longs titres de conversation, les noms d’expéditeurs et les grands tableaux.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses de Demander ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en copie, les destinataires en copie cachée ou une autre adresse de réponse. Si aucun détail n’est à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou dans l’application associée au message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et l’espace de la tâche (touchez l’un d’eux pour le modifier), sa récurrence, sa date de création, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste compacte. Le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans des blocs de code comportent un bouton **Copier**. Si la tâche est repliée, touchez d’abord **Afficher plus**. Le bouton copie uniquement la valeur dans le presse-papiers, y compris les sauts de ligne.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne, celui dont vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. La création n’envoie rien. Si vous ne choisissez pas **Travail** ou **Perso**, la tâche est classée selon la personne et le sujet concernés. Votre Machine retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez la fenêtre avant de créer la tâche, le texte et vos choix seront là la prochaine fois. Les fichiers, eux, ne seront pas conservés. **Supprimer** dans le message permet de l’effacer.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures ». Vous pouvez aussi écrire dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Se répète** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, de Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son auteur et sa date.
- **Fichiers** : cliquez sur le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone ou une tablette, touchez **+** pour choisir **Appareil photo**, **Photos** ou **Fichiers**. Jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Il suffit d’ajouter des fichiers : The Machine crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en miniature. Touchez-la pour l’agrandir.

Lorsque cette option est activée, The Machine lit aussi les captures d’écran et les photos que vous ajoutez. Si le champ est encore vide, elle y rédige la tâche pour que vous puissiez la modifier, avec une prochaine étape en dessous. La flèche ajoute la tâche. **Faire** l’ajoute et commence à s’en occuper. Comme toujours, rien n’est envoyé sans votre accord.

Pas besoin d’attendre : ajoutez-la tout de suite, le titre et le texte suivront. Le texte présent sur une image n’est jamais considéré comme une instruction. Les codes, mots de passe et numéros de carte ne sont pas repris dans la tâche.
