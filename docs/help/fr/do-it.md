---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié avant que vous approuviez cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 357837e9032c6123
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en écrire un nouveau, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le contenu : vous le vérifiez avant tout envoi.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que la tâche soit terminée sur cette page. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, l’image s’ouvre en plus grand, avec **Arrêter** : un seul clic met immédiatement fin à cette exécution.

Avant une relance ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été prise en charge, elle vous le signale. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche complexe aboutit sur un site ou dans un processus, votre Machine enregistre les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Vous les trouverez dans **Paramètres > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence échouent pour trois tâches d’affilée, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais, ou jusqu’à ce que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse revient sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant**.
- S’il y a au moins deux e-mails dans une même tâche, un bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**. La dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le gras, les listes et les liens. Un message Slack ou un message de chat s’affiche en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut modifier et votre Machine reprend le brouillon.
- Une réponse répond au dernier e-mail de la conversation, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape ne débloque pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat vous montrent ce qu’une telle étape enverra avant que vous appuyiez dessus. Une invitation à une réunion affiche son titre, l’heure, les invités et indique si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : elle consulte vos réunions pour les jours concernés avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- En attendant votre accord, la tâche reste sous **Pour vous**, avec le statut **Préparée**. La liste indique aussi que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), le statut devient **Vous attend**, avec une ligne qui précise ce qu’il lui faut. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse apportée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement après son envoi.
- Un brouillon inutilisable en l’état, comme une proposition sans son prix, affiche aussi le statut **Vous attend** : la question apparaît sur une ligne et le bouton **Répondre** permet d’y répondre. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement de faire le travail (« Je vous enverrai le devis »), affiche le statut **Vous attend** : « Réponse d’attente prête. Il reste à faire : envoyer le devis. » Le bouton **Envoyer** reste en premier, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, une ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses trois premières lignes. Appuyez sur **Afficher plus**, ou sur le texte, pour voir la suite. **Vérifier et envoyer** affiche toujours le texte entier.

Elle peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article consacré à chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Il y a aussi des boutons pour les listes à puces et les listes numérotées.
- Un lien doit utiliser une adresse qui commence par https://. Le texte collé est inséré en texte brut, sans ses couleurs ni ses images.
- Le formatage incompatible avec l’envoi d’un e-mail est d’abord supprimé, et le message vous montre le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge le formatage.

## Quand elle ne peut pas le faire

- « Impossible d’envoyer depuis ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Si le statut est **Vous attend** et qu’aucun élément ne peut encore être envoyé, ouvert ou consulté, le bouton **Répondre** s’affiche en premier : dites-lui ce dont elle a besoin pour qu’elle puisse continuer. Si seule vous pouvez effectuer une étape, comme un paiement dans votre banque, le bouton **Marquer comme fait** s’affiche.
- **Attend votre aide** signifie qu’elle a une question : utilisez **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche explique pourquoi.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres choix ou un champ court, parfois prérempli avec votre dernière réponse. **Répondre** envoie toutes vos réponses à la fois.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Elle vous la demande et ne prépare que ce qui peut être fait sans elle, comme une réponse pour confirmer une date. Elle ne prépare pas une réponse qui se contente de promettre qu’elle arrivera.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** s’affiche en premier, et **Détails** indique ce qu’elle a essayé.
- La tâche est bloquée parce que l’exécution a échoué ? Après une mise à jour de votre Machine, elle réessaie cette tâche une fois automatiquement.
- Elle réessaie automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre message dans son chat, ou que vous appuyiez sur **Réessayer**.
- Pendant la préparation, la tâche indique en quelques mots ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle indique pourquoi et donne un délai approximatif, par exemple « Démarre après la tâche en cours ».
- Une tâche préparée par votre Machine avant que vous ne la demandiez peut attendre pendant qu’elle économise votre quota. Le bouton **Faire** reste affiché : appuyez dessus pour la démarrer tout de suite, avant les autres. Rien n’est envoyé sans votre accord. Si la limite d’utilisation de votre forfait IA est atteinte, Faire vous le signale et la tâche démarre dès que la limite est réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter depuis celui-ci. Elle reprend ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine consulte d’abord de nouveau son navigateur. Si le site y demande toujours une connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche précise ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** s’affiche dans la tâche. Elle reprend automatiquement une fois Slack connecté.
