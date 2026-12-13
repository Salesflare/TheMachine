---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié avant que vous approuviez l’étape correspondante.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 3d5879ed8dee3e35
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en écrire un nouveau, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Chaque bouton sert uniquement à préparer le travail : vous le vérifiez avant tout envoi.

Le remplissage d’un formulaire ou le parcours d’un assistant se fait plus rapidement : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à la fin de l’opération sur cette page. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, l’image s’affiche en plus grand, avec **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, votre Machine vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle vous le signale. Si votre Machine a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine enregistre les étapes sous forme de compétence, sans aucune donnée personnelle. Les tâches suivantes sur ce site utilisent ces étapes comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Paramètres > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une telle compétence échouent pour trois tâches de suite, votre Machine la désactive. Elle la réactive si une tâche ultérieure montre ce qui fonctionne désormais, ou si vous la réactivez vous-même.

## Rien n’est envoyé sans votre accord

- Une réponse est enregistrée comme brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant**.
- S’il y a au moins deux e-mails dans une tâche, un seul bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, et la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut modifier et votre Machine reprend le brouillon.
- Une réponse répond au dernier e-mail du fil de discussion, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape laisse les autres en attente : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat affichent ce qu’une telle étape va envoyer avant que vous la lanciez. Une invitation à un événement de l’agenda affiche son titre, l’heure, les invités et indique si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions prévues ces jours-là avant de proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche reste dans **Pour vous**, avec le statut **Préparée**. La liste précise une seule fois que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce que votre Machine a besoin de vous (pour prendre une décision, fournir une information manquante, vous connecter ou faire un choix), la tâche affiche plutôt **Vous attend**, avec une ligne indiquant ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement après son envoi.
- Un brouillon qui ne peut pas encore être utilisé, comme une proposition sans prix, affiche aussi **Vous attend** : la question apparaît sur sa ligne et **Répondre** permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que son statut repasse à **Préparée**.
- Une réponse d’attente, qui promet seulement que le travail sera fait (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. À faire : envoyer le devis. » **Envoyer** reste le premier bouton, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un élément peut encore être amélioré, une ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses trois premières lignes. **Afficher plus**, ou une pression sur le texte, affiche la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Votre Machine peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article de chaque connexion indique ce qu’elle permet d’envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Il y a aussi des boutons pour les listes à puces et les listes numérotées.
- Un lien doit commencer par https://. Le texte collé est ajouté en texte brut, sans ses couleurs ni ses images.
- Les mises en forme incompatibles avec l’e-mail sont d’abord supprimées, et le message affiche le résultat final. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il apparaît, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas la mise en forme.

## Si votre Machine ne peut pas le faire

- « Impossible d’envoyer depuis cet écran » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Si une tâche affiche **Vous attend** sans contenu pouvant être envoyé, ouvert ou lu pour le moment, elle propose **Répondre** en premier : dites-lui ce dont elle a besoin pour qu’elle puisse continuer. Si vous devez effectuer vous-même une étape, comme un paiement dans votre banque, elle propose **Marquer comme fait**.
- **Attend votre aide** signifie que votre Machine a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche vous indique pourquoi.
- Vous avez reçu plusieurs questions ? Chacune propose ses propres choix ou un champ de réponse court, parfois prérempli avec votre réponse précédente. **Répondre** envoie toutes vos réponses en même temps.
- Quelqu’un vous a demandé des informations ou des fichiers ? Votre Machine prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul pouvez fournir ? Votre Machine vous la demande et ne rédige que ce qui peut être envoyé sans elle, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui se contente de dire que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** affiche ce que votre Machine a essayé.
- Si la tâche est bloquée parce que l’exécution a échoué, votre Machine la relance automatiquement une fois après sa mise à jour.
- Votre Machine relance automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Pendant la préparation, la tâche indique ce que fait votre Machine dans une courte phrase, comme « Lecture des e-mails », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle indique pourquoi et donne une estimation, comme « Démarre après la tâche en cours ».
- Votre Machine garde les tâches prioritaires éligibles prêtes dans **Pour vous**, selon les limites d’utilisation. Quand vous ouvrez le tableau de bord, elle rédige d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait IA est atteinte, **Faire** vous l’indique et démarre une fois la limite réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. Votre Machine reprend ensuite automatiquement. Si elle ne le fait pas, appuyez sur **Continuer** : elle vérifie d’abord à nouveau son navigateur et, si le site affiche toujours l’écran de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Elle vous indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Votre Machine reprend automatiquement une fois Slack connecté.
