---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié tant que vous n’avez pas approuvé cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 4d2cf37a38a4bc2f
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [rechercher des produits avec Boutique](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le contenu : vous le vérifiez avant tout envoi.

Le travail dans le navigateur va vite : un modèle rapide effectue des recherches, clique, lit des pages et remplit des formulaires, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que le travail soit terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, la page s’affiche en grand avec **Arrêter** : un clic met immédiatement fin à cette exécution.

Dans ce navigateur, vous et votre Machine agissez à tour de rôle : quand vous cliquez ou saisissez du texte, elle attend. Elle reprend environ 10 secondes après que vous avez arrêté, ou lorsque vous fermez la vue. Si elle vous demande de cliquer à l’endroit où vous souhaitez saisir du texte, faites-le d’abord.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris de la part d’un collègue. Si la demande a déjà été traitée, la tâche l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche complexe aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site peuvent s’en servir comme guide, jamais comme autorisation : l’envoi et le paiement restent soumis à votre accord. Vous les trouverez dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches d’affilée, votre Machine la désactive. Elle le reste jusqu’à ce qu’une tâche ultérieure indique ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est préparée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous en explique la raison.
- Pour deux e-mails ou plus dans une même tâche, un bouton dans le chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**. La dernière étape les envoie tous. Chaque e-mail est indiqué comme envoyé uniquement une fois qu’il est parti.
- Un e-mail s’affiche tel qu’il apparaîtra, avec du texte en gras, des listes et des liens. Un message Slack ou un message de chat s’affiche en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine révise le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. Confirmer une étape ne débloque pas les autres : la tâche ne se termine que lorsque toutes les étapes sont terminées. Si le message demandait aussi autre chose, ou si une réponse est attendue de votre part, la tâche reste ouverte et la réponse est prête à être envoyée.
- La tâche et son chat indiquent ce qui sera envoyé avant que vous appuyiez sur le bouton. Une invitation d’agenda affiche son titre, son horaire, ses invités et indique si un lien de réunion sera ajouté.
- **Déjà fait**, au-dessus d’une étape, renvoie à une autre tâche qui a déjà effectué la même action : payer la même facture, avec le même numéro, réserver la même prestation ou ajouter le même événement, problème, commentaire ou document. **Tentative effectuée… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée à cet endroit. Votre Machine vérifie avant de réessayer. Un montant, un bénéficiaire ou une formulation similaire ne suffit jamais à afficher cette indication, et elle n’apparaît jamais pour une tâche récurrente. Vous pouvez toujours confirmer.
- Les agendas connectés sont pris en compte pour rechercher un horaire : votre Machine consulte vos réunions pour ces journées avant de proposer des créneaux. Si un message indique une date, comme « vendredi à 11 h » ou « la semaine prochaine », elle commence par vérifier ce qui figure alors dans votre agenda.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous ne l’avez pas approuvé, la tâche reste sous **Pour vous**, avec le statut **Préparée**. La liste indique alors que rien ne sera envoyé avant votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. La tâche n’indique qu’un brouillon a été envoyé qu’une fois celui-ci parti.
- Un brouillon inutilisable en l’état, par exemple une proposition sans son prix, affiche aussi **Vous attend** : la question apparaît sur une ligne et le bouton **Répondre** permet d’y accéder. Le brouillon reste dans la tâche. L’option **Envoyer** se trouve sous **⋯**, ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement de faire le travail (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. Il reste à envoyer le devis. » **Envoyer** reste la première option, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. S’il reste un point à améliorer, une ligne l’indique : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, affiche le reste. **Vérifier et envoyer** affiche toujours le texte en entier.

Si deux approches conviennent, **Autre approche**, sous le brouillon, vous permet de lire la deuxième. **Utiliser ce brouillon** remplace le premier brouillon. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une approche.

**Demander des modifications** propose parfois quelques modifications sous le champ de saisie. Appuyez sur l’une d’elles pour la demander tout de suite, comme si vous l’aviez saisie et enregistrée. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces étapes n’envoie le message.

Selon la source, votre Machine peut envoyer un e-mail, un message direct Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion indique ce qu’elle permet d’envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Il y a aussi des boutons pour créer des listes à puces ou numérotées.
- Les liens doivent commencer par https://. Le texte collé est ajouté en texte brut, sans couleurs ni images.
- Les formats incompatibles avec l’envoi d’un e-mail sont supprimés au préalable, et le message affiche le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme affiché, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Quand l’envoi est impossible

- « Impossible d’envoyer depuis ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Pour un brouillon destiné à une page web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après votre confirmation.
- Si une tâche affiche **Vous attend**, sans contenu pouvant être envoyé, ouvert ou consulté, elle propose d’abord **Répondre** : indiquez ce dont elle a besoin et elle continuera. Pour une étape que vous seul pouvez effectuer, comme un paiement dans votre banque, elle propose **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche en indique la raison.
- Vous avez demandé plusieurs choses ? Chaque question propose ses propres choix ou un champ court, parfois prérempli avec votre réponse précédente. **Répondre** envoie toutes les réponses à la fois.
- Quelqu’un vous a demandé des informations ou des fichiers ? Votre Machine prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Elle vous la demande et ne rédige que ce qui peut être envoyé sans elle, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui dit seulement que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** affiche ce que votre Machine a essayé.
- **Cette opération prend plus de temps que d’habitude. Nouvelle tentative en cours.** signifie que la première tentative a expiré. La deuxième reprend à partir des informations trouvées par la première. Si elle n’aboutit pas non plus, la tâche vous l’indique et attend votre intervention.
- La tâche est bloquée parce que l’exécution elle-même a échoué ? Après la mise à jour de votre Machine, elle réessaie cette tâche automatiquement une fois.
- Elle réessaie automatiquement une exécution qui a échoué au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans le chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de repli que vous avez configurée. Si aucune n’est configurée, elle réessaie au bout de quelques secondes, puis à intervalles plus longs, pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF », « Réflexion » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle en indique la raison et le délai approximatif, par exemple « Démarre après la tâche en cours ».
- Votre Machine garde les tâches éligibles les plus prioritaires dans **Pour vous**, prêtes lorsque l’utilisation le permet. Quand vous ouvrez le tableau de bord, elle prépare d’autres brouillons en suivant l’ordre de la liste. La préparation des brouillons s’interrompt pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre lorsque la limite est réinitialisée, ou dès qu’une autre IA peut prendre le relais.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter depuis celui-ci. Votre Machine reprend alors automatiquement. Sinon, appuyez sur **Continuer** : elle vérifie d’abord de nouveau la page dans son navigateur. Si le site affiche toujours la page de connexion, elle vous l’indique au lieu de recommencer depuis le début.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Celle-ci indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, l’option **Connecter Slack** apparaît dans la tâche. Votre Machine reprend automatiquement une fois Slack connecté.
