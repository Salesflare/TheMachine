---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié avant que vous approuviez cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 5972488806e67514
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez votre commande et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Remplir un formulaire ou suivre un assistant de configuration va plus vite : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que le travail soit terminé sur cette page. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en plus grand, avec **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la demande a déjà été traitée, la tâche l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche complexe aboutit sur un site ou dans un processus, votre Machine enregistre les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site les utilisent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Paramètres > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une telle compétence échouent lors de trois tâches consécutives, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne maintenant ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est préparée sous forme de brouillon. **Vérifier et envoyer** l’ouvre, prête à être modifiée ; elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant**.
- Pour deux e-mails ou plus dans une même tâche, un bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’apparaît comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut modifier et votre Machine refait le brouillon.
- Une réponse porte sur le dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. Confirmer une étape ne valide pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat indiquent ce qu’une telle étape enverra avant que vous appuyiez dessus. Une invitation d’agenda indique son titre, son horaire, ses invités et si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : elle consulte vos réunions pour les jours concernés avant de proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui où il a été rédigé.
- En attendant votre accord, la tâche reste dans **Pour vous**, sous **Préparée**, et la liste indique une fois que rien ne sera envoyé avant votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous, par exemple pour une décision, une information manquante, une connexion ou un choix, la tâche affiche plutôt **Vous attend**, avec une ligne indiquant ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. ») : **Faire** apparaît alors en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement une fois qu’il l’a été.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans prix, affiche aussi **Vous attend** : la question apparaît sur la ligne et **Répondre** permet d’y répondre. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même les informations manquantes pour que son statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement que le travail sera fait (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. À faire : envoyer le devis. » **Envoyer** reste le premier bouton et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, une ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, affiche le reste ; **Vérifier et envoyer** affiche toujours le brouillon en entier.

Quand deux approches conviennent, **Autre approche** sous le brouillon permet de lire la deuxième. **Utiliser ce brouillon** remplace le premier brouillon. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques changements sous le champ. Appuyez sur l’un d’eux pour le demander tout de suite, comme si vous l’aviez saisi puis enregistré. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces étapes n’envoie le message.

Elle peut envoyer un e-mail, un message privé Slack, ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article de chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Il y a aussi des boutons pour créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est ajouté en texte brut, sans ses couleurs ni ses images.
- La mise en forme qui ne peut pas être conservée dans un e-mail est d’abord supprimée, puis le message affiche le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il apparaît, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas la mise en forme.

## En cas de problème

- « Impossible d’envoyer depuis ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- **Vous attend**, lorsqu’aucun élément ne peut encore être envoyé, ouvert ou lu, vous invite d’abord à **Répondre** : indiquez ce dont elle a besoin et elle reprend son travail. Pour une étape que vous seul pouvez effectuer, comme un paiement dans votre banque, le bouton **Marquer comme fait** apparaît.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question ; la tâche en indique la raison.
- Vous avez été interrogé sur plusieurs points ? Chaque question propose ses propres choix ou un champ court, parfois prérempli avec votre réponse précédente. **Répondre** les envoie toutes en même temps.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul connaissez ? Elle vous la demande et ne rédige que ce qui peut être envoyé sans cette information, par exemple une réponse confirmant une date. Elle ne rédige pas une réponse qui dit seulement que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** demande autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** affiche ce qu’elle a tenté.
- Si la tâche est bloquée parce que l’exécution elle-même a échoué, votre Machine la relance une fois après sa mise à jour.
- Elle relance automatiquement une exécution échouée deux fois au maximum. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre réponse dans son chat, ou que vous appuyiez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple « Lecture de l’e-mail », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle en indique la raison et donne une estimation, par exemple « Démarrera après la tâche en cours ».
- Votre Machine garde les tâches admissibles prioritaires prêtes dans **Pour vous**, dans la limite de votre utilisation. Quand vous ouvrez le tableau de bord, elle prépare d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si vous avez atteint la limite d’utilisation de votre forfait IA, **Faire** vous l’indique et démarre lorsque la limite est réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. Elle reprend ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine vérifie d’abord de nouveau son navigateur et, si le site y affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Elle reprend automatiquement une fois Slack connecté.
