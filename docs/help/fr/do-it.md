---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié tant que vous n’avez pas approuvé cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 275142b534e7a13c
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Boutique](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment de passer commande.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Le travail dans le navigateur va vite : un modèle rapide fait des recherches, clique, lit des pages et remplit des formulaires, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code, et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce qu’elle ait terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, la page s’affiche en plus grand, avec **Arrêter** : un seul clic met immédiatement fin à cette exécution.

Avant de répondre à un message ou de transférer une tâche, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers cet élément.

Quand une tâche difficile aboutit sur un site ou dans un workflow, votre Machine conserve les étapes sous forme de compétence, sans aucune donnée personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement reste soumis à votre approbation. Ces compétences apparaissent dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches d’affilée, votre Machine la désactive jusqu’à ce qu’une tâche ultérieure lui montre ce qui fonctionne désormais, ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est proposée sous forme de brouillon. **Vérifier et envoyer** permet de l’ouvrir et de la modifier. Elle n’est envoyée que lorsque vous cliquez sur **Envoyer maintenant** (ou que vous appuyez sur Ctrl+Entrée, ⌘Enter sur un Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et une fenêtre vous explique pourquoi.
- S’il y a au moins deux e-mails dans une même tâche, un seul bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine prépare un nouveau brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape ne valide pas les autres : la tâche ne se ferme qu’une fois toutes les étapes terminées.
- La tâche et son chat indiquent ce qu’une telle étape enverra avant que vous ne la validiez. Une invitation d’agenda affiche son titre, son heure, ses invités et précise si un lien de réunion est ajouté.
- **Déjà fait**, affiché au-dessus d’une étape, renvoie à une autre tâche qui a déjà effectué la même action : payer la même facture, avec le même numéro, réserver le même séjour ou ajouter le même événement, problème, commentaire ou document. **Tentative… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée à cet endroit : votre Machine vérifie avant de réessayer. Une somme, un bénéficiaire ou une formulation qui correspond ne suffit jamais à afficher ce message, et il ne s’affiche jamais pour une tâche récurrente. Vous pouvez quand même confirmer.
- Les agendas connectés sont pris en compte quand elle cherche un horaire : elle consulte vos réunions pour ces jours avant de proposer des horaires. Lorsqu’un message indique un jour, comme « vendredi à 11 h » ou « la semaine prochaine », elle sait d’emblée ce qui est prévu dans votre agenda à ce moment-là.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas approuvé le résultat, la tâche reste sous **Pour vous**, avec le statut **Préparée**. La liste indique une seule fois que rien ne sera envoyé sans votre approbation. Le statut **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’il a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une ligne précisant ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. »), avec **Faire** en premier. La même règle s’applique à sa notification et au récap du matin. Elle indique qu’un brouillon a été envoyé uniquement après son envoi.
- Un brouillon inutilisable en l’état, par exemple une proposition sans prix, affiche aussi **Vous attend** : la question apparaît sur la ligne et le bouton **Répondre** permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que la tâche repasse à l’état **Préparée**.
- Une réponse d’attente, qui promet simplement de faire le travail (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. À faire : envoyer le devis. » Le bouton **Envoyer** reste en premier et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, la ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, permet de voir la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches conviennent, **Autre approche** sous le brouillon permet de consulter la deuxième. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques modifications sous la zone de texte. Sélectionnez-en une pour la demander immédiatement, comme si vous l’aviez saisie puis enregistrée. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces actions n’envoie le message.

Selon la source, elle peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer des listes à puces ou numérotées.
- Un lien doit avoir une adresse qui commence par https://. Le texte collé est inséré en texte brut, sans ses couleurs ni ses images.
- Le formatage non pris en charge par les e-mails est supprimé au préalable, et le message vous montre le résultat. Cliquez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement tel qu’il apparaît, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas la mise en forme.

## Quand elle ne peut pas le faire

- « Impossible d’envoyer ce message ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Pour un brouillon destiné à une page Web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après votre clic.
- Si la tâche affiche **Vous attend** et qu’aucun élément ne peut encore être envoyé, ouvert ou lu, elle propose d’abord **Répondre** : indiquez ce dont elle a besoin et elle reprendra. Si vous devez effectuer vous-même une étape, comme un paiement sur votre compte bancaire, elle propose **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : sélectionnez **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans question. La tâche vous en indique la raison.
- Vous avez reçu plusieurs questions ? Chacune propose ses propres choix ou un champ de réponse court, parfois prérempli avec votre dernière réponse. **Répondre** les envoie toutes ensemble.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle rédige une réponse avec les éléments trouvés et ne vous demande que le reste.
- Il manque un élément que vous seul avez ? Elle vous le demande et ne rédige que ce qui peut être envoyé sans, comme une réponse qui confirme une date. Elle ne rédige pas une réponse qui dit seulement que l’élément suivra.
- **Réessayer** relance la tâche. **Demander des modifications** demande autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** affiche ce qu’elle a tenté.
- **Cette opération prend plus de temps que d’habitude. Nouvelle tentative en cours.** signifie que la première tentative a expiré. La deuxième reprend à partir des éléments trouvés lors de la première. Si elle n’aboutit pas non plus, la tâche vous l’indique et attend votre intervention.
- Si la tâche est bloquée parce que l’exécution elle-même a échoué, votre Machine la relance une fois après sa mise à jour.
- Elle relance automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre réponse dans son chat, ou que vous sélectionniez **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de secours fonctionnelle que vous avez configurée. Sans solution de secours, elle réessaie au bout de quelques secondes, puis à des intervalles plus longs pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, sélectionnez **Réessayer**.
- Pendant la préparation, une courte phrase indique ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF », « Réflexion » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous en indique la raison et l’heure approximative, par exemple « Démarrera après la tâche en cours ».
- Votre Machine garde prêtes dans **Pour vous** les tâches admissibles les plus importantes, dans la limite de votre utilisation. Quand vous ouvrez le tableau de bord, elle rédige d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si vous avez atteint la limite d’utilisation de votre forfait d’IA, **Faire** vous l’indique et démarre une fois la limite réinitialisée.
- Un site vous demande de vous connecter : sélectionnez **Se connecter**, ou **Ouvrir le navigateur** et connectez-vous dans celui-ci. Elle reprend ensuite automatiquement. Si ce n’est pas le cas, sélectionnez **Continuer** : votre Machine vérifie d’abord à nouveau son navigateur. Si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche vous indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Elle reprend automatiquement une fois Slack connecté.
