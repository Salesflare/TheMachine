---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié avant votre approbation.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: f0e9ce0406ead846
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos propres comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du règlement.

Le bouton indique ce qui sera rédigé : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en écrire un nouveau, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, seul un brouillon est préparé : vous le vérifiez avant tout envoi.

Le travail dans le navigateur va vite : un modèle rapide effectue des recherches, clique, lit des pages et remplit des formulaires, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code, et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pour ajouter quelque chose pendant qu’elle travaille, écrivez-le dans le chat de la tâche : votre Machine en tiendra compte (voir [Chat d’une tâche](card-chat.md#add-something-while-it-works)).

Pendant que votre Machine travaille dans le navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que le travail soit terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en plus grand, avec **Arrêter** : un seul appui arrête immédiatement cette exécution.

Dans ce navigateur, vous et votre Machine agissez chacun votre tour : pendant que vous cliquez ou saisissez du texte, elle attend. Elle reprend environ 10 secondes après que vous avez terminé, ou lorsque vous fermez la vue. Si elle vous demande de cliquer à l’endroit où vous voulez saisir du texte, faites-le d’abord.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris de la part d’un collègue. Si la demande a déjà été traitée, la tâche vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site les utilisent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Vous les trouverez dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence cessent de fonctionner pour trois tâches d’affilée, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse revient sous forme de brouillon. **Vérifier et envoyer** l’ouvre, prête à être modifiée. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur un Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement des modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous en indique la raison.
- S’il y a au moins deux e-mails pour une même tâche, un bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’est réellement.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine reprend le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape ne débloque pas les autres : la tâche ne se termine que lorsque toutes les étapes sont effectuées. Si le message demandait aussi autre chose, ou si une réponse est attendue de votre part, la tâche reste ouverte et la réponse est prête à être envoyée.
- La tâche et son chat indiquent ce qui sera envoyé lors d’une telle étape avant que vous appuyiez sur le bouton. Une invitation d’agenda affiche son titre, son horaire, ses invités et précise si un lien de réunion est ajouté.
- **Déjà fait**, affiché au-dessus d’une étape, renvoie vers une autre tâche qui a déjà effectué la même action : payé la même facture, réservée avec le même numéro, ou ajouté le même événement, problème, commentaire ou document. **Tentative effectuée… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée : votre Machine vérifie avant de réessayer. Une simple correspondance de montant, de bénéficiaire ou de formulation ne suffit jamais, et cela ne s’applique pas aux tâches récurrentes. Vous pouvez tout de même confirmer.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions pour les jours concernés avant de proposer des horaires. Si un message mentionne un jour, comme « vendredi à 11 h » ou « la semaine prochaine », elle vérifie d’abord ce qui est prévu dans votre agenda à ce moment-là.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche attend sous **Pour vous**, avec le statut **Préparée**. La liste précise que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce que votre intervention est nécessaire (pour prendre une décision, fournir une information manquante, vous connecter ou faire un choix), la tâche affiche plutôt **Vous attend**, avec une ligne précisant ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. La tâche indique qu’un brouillon a été envoyé uniquement une fois qu’il l’a été.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans son prix, affiche aussi **Vous attend** : la question apparaît sur la ligne et le bouton **Répondre** vous permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même les informations manquantes pour que la tâche repasse à **Préparée**.
- Une réponse provisoire qui ne fait que promettre de fournir le résultat (« Je vous enverrai le devis ») affiche **Vous attend** : « Réponse provisoire prête. Il reste à envoyer : le devis. » **Envoyer** reste le premier bouton, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point pourrait encore être amélioré, la ligne le précise : « Le brouillon est prêt. Une question : … ».
- Pour un long brouillon, les 3 premières lignes s’affichent. **Afficher plus**, ou un appui sur le texte, permet de voir la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Si deux approches conviennent, **Autre approche** sous le brouillon permet de consulter la deuxième. **Utiliser ce brouillon** remplace le premier brouillon. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques changements sous le champ de saisie. Appuyez sur l’un d’eux pour le demander directement, comme si vous l’aviez saisi et enregistré. Pour demander autre chose, écrivez votre propre instruction. Aucune de ces actions n’envoie le message.

Selon la source, votre Machine peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion indique ce qu’elle permet d’envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou une liste numérotée.
- Un lien doit commencer par https://. Le texte collé est ajouté sans mise en forme, couleurs ni images.
- La mise en forme incompatible avec l’envoi d’un e-mail est supprimée avant l’envoi, et le message vous montre le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Si l’envoi est impossible

- « Impossible d’envoyer ce message depuis ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon**, puis l’envoyer vous-même.
- Pour un brouillon destiné à une page Web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après votre appui.
- Si la tâche affiche **Vous attend** sans rien qui puisse encore être envoyé, ouvert ou consulté, le bouton **Répondre** apparaît en premier : indiquez ce dont elle a besoin et elle poursuivra. Si seule votre intervention est possible, comme pour un paiement depuis votre banque, le bouton **Marquer comme fait** apparaît.
- **Attend votre aide** signifie que la tâche a une question : appuyez sur **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans question. La tâche en indique la raison.
- Plusieurs questions ? Chacune propose ses propres choix ou un champ court, parfois prérempli avec votre réponse précédente. Le bouton **Répondre** les envoie toutes ensemble.
- Quelqu’un vous a demandé des informations ou des fichiers ? La tâche prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? La tâche vous la demande et ne rédige que ce qui peut être envoyé sans elle, comme une réponse qui confirme une date. Elle ne rédige pas de réponse qui se contente de dire que le document suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** indique ce qu’elle a tenté.
- **Cette opération prend plus de temps que d’habitude. Nouvelle tentative en cours.** signifie que la première tentative a dépassé le délai prévu. La deuxième reprend à partir de ce que la première a trouvé. Si elle n’aboutit pas non plus, la tâche vous le signale et attend votre intervention.
- Si la tâche est bloquée parce que l’exécution a échoué, votre Machine la réessaie une fois après sa mise à jour.
- Elle relance automatiquement une exécution ayant échoué au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre message dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et poursuit le travail avec une solution de secours que vous avez configurée. Si vous n’en avez pas, elle réessaie après quelques secondes, puis à intervalles de plus en plus espacés pendant un maximum de six heures, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas poursuivre, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique en une phrase ce que fait votre Machine, par exemple « Lit l’e-mail », « Lit le PDF », « Réfléchit » ou « Rédige le brouillon ». Le robot à côté fait de même : il lit, écrit ou réfléchit. Quand elle a besoin de quelque chose, il se tient à côté de la question avec un point d’exclamation. En cas de problème, il a l’air désolé à côté de la raison indiquée. Il reste immobile si votre appareil réduit les animations. Les étapes détaillées restent dans le chat de la tâche.
- Lorsqu’elle rédige un message, le brouillon s’affiche au fur et à mesure dans la tâche et dans son chat. Les boutons d’envoi apparaissent une fois le brouillon vérifié et enregistré. Le texte final peut légèrement différer de ce que vous avez vu.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle en indique la raison et donne une estimation, par exemple « Démarre après la tâche en cours ».
- Votre Machine garde les tâches éligibles prioritaires dans **Pour vous**, prêtes lorsque les limites d’utilisation le permettent. Lorsque vous ouvrez le tableau de bord, elle prépare d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si vous atteignez la limite d’utilisation de votre forfait d’IA, **Faire** vous l’indique et démarre lorsque la limite est réinitialisée, ou dès qu’une autre IA peut prendre le relais. Appuyez sur **Faire** pour une tâche, ou écrivez dans son chat, et The Machine réessaie immédiatement, au maximum une fois par minute.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. La tâche reprend ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine consulte d’abord à nouveau le navigateur et, si le site affiche toujours l’écran de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Celle-ci vous indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, le bouton **Connecter Slack** apparaît dans la tâche. Elle reprend automatiquement une fois Slack connecté.
