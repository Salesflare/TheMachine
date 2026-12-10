---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié tant que vous n’avez pas validé cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1da2e1807bbf406c
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations ou remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [rechercher des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez la commande et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en rédiger un nouveau, et **Rédiger** pour un document. Pour toute autre chose, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce qu’elle ait terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’ouvre en plus grand, avec **Arrêter** : appuyez une fois pour arrêter immédiatement cette exécution.

Avant de répondre ou de transférer la tâche, elle vérifie s’il y a de nouvelles réponses, y compris de la part d’un collègue. Si la tâche a déjà été traitée, elle vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers cet élément.

Quand elle réussit une tâche complexe sur un site ou dans un flux de travail, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site peuvent s’en servir de guide, mais jamais d’autorisation : l’envoi et le paiement attendent toujours votre accord. Ces compétences apparaissent dans **Paramètres > Compétences** sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches consécutives, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est préparée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Il est envoyé uniquement lorsque vous appuyez sur **Envoyer maintenant**.
- S’il y a au moins deux e-mails dans une même tâche, un bouton dans son chat permet de les vérifier tous. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’apparaît comme envoyé qu’une fois qu’il l’est réellement.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine reprend le brouillon.
- Une réponse concerne le dernier e-mail du fil de discussion, et la source de la tâche ouvre cet e-mail.
- Toute étape qui entraîne une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La validation d’une étape ne débloque pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat montrent ce qu’une telle étape va envoyer avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son heure, ses invités et précise si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un créneau : elle consulte vos réunions pour ces jours avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche attend sous **Pour vous**, avec le statut **Préparée**. La liste précise que rien n’est envoyé avant votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans brouillon ni résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer ("Réponse apportée. Rien n’a encore été fait."), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement une fois qu’il l’est.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans prix, affiche aussi **Vous attend** : la question apparaît sur la ligne et le bouton **Répondre** permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement de faire le travail ("Je vous enverrai le devis"), affiche **Vous attend** : "Réponse d’attente prête. À faire : envoyer le devis." Le bouton **Envoyer** reste en premier, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point pourrait encore être amélioré, la ligne le précise : "Le brouillon est prêt. Une question : …".
- Un long brouillon affiche ses trois premières lignes. Appuyez sur le texte ou sur **Afficher plus** pour voir la suite. **Vérifier et envoyer** affiche toujours le texte complet.

Selon la source, elle peut envoyer un e-mail, un message direct Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion précise ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Il y a aussi des boutons pour les listes à puces et numérotées.
- Un lien doit commencer par https://. Le texte collé est ajouté en texte brut, sans ses couleurs ni ses images.
- La mise en forme incompatible avec l’envoi d’un e-mail est supprimée au préalable, et le message s’affiche tel qu’il sera envoyé. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Quand elle ne peut pas le faire

- "Impossible d’envoyer ça depuis ici." signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Si le statut est **Vous attend** et qu’aucun élément ne peut encore être envoyé, ouvert ou lu, la tâche affiche d’abord **Répondre** : dites-lui ce dont elle a besoin pour qu’elle continue. Si une étape ne peut être effectuée que par vous, comme un paiement sur votre compte bancaire, elle affiche **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche vous en indique la raison.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres options ou un champ court, parfois déjà rempli avec votre réponse précédente. **Répondre** envoie toutes vos réponses ensemble.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle prépare la réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Elle vous la demande et ne prépare que ce qui peut être envoyé sans elle, comme une réponse qui confirme une date. Elle ne prépare pas de réponse qui se contente de dire qu’elle suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** indique ce qu’elle a tenté.
- Si la tâche est bloquée parce que l’exécution elle-même a échoué, votre Machine la relance une fois mise à jour.
- Elle réessaie automatiquement une exécution qui a échoué au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Pendant la préparation, la tâche indique en une ligne ce que fait votre Machine, par exemple "Lecture des e-mails", "Lecture du PDF" ou "Rédaction du brouillon". Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle en indique la raison et donne une estimation, par exemple "Démarre après la tâche en cours".
- Une tâche préparée par votre Machine avant que vous ne la demandiez peut attendre pendant qu’elle économise l’utilisation. Le bouton **Faire** reste affiché : appuyez dessus pour la démarrer immédiatement, avant les autres tâches. Rien n’est envoyé sans votre accord. Si la limite d’utilisation de votre forfait d’IA est atteinte, Faire vous l’indique et la tâche démarre dès la réinitialisation de la limite.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. Elle continue ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine vérifie d’abord son navigateur. Si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche vous indique ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, par exemple Slack, le bouton **Connecter Slack** apparaît dans la tâche. Elle continue automatiquement une fois Slack connecté.
