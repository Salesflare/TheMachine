---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié avant que vous approuviez cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1a0976de28869797
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez votre commande et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare le contenu : vous le vérifiez avant tout envoi.

Remplir un formulaire ou suivre un assistant est plus rapide : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent cette page en direct, y compris entre les étapes, jusqu’à ce qu’elle ait terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’ouvre en plus grand et affiche **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site utilisent ces étapes comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent sous **Apprentissage > Compétences**, avec la mention **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches consécutives, votre Machine la désactive jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne maintenant ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est proposée sous forme de brouillon. **Vérifier et envoyer** l’ouvre, prêt à être modifié. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous indique pourquoi.
- Pour deux e-mails ou plus dans une même tâche, un seul bouton dans le chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**. La dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine reprend le brouillon.
- Une réponse concerne le dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui confirme une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape laisse les autres en attente : la tâche ne se termine que lorsque toutes les étapes sont effectuées.
- La tâche et son chat indiquent ce qu’une telle étape va envoyer avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son heure, ses invités et indique si un lien de réunion est ajouté.
- La mention **Déjà fait** au-dessus d’une étape renvoie à une autre tâche qui a déjà effectué la même action : payé la même facture, avec le même numéro, réservé la même réservation ou ajouté le même événement, problème, commentaire ou document. La mention **Tentative effectuée… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée : votre Machine vérifie avant de réessayer. Un montant, un bénéficiaire ou une formulation similaire ne suffit jamais à afficher cette mention, et elle n’apparaît jamais pour une tâche récurrente. Vous pouvez quand même confirmer.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions pour ces jours avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous ne l’avez pas approuvée, la tâche attend sous **Pour vous**, avec l’état **Préparée**, et la liste indique que rien ne sera envoyé avant votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour prendre une décision, obtenir une information manquante, vous connecter ou faire un choix), la tâche affiche plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse fournie. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement une fois qu’il l’a été.
- Un brouillon inutilisable en l’état, par exemple une proposition sans prix, affiche également **Vous attend** : la question apparaît sur la ligne et **Répondre** permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même ce qui manque pour que l’état redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement de faire le nécessaire (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. À faire : envoyer le devis. » **Envoyer** reste en premier et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste à l’état **Préparée**. Si un point peut encore être amélioré, une ligne le signale : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses trois premières lignes. **Afficher plus**, ou une pression sur le texte, affiche le reste. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches sont possibles, **Autre approche** sous le brouillon vous permet de lire la deuxième. **Utiliser ce brouillon** remplace le premier brouillon. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques modifications sous le champ. Appuyez sur l’une d’elles pour la demander immédiatement, comme si vous l’aviez saisie puis enregistrée. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces étapes n’envoie le message.

Selon la source, elle peut envoyer un e-mail, un message direct Slack, ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est inséré en texte brut, sans ses couleurs ni ses images.
- Le formatage non pris en charge par les e-mails est d’abord supprimé. Le message vous montre alors son apparence finale. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme affiché, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge le formatage.

## Quand ce n’est pas possible

- « Impossible d’envoyer ceci depuis ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Pour un brouillon destiné à une page Web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après que vous avez appuyé dessus.
- Si une tâche affiche **Vous attend** et qu’aucun contenu ne peut encore être envoyé, ouvert ou lu, elle propose d’abord **Répondre** : indiquez ce dont elle a besoin et elle reprend. Pour une étape que vous seul pouvez effectuer, comme un paiement dans votre banque, elle propose **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche vous indique pourquoi.
- Vous avez demandé plusieurs choses ? Chaque question propose ses propres choix ou un champ court, parfois prérempli avec votre réponse précédente. **Répondre** envoie toutes les réponses en même temps.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle rédige une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Elle vous la demande et ne rédige que ce qui peut être envoyé sans elle, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui dit seulement que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** affiche ce qu’elle a tenté.
- Si la tâche est bloquée parce que l’exécution a échoué, votre Machine la relance une fois après sa mise à jour.
- Elle relance automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre message dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de repli fonctionnelle que vous avez configurée. Sans solution de repli, elle réessaie à intervalles de plus en plus longs, pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, une ligne simple indique ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle indique pourquoi et donne une estimation, par exemple « Démarrera après la tâche en cours ».
- Votre Machine garde les tâches prioritaires admissibles dans **Pour vous**, prêtes lorsque votre utilisation le permet. Lorsque vous ouvrez le tableau de bord, elle prépare d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre une fois la limite réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** et connectez-vous depuis celui-ci. Elle reprend ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine vérifie d’abord à nouveau son navigateur. Si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Elle reprend automatiquement une fois Slack connecté.
