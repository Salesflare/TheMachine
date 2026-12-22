---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié tant que vous n’avez pas approuvé cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 4e2589ce37b25f4a
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour toute autre action, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Dans le navigateur, le travail avance vite : un modèle rapide effectue des recherches, clique, consulte des pages et remplit des formulaires, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code, et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que l’opération soit terminée. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en plus grand, avec **Arrêter** : une seule pression met fin immédiatement à cette exécution.

Avant un suivi ou un transfert, elle vérifie si de nouvelles réponses sont arrivées, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi et le paiement attendent toujours votre accord. Vous les trouverez dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus lors de trois tâches consécutives, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est préparée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous en indique la raison.
- Pour deux e-mails ou plus dans une même tâche, un seul bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine prépare une nouvelle version du brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui engage à faire quelque chose, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. Confirmer une étape ne valide pas les autres : la tâche ne se termine que lorsque toutes les étapes sont terminées.
- La tâche et son chat vous montrent ce qu’une telle étape enverra avant que vous appuyiez sur le bouton. Une invitation à un événement affiche son titre, son horaire, ses invités et indique si un lien de réunion est ajouté.
- **Déjà fait** au-dessus d’une étape renvoie vers une autre tâche qui a déjà effectué la même action : payé la même facture, avec le même numéro, réservé la même réservation, ou ajouté le même événement, problème, commentaire ou document. **Tentative effectuée… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée à cet endroit : votre Machine vérifie avant de réessayer. Une somme, un bénéficiaire ou une formulation qui correspond ne suffit jamais à afficher cette indication, et elle n’apparaît jamais pour une tâche récurrente. Vous pouvez quand même confirmer.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions pour ces jours-là avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche reste dans **Pour vous**, avec le statut **Préparée**. La liste précise alors que rien ne sera envoyé sans votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce que votre intervention est nécessaire (pour prendre une décision, fournir une information manquante, vous connecter ou faire un choix), la tâche affiche plutôt **Vous attend**, avec une phrase indiquant ce qu’il faut faire. C’est également le cas si elle s’est contentée de répondre ou d’expliquer quelque chose (« Réponse envoyée. Rien d’autre n’a été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. La tâche indique qu’un brouillon a été envoyé uniquement une fois l’envoi effectué.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans prix, affiche aussi **Vous attend** : la question apparaît dans le texte et le bouton **Répondre** vous y mène. Le brouillon reste dans la tâche. Vous pouvez le retrouver sous **Envoyer**, dans **⋯**, ou avec **Copier le brouillon**, au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le statut repasse à **Préparée**.
- Une réponse provisoire qui promet seulement d’effectuer le travail (« Je vous enverrai le devis ») affiche **Vous attend** : « Réponse provisoire prête. À faire : envoyer le devis. » Le bouton **Envoyer** reste en premier, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, le texte le signale : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, affiche la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches conviennent, **Autre approche**, sous le brouillon, permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques changements sous le champ de saisie. Appuyez sur l’un d’eux pour le demander immédiatement, comme si vous l’aviez saisi puis enregistré. Pour demander autre chose, écrivez votre propre instruction. Aucune de ces étapes n’envoie le message.

Selon la source, votre Machine peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article consacré à chaque connexion précise ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou une liste numérotée.
- Un lien doit comporter une adresse qui commence par https://. Le texte collé est inséré en texte brut, sans ses couleurs ni ses images.
- Les mises en forme incompatibles avec l’e-mail sont supprimées avant l’envoi, et le message vous montre le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme affiché, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Quand l’envoi n’est pas possible

- « Impossible d’envoyer depuis cette page. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Pour un brouillon destiné à une page Web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après que vous avez appuyé sur le bouton.
- Si la tâche affiche **Vous attend** et qu’il n’y a encore rien à envoyer, à ouvrir ou à lire, le bouton **Répondre** apparaît en premier : indiquez ce dont elle a besoin pour qu’elle puisse continuer. Si seule une action que vous pouvez faire vous-même est possible, comme un paiement dans votre banque, le bouton **Marquer comme fait** apparaît.
- **Attend votre aide** signifie qu’elle a une question : appuyez sur **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche vous indique pourquoi.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres choix ou un champ de réponse court, parfois prérempli avec votre dernière réponse. **Répondre** envoie toutes les réponses en même temps.
- Quelqu’un vous a demandé des informations ou des fichiers ? Votre Machine prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Elle vous la demande et ne rédige que ce qui peut être envoyé sans elle, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui dit seulement que l’information suivra.
- **Réessayer** relance la tâche une fois. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** indique ce qu’elle a tenté.
- **Cette opération prend plus de temps que d’habitude. Nouvelle tentative.** signifie que la première tentative a manqué de temps. La seconde reprend à partir de ce que la première a trouvé. Si elle n’aboutit pas non plus, la tâche vous le signale et attend votre intervention.
- Si la tâche est bloquée parce que l’exécution elle-même a échoué, votre Machine la relance une fois après sa mise à jour.
- Votre Machine réessaie automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous le signale et continue avec une solution de secours fonctionnelle que vous avez configurée. Si vous n’en avez pas, elle réessaie au bout de quelques secondes, puis à des intervalles de plus en plus longs pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche affiche une courte phrase indiquant ce que fait votre Machine, comme « Lecture des e-mails », « Lecture du PDF », « Réflexion » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous indique pourquoi et donne une estimation, comme « Démarrera après la tâche en cours ».
- Votre Machine garde prêtes les tâches admissibles en haut de **Pour vous**, en fonction de l’utilisation disponible. Lorsque vous ouvrez le tableau de bord, elle prépare d’autres brouillons en suivant l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre une fois la limite réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** et connectez-vous dans le navigateur. Votre Machine reprend ensuite automatiquement. Si elle ne le fait pas, appuyez sur **Continuer** : elle vérifie d’abord à nouveau son navigateur et, si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’empêche de continuer. La tâche vous indique ce dont elle a besoin, puis vous propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, le bouton **Connecter Slack** apparaît dans la tâche. Votre Machine reprend automatiquement une fois Slack connecté.
