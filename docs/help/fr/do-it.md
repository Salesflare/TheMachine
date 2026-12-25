---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ou modifié avant votre approbation.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: c10dd0f465aa8374
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, rechercher des informations, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez votre commande et payez au moment du règlement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en écrire un nouveau, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Le travail dans le navigateur va vite : un modèle rapide effectue des recherches, clique, lit des pages et remplit des formulaires, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent cette page en direct, y compris entre les étapes, jusqu’à la fin du travail sur cette page. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, il s’ouvre en plus grand, avec **Arrêter** : un clic interrompt immédiatement cette session.

Dans ce navigateur, vous et votre Machine vous relayez : pendant que vous cliquez ou saisissez du texte, elle attend. Elle reprend environ 10 secondes après que vous avez fini, ou quand vous fermez la vue. Si elle vous demande de cliquer à l’endroit où vous voulez saisir du texte, faites-le d’abord.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris de la part d’un collègue. Si la demande a déjà été traitée, la tâche vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine enregistre les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches consécutives, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé avant votre accord

- Une réponse est proposée sous forme de brouillon. **Vérifier et envoyer** l’ouvre, prêt à être modifié. Elle n’est envoyée que lorsque vous cliquez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le démarrage de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous indique pourquoi.
- Pour deux e-mails ou plus dans une même tâche, un seul bouton dans le chat permet de tous les vérifier. Ils s’affichent tour à tour avec **Suivant**, et la dernière étape les envoie tous. Chacun n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec ses caractères gras, ses listes et ses liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qui doit changer et votre Machine retravaille le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide quelque chose, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape ne débloque pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées. Si le message demande aussi autre chose, ou si la tâche attend une réponse de votre part, elle reste ouverte avec cette réponse prête à être envoyée.
- La tâche et son chat vous montrent ce qu’une telle étape enverra avant que vous ne cliquiez dessus. Une invitation d’agenda affiche son titre, son horaire, ses invités et indique si un lien de réunion est ajouté.
- **Déjà fait**, au-dessus d’une étape, renvoie vers une autre tâche qui a déjà effectué la même action : payé la même facture, effectué la même réservation ou ajouté le même événement, problème, commentaire ou document. **Tentative effectuée…, résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée : votre Machine vérifie avant de réessayer. Un montant, un bénéficiaire ou une formulation similaire ne suffit jamais à afficher cette mention. Elle n’apparaît pas non plus pour une tâche récurrente. Vous pouvez tout de même confirmer.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions de ces jours-là avant de proposer des horaires. Quand un message indique un jour, par exemple « vendredi à 11 h » ou « la semaine prochaine », elle sait d’emblée ce qui figure alors dans votre agenda.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche reste sous **Pour vous**, avec le statut **Préparée**. La liste précise une fois que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une phrase indiquant ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse donnée. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle n’indique qu’un brouillon a été envoyé qu’une fois qu’il l’a été.
- Un brouillon inutilisable pour le moment, par exemple une proposition sans prix, affiche aussi **Vous attend** : la question apparaît dans la description et **Répondre** permet d’y répondre. Le brouillon reste dans la tâche. Vous le trouverez sous **Envoyer**, dans **⋯**, ou au-dessus des boutons avec **Copier le brouillon**. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse provisoire, qui promet seulement que le travail sera fait (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse provisoire prête. Il reste à envoyer le devis. » **Envoyer** reste l’action principale et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, sa description le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un clic sur le texte, affiche la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Si deux approches conviennent, **Autre approche**, sous le brouillon, permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une approche.

**Demander des modifications** propose parfois quelques changements sous le champ. Cliquez sur l’un d’eux pour le demander immédiatement, comme si vous l’aviez saisi puis enregistré. Pour demander autre chose, rédigez votre propre instruction. Dans les deux cas, le message n’est pas envoyé.

Selon la source, elle peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article consacré à chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit contenir une adresse commençant par https://. Le texte collé est ajouté en texte brut, sans ses couleurs ni ses images.
- Le formatage incompatible avec l’envoi d’un e-mail est d’abord supprimé, puis le message vous montre le résultat. Cliquez à nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge le formatage.

## Si elle ne peut pas le faire

- « Impossible d’envoyer ce message ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Un brouillon destiné à une page web, comme un formulaire ou une publication, affiche plutôt **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après votre clic.
- Si **Vous attend** s’affiche sans contenu pouvant encore être envoyé, ouvert ou lu, l’action principale est **Répondre** : dites-lui ce dont elle a besoin et elle poursuivra. Si seule une action que vous pouvez effectuer vous-même est possible, comme un paiement dans votre banque, l’action principale est **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans question. La tâche vous indique pourquoi.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres choix ou un champ court, parfois prérempli avec votre réponse précédente. **Répondre** les envoie toutes en même temps.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle prépare une réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul avez ? Elle vous la demande et ne rédige que ce qui peut être envoyé sans elle, par exemple une réponse confirmant une date. Elle ne rédige pas une réponse qui se contente d’annoncer qu’elle arrivera.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** affiche ce qu’elle a tenté.
- **Cette opération prend plus de temps que d’habitude. Nouvelle tentative.** signifie que la première tentative a manqué de temps. La seconde reprend à partir de ce que la première a trouvé. Si elle n’aboutit pas non plus, la tâche vous l’indique et attend votre intervention.
- La tâche est bloquée parce que son exécution a échoué ? Après une mise à jour de votre Machine, elle réessaie cette tâche une fois automatiquement.
- Elle réessaie automatiquement une exécution échouée deux fois au maximum. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre message dans son chat, ou que vous cliquiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de secours que vous avez configurée. Si vous n’en avez pas, elle réessaie après quelques secondes, puis à intervalles de plus en plus longs pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, cliquez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF », « Réflexion » ou « Rédaction du brouillon ». Le robot affiché à côté fait de même : il lit, écrit ou réfléchit. Il reste immobile si votre appareil réduit les animations. Les étapes détaillées figurent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous indique pourquoi et donne un délai approximatif, par exemple « Démarrera après la tâche en cours ».
- Votre Machine garde les tâches prioritaires éligibles prêtes sous **Pour vous**, dans la limite de l’utilisation disponible. Lorsque vous ouvrez le tableau de bord, elle prépare d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé avant votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait IA est atteinte, **Faire** vous l’indique et démarre lorsque la limite est réinitialisée, ou dès qu’une autre IA peut prendre le relais.
- Un site vous demande de vous connecter : cliquez sur **Se connecter**, ou sur **Ouvrir le navigateur** et connectez-vous dans le navigateur. Elle reprend ensuite automatiquement. Si ce n’est pas le cas, cliquez sur **Continuer** : votre Machine vérifie d’abord à nouveau son navigateur. Si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche indique ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Elle reprend automatiquement une fois Slack connecté.
