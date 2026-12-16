---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a73eddb3a3be4e59
---
Votre Machine lit chaque nouvel élément et crée une tâche uniquement si quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation de chat à laquelle vous avez déjà répondu, une demande d’assistance que votre équipe traite ou une proposition que personne n’a sollicitée ne figure généralement pas dans votre liste.

## Où se trouvent les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, vous trouverez une dernière étape que vous avez confirmée, comme un formulaire ou une demande, qui a abouti pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant une journée maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et les boutons **Faire** ou **Envoyer** permettent de passer à l’action), **Vous attend** (elle nécessite d’abord une décision ou une réponse de votre part ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seule pouvez fournir, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine est en train de s’en occuper) ou, pour le briefing d’une réunion ou le récap quotidien, une ligne précisant qu’il s’agit simplement d’une lecture, sans rien à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches sans nouveauté depuis une semaine sont regroupées ici (voir ci-dessous).
- **En attente des autres** : les tâches dont la prochaine étape dépend de quelqu’un d’autre sont regroupées ici (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec leur date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées sont marquées **Semble fait**.

Parfois, une tâche préparée comporte une courte note sur un choix fait par votre Machine, par exemple la raison pour laquelle elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources liées au domaine de la tâche et exclut celles qui sont confidentielles.

Après votre envoi, une courte note indique où la tâche a été déplacée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lundi. » Une réponse qui promet simplement de faire le travail, comme « Je vous l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche à partir de son titre ou du destinataire, y compris dans Plus tard et dans Fait.

**Pour vous** affiche d’abord les éléments en retard ou dus d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau et le reste. Dans chaque groupe, les plus récents apparaissent en premier. Une tâche conserve sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les éléments en retard ou dus d’ici demain apparaissent en premier, puis les plus récents. La barre latérale conserve le même ordre.

Après les tâches bientôt dues viennent celles qui comptent le plus. Celles qui perdent leur intérêt apparaissent en dernier. Votre Machine évalue leur importance à partir de ce qu’elle sait déjà : leur impact, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer et aucun coût supplémentaire lié à l’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un de vos objectifs apparaît avant les autres tâches qui ne sont pas bientôt dues, avec la mention **Aide :** suivie de l’objectif.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais considérées comme en retard. Si un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’une journée, avec **Annuler**. Sinon, elle attend que vous la marquiez comme terminée.

Si un message indique que le travail a été fait avant le premier avis prévu, la tâche se ferme avec **Annuler** et l’avis est annulé.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il n’y en a pas ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble simplement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son auteur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique l’étape en question avec **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

C’est également le cas après que vous avez renvoyé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique qui doit encore répondre et propose le bouton **Rédiger une relance** : un court brouillon que vous pouvez vérifier et envoyer. Son résumé précédent se trouve sous **Détails**.

Lorsqu’une tâche porte sur un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement en affichant le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat avec ce qui a été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre propre partie d’un échange est toujours en attente, la tâche réapparaît et l’explique.

Si la réponse de l’autre personne figure déjà dans une autre tâche, par exemple une réponse à un message que vous lui avez envoyé, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Une même réponse ne crée ainsi qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans ses messages, par exemple un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît, alors qu’il n’y était pas lorsque la tâche est passée en attente, votre Machine le vérifie de la même manière avant de fermer la tâche. Elle ne fait que lire la page comme n’importe quel visiteur et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible à ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Il n’y a pas de nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, par exemple envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, bientôt dues et dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles que l’attente risque d’aggraver, de celles que vous avez promises et de celles qui contribuent à un objectif, sauf si elles perdent leur intérêt. **Tout écarter** marque toutes les tâches de Plus anciennes comme non nécessaires après une confirmation, comme le fait **Pas nécessaire** pour chaque tâche séparément, avec **Annuler**. Une nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine pose une fois la question **Toujours utile ?**. **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve, et elle ne posera plus jamais la question. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard, et son nombre sur l’icône de l’application ainsi que dans le récap du matin cesse d’être comptabilisé. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet resté inactif et sans tâche ouverte peut générer une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se met en veille et votre liste reste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique et affiche **Vérifier maintenant**.

**Tout**, **Travail** et **Perso** en haut de la barre latérale permettent d’afficher toutes les tâches ou un seul type. Votre téléphone et votre ordinateur conservent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à l’affichage précédent. Une alerte concernant votre Machine elle-même, comme le redémarrage continu d’un composant, ne relève ni du Travail ni du Perso et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre vue : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir, ainsi que son contenu, par exemple **Récap d’hier soir** · 12 terminées, 3 ouvertes. Touchez-la pour relire ce récap et utiliser **Copier** pour le coller où vous voulez. Une fois ouvert ou fermé en touchant son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent à cet endroit, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés dans une ligne portant leurs noms, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec leur nombre pour les afficher tous, y compris ceux dont le nom n’est pas visible. Trois éléments ou moins restent affichés séparément. Une limite d’utilisation, **Vous attend** et les autres avis ne sont jamais regroupés.

En l’absence d’un récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche le nom de celui-ci sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de le modifier ou de le supprimer. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, permet de déplacer une tâche vers votre autre domaine. Les sources qu’elle peut consulter et les éléments qu’elle peut envoyer sont déplacés avec elle. **Annuler**, dans la note, permet de la remettre à son emplacement initial.

Lorsqu’une tâche a besoin de votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle y est déplacée automatiquement et le travail reprend. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge avant que vous ne touchiez le bouton. Une tâche créée sans choisir Travail ou Perso est déplacée automatiquement dès que son domaine est identifié. En attendant, elle n’est associée ni à Travail ni à Perso et reste privée.

Une tâche peut toujours consulter les messages dont elle provient. Lorsqu’elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso compte comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise, tandis qu’une tâche qui concerne votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, relève de Perso dès le départ.

Une tâche professionnelle qui arrive sur un compte personnel, comme un message d’un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, relève de Travail dès le départ.

Une tâche que vous avez déplacée ou placée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où la tâche apparaît et avec qui elle est partagée, mais pas où sa réponse est envoyée : celle-ci est toujours envoyée dans la conversation d’origine, même après un déplacement, sauf si vous choisissez une autre méthode.

Une telle tâche Perso répond toujours depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans une Fleet Travail ni dans le Graph d’équipe.

Lorsque deux tâches ou plus sont en attente, **Passer en revue** dans l’en-tête de Pour vous les parcourt une par une, dans l’ordre de la liste, avec chaque brouillon affiché en entier et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le parcours, Entrée envoie ce qui est affiché, `C` demande des modifications, `D` marque la tâche comme faite, `S` la met en attente, `N` la marque comme non nécessaire, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le parcours. Chaque bouton indique son raccourci clavier. Le bouton précise le temps nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** affiche une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions. Appuyez sur Entrée pour continuer pendant la réécriture. Lorsque le nouveau brouillon est prêt, il réapparaît à la fin du parcours, avec la mention **Nouveau brouillon**.

Si une modification est proposée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** permet de donner votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le nombre d’éléments envoyés ou fermés et de tâches toujours en préparation est indiqué.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent dans un délai d’environ 15 secondes. Elle vérifie les nouveaux messages dès que 40 messages sont en attente ou que le plus ancien message d’une personne est en attente depuis 15 minutes. Les newsletters, notifications et reçus sont inclus lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues. Les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30 pour que vos tâches soient prêtes avant le récap du matin. Sous Connexions, l’état des vérifications indique « Suspendues pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent comme d’habitude jusqu’à ce que vous vous absentiez pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lance immédiatement une vérification de toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour afficher les vérifications, avec **Détails**, qui ouvre la page Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut : vous verrez ce que la dernière vérification a lu et ce qui en a résulté, avec **Vérifier maintenant**. Cet emplacement indique aussi quand une vérification est en cours, a échoué ou est en retard. Vous pouvez également poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé parmi toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà présentes dans votre liste ne changent pas. Lorsqu’une nouvelle tâche est mise en attente jusqu’à un moment plus opportun, par exemple le récap du matin, la ligne indique jusqu’à quand : « 1 tâche mise en attente jusqu’à demain 08:30 ».

Touchez la ligne pour voir chaque fil de discussion par e-mail, conversation de chat et notification, avec l’icône de sa source : l’auteur, l’objet ou les premiers mots, puis la nouvelle tâche ou la raison pour laquelle rien n’était nécessaire, comme « Vous étiez en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’a donné qu’une explication vague. Touchez un élément pour le lire avec le contexte de la conversation.

Les 10 premiers éléments sont affichés. Touchez le bouton situé dessous pour voir la suite. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans cette conversation. Une notification Android concernant un message déjà répertorié n’apparaît qu’une fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que The Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre une tâche en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique à qui est destiné le message de chat. Pour un groupe, son nom et sa taille sont affichés en premier, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Dans un fil Slack de groupe, le canal apparaît sous **Où**. Dans un chat privé, c’est la personne qui est affichée.

Lorsqu’une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme terminée la dernière tâche ouverte marque également la conversation comme terminée. Rouvrir la tâche rétablit la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous marquiez le chat lui-même comme terminé. Mettre une tâche en attente ne met jamais la conversation en attente.

**Demander des modifications** indique ce qu’il faut changer : la façon de procéder ou, lorsqu’un brouillon est prêt, les changements à y apporter. Si vous laissez votre texte inachevé, il vous attendra à votre retour. **Annuler** le supprime.

Après avoir touché **Enregistrer les modifications**, la tâche reste à sa place et affiche son brouillon actuel, estompé et laissé ouvert comme vous l’aviez quitté. Votre demande apparaît à l’endroit où vous l’avez saisie, sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon est conservé et une brève explication s’affiche.

Un brouillon prêt peut proposer **Autre approche** en dessous. Ouvrez-le pour lire le second brouillon ou gardez le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** indique que la tâche est traitée. Sur un ordinateur, le bouton apparaît avec les autres lorsqu’il y a assez de place sur une ligne. Sur un téléphone, il est visible sur une tâche prête sans brouillon ou sur une tâche qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et le message affiche **Annuler**. Faites glisser le message pour le fermer ou faites-le glisser hors de l’écran avec la souris. La modification est conservée.

Vous avez fait le nécessaire ailleurs, par exemple en répondant dans Gmail ou Slack ou en assistant à une réunion ? Pendant une journée après avoir touché **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre propre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez assisté avec elles, dans les comptes associés à Travail ou Perso. Ces éléments ne sont pas affichés dans la tâche. Ils sont inclus dans votre [export des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour que la tâche soit faite autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si votre Machine n’a pas pu modifier un élément, comme une échéance, elle vous le dit.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient selon une fréquence définie](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez préciser pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Le titre que vous choisissez est conservé.

**Rouvrir** rétablit une tâche fermée. Elle réapparaît aussi automatiquement lorsqu’un nouvel élément survient, comme un nouveau message de la personne concernée, mais pas lorsque vous lui répondez. La tâche indique alors qu’elle a été rouverte et est classée comme nouvelle. Son chat reprend là où vous l’aviez laissé, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement fournies sur la facture. Les factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée, ne deviennent pas des tâches. Si un e-mail ultérieur indique que la facture a été payée, par exemple si l’expéditeur confirme avoir reçu votre paiement, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant une journée.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à envoyer avant une réunion, se ferme automatiquement une fois ce délai passé. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant une journée.

Avant qu’un message ou un transfert destiné à quelqu’un soit marqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les discussions de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si une personne a été sollicitée et a répondu oui, elle se ferme automatiquement. **Annuler** permet de la rétablir pendant une journée.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un message plus récent change les plans, par exemple si une fête est déplacée ou une réservation annulée, The Machine met à jour ses tâches automatiquement. Une tâche toujours pertinente s’adapte au nouveau plan. Si rien ne reste à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » suivi de la raison, et **Annuler** permet de la rétablir pendant une journée.

Lors de vos premières tâches, un court conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Un conseil disparaît définitivement lorsque vous utilisez son bouton ou que vous appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de la page Tâches et indique qui attend depuis le plus longtemps votre réponse. Votre réponse est préparée en premier pour être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, l’organisation s’il y en a une (pas uniquement parce que quelqu’un y travaille), le projet, Travail ou Perso et la date de création. Touchez un nom pour ouvrir sa page dans le Graph.

Le nom d’une personne ou d’une organisation est accompagné de sa photo ou de son logo si le Graph en contient un, sinon de ses initiales. Un logo difficile à lire en petit, par exemple blanc sur fond transparent ou sous forme de mot-symbole large, est remplacé par l’initiale.

Une ligne discrète indique parfois ce qui est inconnu, par exemple « Dernier contact par e-mail il y a 12 jours ; rien depuis ». Elle apparaît lorsque le dernier échange avec cette personne remonte à longtemps ou reste sans réponse. Elle indique aussi les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de faire des suppositions.

Si un canal non connecté est mentionné, **Connecter** à côté de son nom permet d’établir la connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre et indique en dessous comment elle s’est terminée, par exemple « Fait : Sam a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il est issu et affiche le logo du service concerné. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat s’ouvre comme une conversation dans laquelle vous pouvez répondre, avec un champ de saisie, tandis qu’un e-mail s’ouvre dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo du service auquel il est destiné, pour que vous sachiez tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsqu’un brouillon s’appuie sur la contribution d’une personne ailleurs, comme la suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « Selon Sam dans #ops ». Touchez-la pour lire le message. Cette ligne disparaît lorsqu’une mise à jour remplace le brouillon.

Une conversation de chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche en un seul fil, du plus ancien au plus récent : les messages qui précèdent celui concerné par la tâche, puis les réponses qui le suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages liés à la tâche portent la mention « Cette tâche » et sont ouverts dans la conversation, dans un chat comme dans un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, affiche les anciens messages. Dans un e-mail, le reste du fil est replié au-dessus et en dessous du message. **Retour à la tâche**, accessible depuis le menu **⋮** avec une flèche de retour, ferme la conversation et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre sur le même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses apparaissent sous forme de liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire un e-mail et le faire défiler pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les tableaux larges.

Un message s’ouvre de la même manière depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte alors la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, Cci ou une autre adresse de réponse. Si rien n’est à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche également les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou ouvrir dans l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et le domaine de la tâche (touchez l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Touchez le titre pour ouvrir le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie au dernier message que vous avez envoyé à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel élément. La création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée selon la personne concernée et le sujet. Elle retrouve également l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez la tâche avant de l’ajouter : votre texte et vos choix seront conservés pour la prochaine fois, mais pas les fichiers. **Supprimer** dans le message les supprime.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon une fréquence définie. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, d’un message Slack, Teams, WhatsApp, Telegram ou de tout autre message auquel The Machine a accès. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur un téléphone, touchez l’appareil photo à côté pour prendre une photo. Jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez vous contenter d’ajouter des fichiers : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo s’affiche en petit. Touchez-la pour l’agrandir.
