---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié tant que vous n’avez pas approuvé cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 0d95d5ad96887e1e
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, faire des recherches, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du paiement.

Le bouton indique ce qui sera rédigé : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour toute autre action, comme une réservation, un paiement ou un formulaire, le bouton affiche **Faire**. Dans tous les cas, seule la préparation est effectuée : vous vérifiez avant tout envoi.

Le travail dans le navigateur va vite : un modèle rapide effectue des recherches, clique, lit des pages et remplit des formulaires, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code, et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce qu’elle ait terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en grand, avec **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, votre Machine vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la demande a déjà été traitée, la tâche vous le signale. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches consécutives, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est d’abord créée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Enter sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et une fenêtre vous explique pourquoi.
- Si une tâche comporte au moins deux e-mails, un seul bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, et la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le gras, les listes et les liens. Un message Slack ou un autre message de chat s’affiche en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine retravaille le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou votre demande dans le chat. Confirmer une étape ne débloque pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat indiquent ce qu’une telle étape enverra avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son heure, ses invités et précise si un lien de réunion est ajouté.
- **Déjà fait** au-dessus d’une étape renvoie vers une autre tâche qui a déjà effectué la même action : payé la même facture, avec le même numéro, réservé la même chose ou ajouté le même événement, problème, commentaire ou document. **Tenté… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée : votre Machine vérifie avant de réessayer. Un montant, un bénéficiaire ou une formulation similaire ne suffit jamais à afficher ce message, et il n’apparaît jamais pour une tâche récurrente. Vous pouvez tout de même confirmer.
- Les agendas connectés sont pris en compte lors de la recherche d’un créneau : votre Machine consulte vos réunions pour les jours concernés avant de proposer des horaires. Quand un message indique un jour, comme « vendredi à 11 h » ou « la semaine prochaine », elle vérifie d’abord ce qui figure alors dans votre agenda.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche attend sous **Pour vous**, avec le statut **Préparée**, et la liste indique une seule fois que rien ne sera envoyé avant votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’il a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), le statut de la tâche devient **Vous attend**, avec une indication de ce qu’il faut faire. C’est aussi le cas si votre Machine s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. ») : le bouton **Faire** s’affiche en premier. Il en va de même pour la notification et le récap du matin. La tâche indique qu’un brouillon a été envoyé uniquement une fois qu’il l’a été.
- Un brouillon qui ne peut pas encore être utilisé, comme une proposition sans prix, affiche aussi **Vous attend** : la question apparaît dans le texte et le bouton **Répondre** permet d’y répondre. Le brouillon reste dans la tâche. Vous pouvez le retrouver sous **⋯** avec **Envoyer**, ou au-dessus des boutons avec **Copier le brouillon**. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement que le travail sera fait (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. Il reste à faire : envoyer le devis. » Le bouton **Envoyer** reste en premier, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un élément peut encore être amélioré, le texte l’indique : « Le brouillon est prêt. Une question : … ».
- Un brouillon long affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, permet d’afficher la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches conviennent, **Autre approche** sous le brouillon permet de lire la deuxième. **Utiliser ce brouillon** remplace le premier brouillon. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques changements sous le champ de saisie. Appuyez sur l’un d’eux pour le demander immédiatement, comme si vous l’aviez écrit puis enregistré. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces étapes n’envoie le message.

Votre Machine peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article de chaque connexion indique ce qu’elle permet d’envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est ajouté en texte brut, sans couleurs ni images.
- Les mises en forme incompatibles avec l’envoi d’un e-mail sont supprimées. Le message vous montre alors le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme affiché, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Si l’envoi est impossible

- « L’envoi n’est pas possible ici. » signifie que vous pouvez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Un brouillon destiné à une page Web, comme un formulaire ou une publication, affiche **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après votre appui.
- Si **Vous attend** s’affiche sans contenu pouvant être envoyé, ouvert ou lu, le bouton **Répondre** apparaît en premier : indiquez ce dont votre Machine a besoin et elle continuera. Si une étape ne peut être effectuée que par vous, comme un paiement dans votre banque, le bouton **Marquer comme fait** apparaît.
- **Attend votre aide** signifie qu’une question vous attend : **Répondre**. **Bloqué** signifie que votre Machine s’est arrêtée sans poser de question. La tâche vous en explique la raison.
- Vous avez plusieurs questions ? Chacune propose ses propres choix ou un champ de réponse court, parfois prérempli avec votre dernière réponse. **Répondre** les envoie toutes en même temps.
- On vous a demandé des informations ou des fichiers ? Votre Machine prépare une réponse avec les éléments qu’elle a trouvés et ne vous demande que le reste.
- Il manque un élément que vous seul avez ? Votre Machine vous le demande et ne prépare que ce qui peut être fait sans lui, par exemple une réponse confirmant une date. Elle ne prépare pas une réponse qui se contente d’indiquer que le reste suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** affiche ce qui a été tenté.
- **Cette opération prend plus de temps que d’habitude. Nouvelle tentative en cours.** signifie que la première tentative a dépassé le délai prévu. La deuxième reprend à partir des éléments trouvés lors de la première. Si elle n’aboutit pas non plus, la tâche vous le signale et attend votre intervention.
- Si la tâche est bloquée parce que l’exécution elle-même a échoué, votre Machine la relance une fois après sa mise à jour.
- Votre Machine relance automatiquement une exécution qui a échoué au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous le signale et continue avec une solution de secours opérationnelle que vous avez configurée. Si vous n’en avez pas, votre Machine réessaie après quelques secondes, puis à intervalles de plus en plus longs pendant un maximum de six heures, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique simplement ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF », « Réflexion » ou « Rédaction du brouillon ». Le détail des étapes reste dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous en indique la raison et donne une estimation, par exemple « Démarrera après la tâche en cours ».
- Votre Machine garde les principales tâches admissibles prêtes sous **Pour vous**, dans la limite de votre utilisation. Quand vous ouvrez le tableau de bord, elle prépare d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si vous avez atteint la limite d’utilisation de votre forfait d’IA, **Faire** vous le signale et démarre lorsque la limite est réinitialisée, ou dès qu’une autre IA peut prendre le relais.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter directement. Votre Machine continue ensuite automatiquement. Si elle ne le fait pas, appuyez sur **Continuer** : elle vérifie d’abord à nouveau son navigateur et, si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Elle indique ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Votre Machine continue automatiquement une fois Slack connecté.
