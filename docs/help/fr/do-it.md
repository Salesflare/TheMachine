---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié sans votre approbation.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: d7c9aa112632e5e3
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en écrire un nouveau, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Remplir un formulaire ou suivre un assistant est plus rapide : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant un clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que le travail soit terminé sur cette page. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, la page s’affiche en plus grand, avec **Arrêter** : une seule pression met fin à cette exécution immédiatement.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand elle réussit une tâche difficile sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : tout envoi ou paiement attend toujours votre accord. Ces compétences apparaissent dans **Paramètres > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches consécutives, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais, ou jusqu’à ce que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse revient sous forme de brouillon. **Vérifier et envoyer** l’ouvre, prêt à être modifié. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Pour deux e-mails ou plus dans une même tâche, un seul bouton dans le chat de la tâche permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois l’envoi effectué.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut modifier et votre Machine reprend le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation, ou votre demande dans le chat. La confirmation d’une étape ne débloque pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat indiquent ce qu’une telle étape enverra avant que vous appuyiez dessus. Une invitation d’agenda indique son titre, l’heure, les invités et si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un créneau : elle consulte vos réunions pour ces jours-là avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- En attendant votre approbation, la tâche reste sous **Pour vous**, avec l’état **Préparée**. La liste précise une fois que rien ne sera envoyé avant votre approbation. L’état **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche indique plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse apportée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement une fois l’envoi effectué.
- Un brouillon qui ne peut pas encore être utilisé, comme une proposition sans prix, affiche aussi **Vous attend** : la question apparaît dans la ligne et **Répondre** permet d’y répondre. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même ce qui manque pour que son état repasse à **Préparée**.
- Une réponse provisoire, qui promet seulement de faire le travail (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse provisoire prête. À faire : envoyer le devis. » **Envoyer** reste le premier bouton, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste à l’état **Préparée**. S’il y a un point à améliorer, la ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, affiche la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches conviennent, **Autre approche** sous le brouillon permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques changements sous le champ de texte. Appuyez sur l’un d’eux pour le demander immédiatement, comme si vous l’aviez saisi et enregistré. Pour demander autre chose, écrivez votre propre instruction. Aucune de ces actions n’envoie le message.

Elle peut envoyer un e-mail, un message direct Slack ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article de chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Il y a aussi des boutons pour les listes à puces et les listes numérotées.
- Un lien doit contenir une adresse qui commence par https://. Le texte collé est inséré en texte brut, sans couleurs ni images.
- Les mises en forme incompatibles avec l’e-mail sont supprimées avant l’envoi, et le message affiche son apparence finale. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il apparaît, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas la mise en forme.

## Quand elle ne peut pas le faire

- « Impossible d’envoyer ceci depuis cet écran. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Si **Vous attend** s’affiche et qu’aucun élément ne peut encore être envoyé, ouvert ou lu, la tâche propose **Répondre** en premier : indiquez ce dont elle a besoin pour qu’elle continue. Pour une étape que vous seul pouvez effectuer, comme un paiement dans votre banque, elle propose **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : répondez avec **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche en indique la raison.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres choix ou un champ court, parfois prérempli avec votre réponse précédente. **Répondre** envoie toutes les réponses ensemble.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle rédige la réponse avec les éléments trouvés et ne vous demande que le reste.
- Il manque quelque chose que vous seul possédez ? Elle vous le demande et ne rédige que ce qui peut être envoyé sans cet élément, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui se contente de dire que l’information suivra.
- **Réessayer** relance la tâche une fois. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** indique ce qu’elle a tenté.
- Si la tâche est bloquée parce que l’exécution a échoué, votre Machine la relance une fois après sa mise à jour.
- Elle relance automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Pendant la préparation, la tâche indique en une phrase simple ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche indiquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous en indique la raison et le délai approximatif, par exemple « Démarre après la tâche en cours ».
- Votre Machine garde prêtes les tâches prioritaires admissibles dans **Pour vous**, dans la limite d’utilisation disponible. Quand vous ouvrez le tableau de bord, elle rédige d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou que vous demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre une fois la limite réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. Elle continue ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine vérifie d’abord à nouveau son navigateur et, si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Elle continue automatiquement une fois Slack connecté.
