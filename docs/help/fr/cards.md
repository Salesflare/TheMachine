---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre intervention, prête à être validée. Découvrez ce que signifie chaque partie d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: aee5e2085e3da453
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement si quelque chose nécessite votre intervention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Un chat auquel vous avez déjà répondu, une conversation avec le support que votre équipe prend en charge ou une proposition que personne n’a demandée restent généralement en dehors de votre liste.

## Où se trouvent les tâches

La page **Tâches** les regroupe :

- **Tout juste fait** : en haut de la liste, une dernière étape que vous avez confirmée, comme un formulaire ou un problème, a été effectuée pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant un jour maximum. Votre téléphone en est également informé.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par les échéances prévues d’ici demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de le mettre en œuvre), **Vous attend** (une décision ou une réponse de votre part est d’abord nécessaire ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seule avez, comme un prix, un fait ou un choix, une ligne sous le titre l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indiquant qu’il n’y a qu’à lire, sans rien à faire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : ce que vous avez promis et ce que d’autres personnes vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date à laquelle elles ont été terminées, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Parfois, une tâche préparée comporte une courte note sur un choix fait par votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou découvrir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources associées au domaine de la tâche et exclut les sources gardées privées.

Après votre envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lun. ». Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. Tâche toujours ouverte. » **Ouvrir** permet d’y accéder. La recherche trouve une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

**Pour vous** affiche d’abord les tâches en retard ou dont l’échéance est prévue d’ici demain, puis les questions de votre Fleet, les suivis d’un tableau, et enfin le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois qu’elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou dont l’échéance est prévue d’ici demain apparaissent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches dont l’échéance approche viennent celles qui comptent le plus. Celles qui perdent leur raison d’être apparaissent en dernier. Votre Machine évalue leur importance en fonction de ce qu’elle sait déjà : l’importance du sujet, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et les conséquences d’une attente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux apparaît avant les autres tâches sans échéance imminente, avec **Contribue à :** et l’objectif indiqué en dessous.

**Semble fait** signifie que votre Machine a trouvé un signe indiquant que le travail est terminé. Tant qu’elle est encore ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais marquées en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement au bout d’un jour, avec **Annuler**. Sinon, elle attend que vous appuyiez sur **Marquer comme fait**.

Si un message indique que le travail a été effectué avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » L’expéditeur est identifié par sa propre adresse, jamais par le nom qu’il a utilisé. Votre Machine vérifie ce type de message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de l’expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple pour une vérification ou une réponse, indique **En attente de :** avec l’étape concernée. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la réactive.

C’est également le cas après que vous avez répondu par une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique toujours qui doit répondre et propose le bouton **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Le récapitulatif précédent se trouve sous **Détails**.

Ouvrez la conversation à partir de la ligne indiquant la source de la tâche pour rédiger votre propre relance. Une fois celle-ci envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si c’est vous qui deviez répondre, la tâche peut passer à **Fait** une fois la réponse reçue. Une réponse qui promet seulement de faire le travail laisse la tâche ouverte.

Quand une tâche concerne un résultat attendu d’une autre personne, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat. Elle se ferme ensuite automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de relancer la personne, la tâche réapparaît avec **Rédiger une relance**. Pour modifier ce qui est considéré comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui avait été convenu dans le fil de discussion, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent, et indique ce qu’elle a vérifié. Si quelque chose diffère, si la personne n’a pas attendu votre accord ou si votre part d’un échange est toujours en cours, la tâche réapparaît et l’indique.

Si la réponse de la personne figure déjà sur une autre tâche, par exemple une réponse à son message, la tâche en attente se ferme à la place et renvoie vers l’autre tâche, avec **Annuler**, afin qu’une seule réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom figurera, votre Machine consulte cette page au moment de relancer la personne. Si le résultat y apparaît, alors qu’il n’y figurait pas au début de l’attente, la tâche est vérifiée de la même façon avant sa fermeture. Votre Machine se contente de consulter la page, comme le ferait n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte à nouveau la page le lendemain matin de l’échéance. Dans les autres cas, la tâche revient comme avant, avec la mention « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, afin que les nouvelles tâches soient prioritaires après quelques jours d’absence. Il n’y a rien de nouveau si aucun nouveau message n’a été reçu et si vous n’avez rien fait sur la tâche, comme envoyer un message dans le chat, la modifier ou la mettre en attente. Le simple fait de la consulter ne compte pas.

Les tâches urgentes, celles dont l’échéance approche et celles dont l’envoi est en cours restent dans Pour vous. Les tâches importantes, celles qui empirent si l’on attend, celles que vous avez promises et celles qui contribuent à un objectif y restent également, sauf si elles perdent leur raison d’être. **Tout écarter** marque toutes les tâches de Plus anciennes comme inutiles après une seule confirmation, comme le fait **Pas nécessaire** pour chaque tâche, avec **Annuler**. Toute nouveauté sur une tâche la fait revenir dans Pour vous.

Une tâche à laquelle personne n’a touché pendant une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne sera plus posée. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet devenu inactif sans tâche ouverte peut donner lieu à une tâche proposant une prochaine étape précise, dans la limite de trois par semaine. Consultez [Projets](projects.md).

Quand rien ne nécessite votre intervention, votre Machine fait une pause et votre liste reste vide. Pendant une vérification, elle se réveille et vous l’indique. Si une vérification a échoué ou est en retard, une ligne le précise, avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso**, en haut de la barre latérale, permettent d’afficher toutes les tâches ou un seul type. Votre téléphone et votre ordinateur utilisent le même filtre. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui ne cesse de redémarrer, n’est ni Travail ni Perso et apparaît uniquement dans Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre filtre : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le titre de votre dernier récap du matin ou du soir et ce qu’il comptabilise, par exemple **Récap d’hier soir** · 12 tâches terminées, 3 ouvertes. Touchez-la pour relire le récap, avec **Copier** pour le coller où vous voulez. Une fois ouvert ou après avoir touché son **×**, il reste affiché sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires apparaissent là-haut, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés sur une ligne avec leurs noms, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec le nombre d’éléments pour les afficher tous, y compris ceux dont le nom ne tient pas. Trois éléments ou moins s’affichent séparément. Une limite d’utilisation, **Vous attend** et les autres avis ne sont jamais regroupés.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui est toujours en cours, pour Travail et Perso ou uniquement pour le filtre sélectionné.

Une tâche associée à un projet affiche son nom sous son titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de modifier ou de retirer le projet. Consultez [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, permet de déplacer une tâche vers votre autre domaine. Les sources qu’elle peut lire et depuis lesquelles elle peut envoyer des messages changent également. **Annuler**, dans la note, permet de la remettre à son emplacement précédent.

Lorsqu’une tâche doit passer dans votre autre domaine pour continuer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et se poursuit. Sinon, elle affiche **Déplacer vers Travail** et rien ne bouge tant que vous n’appuyez pas dessus. Une tâche créée par vos soins sans sélectionner Travail ou Perso se déplace automatiquement une fois que votre Machine a identifié le domaine approprié. En attendant, elle n’appartient ni à Travail ni à Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez définie comme Perso est considérée comme Perso. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche qui concerne votre vie personnelle, par exemple un message de votre famille envoyé à votre adresse professionnelle, est considérée comme Perso dès le départ.

Le travail qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est considéré comme Travail dès le départ.

Une tâche que vous avez déplacée ou placée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où une tâche apparaît et avec qui elle est partagée, jamais où elle envoie sa réponse : celle-ci est toujours envoyée là où se trouve la conversation, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche Perso de ce type répond toujours depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque vous avez au moins deux tâches en attente, **Passer en revue**, dans l’en-tête de Pour vous, les traite une par une, dans l’ordre de la liste, avec chaque brouillon affiché en entier et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` démarre le traitement, Entrée envoie ce qui est à l’écran, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule et Échap arrête le traitement. Chaque bouton indique son raccourci clavier. Le bouton indique aussi la durée nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** ouvre une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions, et Entrée permet de passer à la suite pendant la réécriture. Une fois le nouveau brouillon prêt, il réapparaît à la fin du traitement avec la mention **Nouveau brouillon**.

Si une modification est suggérée sous la zone de saisie, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question est également incluse dans le traitement : **Répondre** permet d’envoyer votre réponse. Les tâches encore en préparation s’ajoutent dès qu’elles sont prêtes. À la fin, le récapitulatif indique ce qui a été envoyé ou fermé, et ce qui est toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en une quinzaine de secondes. Elle vérifie les nouveaux messages dès que 40 messages sont en attente ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. La section Vérifications, sous Connexions, indique « Suspendues pour la nuit, reprise à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’application, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous vous soyez absentée pendant une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour l’afficher avec **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut : la dernière vérification indique ce qui a été lu et ce qui en a résulté, avec **Vérifier maintenant**. Cette ligne indique également quand une vérification est en cours, a échoué ou est en retard. Vous pouvez aussi le demander dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification ayant lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Cette ligne ne concerne que cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est reportée à un meilleur moment, par exemple au récap du matin, la ligne précise jusqu’à quand : « 1 tâche reportée à demain, 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mails, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle le message n’en nécessitait pas, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Aucun motif ne s’affiche si la vérification n’a fourni qu’une raison vague. Touchez un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent ; touchez le bouton en dessous pour voir le reste. Le nombre après un nom, par exemple (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà dans la liste n’apparaît qu’une seule fois. La ligne reste affichée pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails envoyés par The Machine, comme votre récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche sa prochaine étape, par exemple **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre une tâche en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique où le message de chat sera envoyé. Si le destinataire est un groupe, son nom et sa taille s’affichent d’abord, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Dans un fil Slack appartenant à un canal, le nom du canal apparaît sous **Où**. Dans un chat privé, le nom de la personne s’affiche.

Lorsqu’une tâche est liée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme faite la dernière tâche ouverte marque également la conversation comme faite. Rouvrir la tâche réactive la conversation. Un chat reste dans la Boîte de réception jusqu’à ce que vous le marquiez lui-même comme fait. Mettre une tâche en attente ne met jamais la conversation en attente.

**Demander des modifications** vous invite à préciser quoi changer : la façon de procéder ou, une fois le brouillon prêt, ce qu’il faut modifier dans celui-ci. Si vous commencez à saisir une modification sans la terminer, elle sera là à votre retour. **Annuler** l’efface.

Après avoir appuyé sur **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert tel que vous l’avez laissé. La zone de saisie se ferme et vos instructions apparaissent sous **J’applique vos modifications…**. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon est conservé avec une brève explication.

Un brouillon prêt à être envoyé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le deuxième brouillon ou conserver le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le deuxième brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur un ordinateur, ce bouton apparaît avec les autres lorsque la place le permet sur une ligne. Sur un téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question ; sinon, il se trouve en haut de **…**. La tâche quitte immédiatement la liste, avec **Annuler** dans le message. Faites glisser le message pour le fermer, ou faites-le glisser hors de l’écran avec la souris. La modification est conservée.

Vous avez effectué la tâche ailleurs, par exemple en répondant dans Gmail ou Slack ou en participant à une réunion ? Pendant un jour après avoir appuyé sur **Marquer comme fait**, votre Machine associe ce que vous avez fait ailleurs à la tâche : votre propre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion avec elles à laquelle vous avez participé, sur les comptes de son domaine Travail ou Perso. Cela ne s’affiche pas sur la tâche. Ces informations font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour terminer la tâche autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, comme la mise en attente et sa durée. Si votre Machine n’a pas pu modifier un élément, par exemple une échéance, elle vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient régulièrement](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom** sous **Détails** pour le modifier, ou demandez-le dans le chat de la tâche, par exemple « Renomme-la en… ». Votre titre est conservé.

**Rouvrir** réactive une tâche fermée. Elle revient également d’elle-même lorsqu’un nouvel événement se produit, comme un nouveau message de la personne concernée, mais pas lorsqu’il s’agit de votre propre réponse. La date de son retour s’affiche et elle est classée comme une nouvelle tâche. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement fournies. Les factures payées automatiquement, comme un prélèvement automatique ou une carte enregistrée, ne deviennent pas des tâches. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur confirmant la réception de votre paiement, la tâche se ferme automatiquement. **Annuler** permet de la réactiver pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure précise, comme une confirmation à obtenir avant une réunion, se ferme automatiquement une fois cette heure passée. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la réactiver pendant un jour.

Avant d’indiquer qu’un message ou un transfert à quelqu’un est prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les chats de groupe, et attend que Slack les ait lus. Si un message ultérieur montre que le travail est déjà terminé, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la réactiver pendant un jour.

Si une autre personne a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente avec le message « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer votre brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête est déplacée dans un autre lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours utile suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » avec la raison, et **Annuler** permet de la réactiver pendant un jour.

Lors de vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Une astuce disparaît définitivement lorsque vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend depuis le plus longtemps votre réponse. Le brouillon de cette réponse est préparé en premier afin qu’il soit prêt à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique les personnes concernées, leur organisation si la tâche porte sur celle-ci (et non simplement parce qu’une personne y travaille), le projet, Travail ou Perso, ainsi que la date de réception. Touchez un nom pour ouvrir sa page dans le Graph.

Les noms et les organisations affichent leur photo ou leur logo si le Graph en possède un, et leurs initiales sinon. Un logo difficile à lire en petit, comme du blanc sur fond transparent ou un logotype très large, est remplacé par l’initiale.

Parfois, une discrète ligne indique ce qui n’est pas connu, par exemple « Dernier contact il y a 12 jours par e-mail ; rien depuis ». Elle apparaît lorsque le dernier échange avec la personne remonte à longtemps ou reste sans réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine précise ce qu’elle ne sait pas au lieu de faire des suppositions.

Lorsqu’elle indique un canal qui n’est pas connecté, **Connecter** à côté permet d’ouvrir cette connexion.

Un titre indique ce qu’il faut faire et ne change que si cette tâche change. Une tâche terminée garde son titre, avec la façon dont elle s’est terminée en dessous, par exemple « Fait : Sam l’a signée mardi ».

Une ligne discrète au-dessus du brouillon indique le message dont il provient, avec le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement dans la zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination pour que vous voyiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une contribution faite ailleurs, comme une suggestion d’un collègue sur Slack, une ligne le précise, par exemple « Basé sur le message de Sam dans #ops ». Touchez-la pour lire le message. Elle disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) apparaît sous la forme d’une seule conversation, du plus ancien au plus récent : les messages précédant celui associé à la tâche et les réponses qui suivent. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans leur vue, dans un chat et dans un fil d’e-mails. **Afficher les messages précédents**, ou faire défiler vers le haut, permet d’afficher les anciens messages. Les autres messages du fil d’e-mails sont repliés au-dessus et en dessous du message concerné. **Retour à la tâche**, signalé par une flèche de retour dans le menu **⋮**, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans la réponse ou déposez des fichiers dans la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre à cet emplacement et au même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses sont affichés sous forme de liens, jamais comme du texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant le chargement de ses images.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeurs et les grands tableaux.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » (ou « Nouveaux messages »).

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail auquel il est arrivé. Sur Android, il s’ouvre dans l’application Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses Cc complètes, Bcc ou une adresse de réponse différente. Si rien n’est à ajouter, aucune information supplémentaire ne s’affiche.

Une réponse dans un fil Slack affiche également les messages précédant le début du fil. **Ouvrir dans Slack**, ou l’application associée au message, se trouve dans le menu **⋮**.

**Détails** indique le nom, le projet et le domaine de la tâche (touchez un élément pour le modifier), votre dernière note et le résultat d’un agent de codage. Touchez son titre pour ouvrir le chat. Une tâche terminée reste concise ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » renvoie vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur un ordinateur, **+** sur un téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. La création d’une tâche n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est affectée au domaine correspondant aux personnes et au sujet concernés. Elle retrouve également l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez la fenêtre avant d’ajouter la tâche, le texte et les options choisies seront là la prochaine fois ; les fichiers ne sont pas conservés. **Supprimer** dans le message les efface.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », également dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient régulièrement. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez les personnes ou les entreprises concernées, jusqu’à 5.
- Icône de message : associez le message concerné, qu’il s’agisse d’un e-mail, de Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers dans le formulaire. Sur un téléphone, l’icône d’appareil photo à côté permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Les fichiers peuvent suffire : elle crée la tâche à partir d’un PDF ou d’un fichier texte. Une photo apparaît sous forme de petite image. Touchez-la pour l’afficher en taille réelle.
