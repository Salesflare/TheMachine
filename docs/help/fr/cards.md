---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 118b39b7c0a34f3d
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support géré par votre équipe ou une proposition non sollicitée restent généralement hors de votre liste.

## Où trouver vos tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, la dernière étape que vous avez confirmée, comme l’envoi d’un formulaire ou le traitement d’un problème, a été effectuée pendant votre absence. Elle reste affichée jusqu’à ce que vous touchiez **Compris**, pendant un jour au maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre attention, en commençant par les échéances d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et les boutons **Faire** ou **Envoyer** permettent de passer à l’action), **Vous attend** (une décision ou une réponse de votre part est d’abord nécessaire ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre le précise), **En préparation…** (votre Machine est en train de s’en occuper) ou, pour le compte rendu d’une réunion ou le récap quotidien, une ligne indiquant que la tâche est simplement à lire, sans action à faire (**Fait** la supprime).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont regroupées ici (voir plus bas).
- **En attente des autres** : les tâches dont la prochaine étape revient à quelqu’un d’autre sont regroupées ici (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles qui n’ont pas reçu de réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note expliquant un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources de la catégorie de la tâche et exclut celles qui sont privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lundi. » Une réponse qui promet seulement de faire le travail, comme « Je vous l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche toujours ouverte. » **Ouvrir** vous y conduit. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dues d’ici demain, puis les questions de votre Fleet, les relances d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues d’ici demain apparaissent d’abord, puis les autres de la plus récente à la plus ancienne. La barre latérale conserve le même ordre.

Après les tâches qui arrivent bientôt à échéance, viennent celles qui comptent le plus. Celles qui perdent leur raison d’être passent en dernier. Votre Machine évalue cela à partir de ce qu’elle sait déjà : l’importance de la tâche, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et les conséquences d’une attente. Aucun réglage ni coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches qui ne sont pas urgentes. La mention **Contribue à :** suivie de l’objectif apparaît dessous.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais affichées comme en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement après un jour, avec **Annuler**. Sinon, elle attend que vous choisissiez **Marquer comme fait**.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, et non auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique **En attente de :** et l’étape concernée. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

C’est également le cas après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique qui doit encore répondre et propose le bouton **Rédiger une relance**, qui prépare un court brouillon à vérifier et à envoyer. Le résumé précédent se trouve sous **Détails**.

Lorsqu’une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est obtenu. Elle se ferme alors automatiquement, avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, elle réapparaît avec **Rédiger une relance**. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui avait été convenu dans le fil, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments concordent et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie d’un échange est toujours en suspens, la tâche réapparaît et le précise.

Lorsque la réponse se trouve déjà dans une autre tâche, par exemple une réponse à un message que vous avez envoyé, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans ses messages, comme un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît et qu’il n’y était pas lorsque la tâche est passée en attente, la vérification est effectuée de la même façon avant de fermer la tâche. Votre Machine ne fait que consulter la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine la consulte une nouvelle fois le matin suivant. Sinon, la tâche réapparaît comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles soient prioritaires après quelques jours d’absence. Par nouveauté, on entend un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, celles qui arrivent bientôt à échéance et celles dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec le temps, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur raison d’être. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour une tâche à la fois, avec **Annuler**. Une nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne réapparaît plus. Sans réponse pendant une semaine supplémentaire, elle est regroupée dans Revient plus tard et cesse d’être comptée sur l’icône de l’app et dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et votre liste reste vide. Pendant les vérifications, elle se réveille et vous le signale. Si une vérification a échoué ou a pris du retard, une ligne l’indique, avec **Vérifier maintenant** en dessous.

Les filtres **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou uniquement celles d’une catégorie. Le même choix s’applique sur votre téléphone et votre ordinateur. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir en arrière. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, n’est ni Travail ni Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet également de passer directement à l’autre catégorie : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et son contenu, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap, avec **Copier** pour le coller où vous voulez. Dès que vous l’ouvrez ou que vous touchez son **×**, il apparaît sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent à cet endroit, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés sur une ligne avec leurs noms, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec le nombre d’éléments pour tous les ouvrir, y compris ceux dont le nom ne s’affiche pas. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres notifications ne sont jamais regroupées.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est encore en attente, pour Travail et Perso ou uniquement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le supprimer. Voir [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** permet de déplacer une tâche vers votre autre catégorie. Les sources qu’elle peut consulter et les messages qu’elle peut envoyer changent aussi. **Annuler** dans la note permet de la remettre à sa place.

Lorsqu’une tâche a besoin de votre autre catégorie pour avancer et que tous les messages associés s’y trouvent, elle s’y déplace automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous ne touchez pas ce bouton. Une tâche ajoutée sans choisir Travail ou Perso se place automatiquement dès qu’elle trouve sa catégorie. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de votre autre catégorie, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche qui concerne votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est classée dans Perso dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est classée dans Travail dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours à l’endroit choisi. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, mais pas où la réponse est envoyée : une réponse est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Lorsque deux tâches ou plus sont en attente, **Passer en revue** dans l’en-tête de Pour vous permet de les parcourir une par une, dans l’ordre de la liste, avec le brouillon complet et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme non nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton affiche sa touche. Le bouton indique la durée du parcours à votre rythme, par exemple « 2 min ». Rien n’est envoyé tant que vous ne l’avez pas approuvé.

**Demander des modifications** affiche une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Appuyez sur Entrée pour continuer pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le parcours indique le nombre d’éléments envoyés ou fermés, ainsi que le nombre de tâches encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès qu’il y en a 40 en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont inclus dans la prochaine vérification, dans l’heure.

La nuit, entre 00:00 et 06:30, les vérifications sont suspendues. Les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler la page dans l’app, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut de la page : la ligne indique le contenu de la dernière vérification et son résultat, avec **Vérifier maintenant**. Elle indique aussi quand une vérification est en cours, a échoué ou a pris du retard. Vous pouvez également poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans chaque source consultée, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà dans votre liste ne changent pas. Lorsqu’une nouvelle tâche est mise de côté jusqu’à un meilleur moment, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche reportée à demain, 08:30 ».

Touchez la ligne pour voir chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle aucune tâche n’était nécessaire, comme « Vous étiez en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Si la vérification n’a donné qu’une raison vague, aucun motif n’est affiché pour le fil. Touchez un élément pour le lire avec les messages échangés autour.

Les 10 premiers éléments s’affichent. Touchez en dessous pour voir le reste. Un nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos réponses sont lues pour comprendre le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre une tâche en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire du message de chat. Pour un groupe, elle affiche d’abord son type, son nom et le nombre de personnes, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, le canal est indiqué sous **Où**. Pour un chat privé, le nom de la personne apparaît.

Lorsqu’une tâche est liée à une conversation de la [Boîte de réception](inbox.md), la mettre en attente met également la conversation en attente. Marquer la dernière tâche ouverte comme faite marque aussi la conversation comme faite. Rouvrir la tâche ou la sortir de l’attente fait réapparaître la conversation.

**Demander des modifications** précise ce qu’il faut changer : la façon de faire ou, une fois le brouillon prêt, les éléments à modifier dans celui-ci. Si vous laissez votre demande inachevée, elle sera toujours là à votre retour. **Annuler** la supprime.

Après avoir choisi **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert comme vous l’avez laissé. Votre demande apparaît à l’endroit où vous l’avez saisie, sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une courte explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le deuxième brouillon ou gardez le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est terminée. Sur un ordinateur, le bouton s’affiche avec les autres lorsqu’ils tiennent sur une ligne. Sur un téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut de **…**. La tâche quitte immédiatement la liste et le message affiche **Annuler**. Balayez le message ou faites-le glisser hors de l’écran avec la souris pour le fermer plus tôt. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes associés à Travail ou Perso. Cette action n’apparaît pas dans la tâche. Elle figure dans votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** la supprime.

Pour faire terminer la tâche autrement, indiquez-le dans son **Chat**. La réponse ne mentionne que ce qui a changé, par exemple la mise en attente et sa durée. Si un élément ne peut pas être modifié, comme une échéance, elle vous le précise.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient à intervalles réguliers](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez choisir une raison : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tient compte pour la suite.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Le titre que vous choisissez est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel événement survient, comme un nouveau message de la personne concernée, mais pas après votre propre réponse. La tâche indique alors quand elle est revenue et est triée comme une nouvelle tâche. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement fournies. Les factures payées automatiquement, par prélèvement ou avec une carte enregistrée, ne créent pas de tâche. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à un moment précis, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après ce moment. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les chats de groupe, et attend que Slack ait lu les messages. Si un message ultérieur montre que la tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** est suspendu : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un nouveau message modifie les plans, par exemple si une fête est déplacée ou une réservation annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit les nouveaux plans. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et la raison. **Annuler** la fait réapparaître pendant un jour.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et rappelle que rien n’est envoyé tant que vous n’avez pas appuyé sur **Envoyer**. Une astuce disparaît définitivement dès que vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de la page Tâches. Il indique qui attend depuis le plus longtemps une réponse de votre part. Le brouillon de cette réponse est préparé en premier pour être prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, leur organisation si la tâche porte sur celle-ci, le projet, Travail ou Perso et la date d’arrivée. Touchez un nom pour ouvrir sa fiche dans le Graph.

Les personnes et les organisations affichent leur photo ou leur logo si le Graph en a un, sinon leurs initiales. Un logo illisible à cette taille, par exemple un logo blanc sur fond transparent ou un long nom stylisé, est remplacé par l’initiale.

Parfois, une ligne discrète indique ce qui n’est pas connu, comme « Dernier contact il y a 12 jours par e-mail, aucune nouvelle depuis ». Elle apparaît lorsque votre dernier échange avec la personne est ancien ou sans réponse. Elle indique aussi les canaux non connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’un canal non connecté est indiqué, le bouton Connecter à côté permet d’établir la connexion.

Le titre décrit ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre sous forme de conversation, avec une zone de saisie pour répondre, et un e-mail s’ouvre dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service destinataire, pour voir immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon s’appuie sur une suggestion reçue ailleurs, par exemple celle d’un collègue dans Slack, une ligne le précise, comme « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche sous forme d’une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent dans la conversation, qu’il s’agisse d’un chat ou d’un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, ajoute les messages plus anciens. Le reste d’un fil d’e-mails est replié au-dessus et en dessous du message. **Retour à la tâche**, signalé par une flèche de retour dans le menu **⋮**, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre à la même position. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés sous **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent sous forme de liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images chargent.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail où il a été reçu. Sur Android, il s’ouvre dans l’app Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations qui ne figurent pas dans son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. Si rien n’est à ajouter, cette section reste vide.

Une réponse dans un fil Slack affiche également les messages échangés avant le début du fil. **Ouvrir dans Slack**, ou l’app du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et la catégorie de la tâche, que vous pouvez toucher pour les modifier, ainsi que votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise : le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie à votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est classée selon les personnes et le sujet concernés. Elle retrouve également l’e-mail auquel elle donne suite, même s’il date de longtemps.

Si vous fermez le formulaire avant de l’ajouter, votre texte et vos choix seront conservés la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les supprime.

- **Échéance** : saisissez un jour ou une heure, comme « demain », « vendredi prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à intervalles réguliers. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Faites une recherche par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, touchez l’appareil photo à côté pour prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche, et The Machine les consulte lorsqu’elle s’en occupe. Vous pouvez ajouter uniquement des fichiers : elle remplit la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’afficher en taille réelle.
