---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié avant que vous approuviez cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1ac3e7b90b2d774d
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vérifiez et payez au moment de passer commande.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le contenu : vous le vérifiez avant tout envoi.

Remplir un formulaire ou suivre un assistant de configuration est plus rapide : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code, et s’arrête avant un clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent cette page en direct, même entre les étapes, jusqu’à ce qu’elle ait terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en plus grand, avec **Arrêter** : un seul clic interrompt immédiatement cette exécution.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la demande a déjà été traitée, la tâche l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans les informations personnelles de qui que ce soit. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Paramètres > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence échouent sur trois tâches d’affilée, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne maintenant ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est préparée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant**.
- Pour deux e-mails ou plus dans une même tâche, un bouton dans son chat vous permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- Choisissez **Demander des modifications** dans la même fenêtre, indiquez ce qu’il faut modifier et votre Machine prépare un nouveau brouillon.
- Une réponse concerne le dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui confirme une action, comme envoyer, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. Confirmer une étape ne débloque pas les autres : la tâche ne se termine que lorsque toutes les étapes sont terminées.
- La tâche et son chat indiquent ce qu’une telle étape envoie avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son heure, ses invités et précise si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un créneau : votre Machine consulte vos réunions pour ces jours-là avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche attend dans **Pour vous**, sous **Préparée**. La liste indique une seule fois que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans brouillon ni résultat parce que votre Machine a besoin de vous, par exemple pour une décision, une information manquante, une connexion ou un choix, la tâche indique plutôt **Vous attend**, avec une ligne précisant ce dont elle a besoin. C’est aussi le cas si votre Machine s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. La tâche n’indique qu’un brouillon a été envoyé qu’une fois qu’il l’a été.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans son prix, indique aussi **Vous attend** : la question s’affiche sur sa ligne et le bouton **Répondre** permet d’y répondre. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante et la tâche repasse à **Préparée**.
- Une réponse provisoire qui ne fait que promettre de s’occuper du travail (« Je reviens vers vous avec le devis ») indique **Vous attend** : « Réponse provisoire prête. Il reste à envoyer le devis. » **Envoyer** reste le premier bouton, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. S’il y a un point qui pourrait encore être amélioré, sa ligne l’indique : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, affiche le reste. **Vérifier et envoyer** affiche toujours le texte en entier.

Selon la source, votre Machine peut envoyer un e-mail, un message direct Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion précise ce qu’elle permet d’envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour mettre en gras, `Ctrl I` pour mettre en italique et `Ctrl K` pour ajouter un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est ajouté en texte brut, sans ses couleurs ni ses images.
- Si le formatage ne peut pas être conservé dans un e-mail, il est supprimé et le message affiche le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge le formatage.

## Si elle ne peut pas le faire

- « Impossible d’envoyer depuis cet écran. » signifie que vous devez copier le brouillon avec **Copier le brouillon**, puis l’envoyer vous-même.
- Si **Vous attend** s’affiche sans qu’aucun élément puisse encore être envoyé, ouvert ou lu, le bouton **Répondre** s’affiche en premier : indiquez ce dont votre Machine a besoin pour qu’elle puisse continuer. Si une étape ne peut être réalisée que par vous, comme un paiement dans votre banque, le bouton **Marquer comme fait** s’affiche.
- **Attend votre aide** signifie que votre Machine a une question : choisissez **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche indique pourquoi.
- Vous avez posé plusieurs questions ? Chacune propose ses propres choix ou un champ de réponse court, parfois prérempli avec votre réponse précédente. **Répondre** envoie toutes les réponses à la fois.
- Quelqu’un vous a demandé des informations ou des fichiers ? Votre Machine prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Votre Machine vous la demande et ne prépare que ce qui peut être fait sans elle, par exemple une réponse qui confirme une date. Elle ne prépare pas une réponse qui dit seulement que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** demande autre chose. Pour une tâche bloquée, **Réessayer** s’affiche en premier, et **Détails** indique ce que votre Machine a essayé.
- La tâche est bloquée parce que l’exécution elle-même a échoué ? Après la mise à jour de votre Machine, elle réessaie cette tâche une fois automatiquement.
- Votre Machine relance automatiquement une exécution en échec au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou ce que vous écrivez dans son chat, ou que vous choisissiez **Réessayer**.
- Pendant la préparation, la tâche indique en une phrase simple ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle indique pourquoi et donne une estimation, par exemple « Démarre après la tâche en cours ».
- Une tâche que votre Machine prépare avant que vous le demandiez peut attendre pour économiser votre utilisation. Le bouton **Faire** reste affiché : appuyez dessus pour démarrer immédiatement, avant les autres tâches. Rien n’est envoyé sans votre accord. Si vous avez atteint la limite d’utilisation de votre forfait IA, le bouton Faire l’indique et la tâche démarre lorsque la limite est réinitialisée.
- Un site vous demande de vous connecter ? Appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** et connectez-vous dans le navigateur. Votre Machine reprend alors automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : elle vérifie d’abord à nouveau son navigateur. Si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Elle indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, le bouton **Connecter Slack** apparaît dans la tâche. Votre Machine reprend automatiquement une fois Slack connecté.
