---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié avant votre approbation.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 56cbb24bf2e0025e
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations ou remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [chercher des produits avec Shop](shop.md). Vous choisissez un article, puis vous le vérifiez et payez au moment du paiement.

Le bouton indique ce qui sera rédigé : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, seule la préparation est faite : vous vérifiez le résultat avant tout envoi.

Remplir un formulaire ou suivre un assistant est plus rapide : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que le travail soit terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’ouvre en grand et affiche **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, votre Machine vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle l’indique. Si votre Machine a modifié un document ou une page, la tâche contient un lien vers cet élément.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine en conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi et le paiement attendent toujours votre accord. Ces compétences apparaissent dans **Paramètres > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches consécutives, votre Machine la désactive. Elle le reste jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est proposée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Il n’est envoyé que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Enter sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous indique pourquoi.
- Pour deux e-mails ou plus dans une même tâche, un seul bouton dans le chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**. La dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez les changements souhaités et votre Machine reprend le brouillon.
- Une réponse concerne le dernier e-mail d’un fil de discussion, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou votre demande dans le chat. La confirmation d’une étape ne valide pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat indiquent ce qu’une telle étape enverra avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son horaire, ses invités et précise si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions pour les jours concernés avant de proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas donné votre accord, la tâche reste dans **Pour vous**, avec le statut **Préparée**. La liste indique une seule fois que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce que votre intervention est nécessaire (pour prendre une décision, fournir une information manquante, vous connecter ou faire un choix), la tâche affiche plutôt **Vous attend**, avec une phrase indiquant ce qu’il faut faire. C’est aussi le cas si votre Machine s’est contentée de répondre ou d’expliquer ("Réponse envoyée. Rien n’a encore été fait."), avec **Faire** en premier. La même chose vaut pour la notification et le récap du matin. La tâche indique qu’un brouillon a été envoyé uniquement après son envoi.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans son prix, affiche aussi **Vous attend** : la question apparaît et le bouton **Répondre** permet d’y répondre. Le brouillon reste dans la tâche. **Envoyer** se trouve sous **⋯**, ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le brouillon redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement d’effectuer le travail ("Je vous enverrai le devis"), affiche **Vous attend** : "Réponse d’attente prête. Il reste à faire : envoyer le devis." Le bouton **Envoyer** reste en premier et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, une phrase l’indique : "Le brouillon est prêt. Une question : …".
- Les longs brouillons affichent leurs 3 premières lignes. **Afficher plus**, ou un appui sur le texte, ouvre la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches conviennent, **Autre approche** sous le brouillon permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** suggère parfois quelques changements sous la zone de saisie. Appuyez sur une suggestion pour la demander immédiatement, comme si vous l’aviez saisie puis enregistrée. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces actions n’envoie le message.

Votre Machine peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article de chaque connexion indique ce qu’elle permet d’envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour mettre en gras, `Ctrl I` en italique et `Ctrl K` pour ajouter un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est ajouté en texte brut, sans ses couleurs ni ses images.
- Le formatage non pris en charge par un e-mail est supprimé avant l’envoi, et le message affiche le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il apparaît, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas le formatage.

## Quand l’envoi est impossible

- "Impossible d’envoyer ce message ici." signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Si **Vous attend** s’affiche sans qu’aucun élément puisse encore être envoyé, ouvert ou lu, le bouton **Répondre** apparaît en premier : indiquez ce qu’il faut faire et la tâche se poursuit. Si l’étape ne peut être réalisée que par vous, comme un paiement dans votre banque, le bouton **Marquer comme fait** apparaît.
- **Attend votre aide** signifie que votre Machine a une question : appuyez sur **Répondre**. **Bloqué** signifie que la tâche s’est arrêtée sans question. Elle vous indique pourquoi.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres options ou un court champ, parfois prérempli avec votre réponse précédente. **Répondre** les envoie toutes en même temps.
- Quelqu’un vous a demandé des renseignements ou des fichiers ? Votre Machine rédige une réponse avec les éléments trouvés et ne vous demande que ce qui manque.
- Il manque une information que vous seul avez ? Votre Machine vous la demande et ne rédige que ce qui peut être envoyé sans elle, comme une réponse qui confirme une date. Elle ne rédige pas une réponse qui se contente de promettre qu’elle vous parviendra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** affiche ce que votre Machine a tenté.
- La tâche est bloquée parce que l’exécution a échoué ? Après la mise à jour de votre Machine, elle réessaie cette tâche une fois automatiquement.
- Votre Machine réessaie automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de remplacement fonctionnelle que vous avez configurée. Si vous n’en avez pas, votre Machine réessaie à intervalles plus longs pendant six heures au maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple "Lecture des e-mails", "Lecture du PDF" ou "Rédaction du brouillon". Les étapes détaillées se trouvent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle indique pourquoi et donne une estimation, par exemple "Démarre après la tâche en cours".
- Votre Machine garde les tâches prioritaires éligibles dans **Pour vous**, prêtes à être traitées quand l’utilisation le permet. Quand vous ouvrez le tableau de bord, elle rédige d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre lorsque la limite est réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter** ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. Votre Machine continue ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : elle vérifie d’abord à nouveau son navigateur et, si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Elle vous indique ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Votre Machine reprend automatiquement lorsque Slack est connecté.
