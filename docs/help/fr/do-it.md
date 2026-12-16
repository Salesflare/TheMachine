---
title: Faire et savoir ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié sans votre accord.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: aa61d66b07906dab
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations ou remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vérifiez la commande et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton affiche **Faire**. Dans tous les cas, la préparation est tout ce qui est fait : vous vérifiez avant que quoi que ce soit soit envoyé.

Remplir un formulaire ou suivre un assistant se fait plus vite : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que ce soit terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en plus grand, avec **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été prise en charge, elle vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un processus, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site les utilisent comme guide, jamais comme autorisation : l’envoi et le paiement attendent toujours votre accord. Ces compétences figurent dans **Paramètres > Skills**, sous **Appris lors d’une tâche**.

Si les étapes d’une telle compétence échouent sur trois tâches de suite, votre Machine la désactive. Elle reste désactivée jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne maintenant ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse vous est présentée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Le message n’est envoyé que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement des modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous en explique la raison.
- Pour deux e-mails ou plus dans une même tâche, un bouton dans le chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, et la dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le gras, les listes et les liens. Un message Slack ou un message de chat s’affiche en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut changer et votre Machine prépare une nouvelle version du brouillon.
- Une réponse répond au dernier e-mail de la conversation, et la source de la tâche ouvre cet e-mail.
- Une étape qui confirme une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou votre demande dans le chat. Confirmer une étape ne débloque pas les autres : la tâche ne se ferme que lorsque toutes les étapes sont terminées.
- La tâche et son chat montrent ce qu’une telle étape enverra avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son horaire, ses invités et indique si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lorsqu’elle cherche un horaire : elle consulte vos réunions pour les jours concernés avant de proposer des créneaux.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous ne l’avez pas approuvé, la tâche attend sous **Pour vous**, avec le statut **Préparée**. La liste précise une seule fois que rien ne sera envoyé sans votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une ligne indiquant ce dont elle a besoin. C’est aussi le cas lorsqu’elle s’est contentée de répondre ou d’expliquer ("Réponse envoyée. Rien n’a encore été fait."), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. La tâche n’indique qu’un brouillon a été envoyé qu’une fois que c’est le cas.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans son prix, affiche aussi **Vous attend** : la question apparaît sur la ligne et **Répondre** permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement de faire le travail ("Je vous enverrai le devis."), affiche **Vous attend** : "Réponse d’attente prête. Reste à faire : envoyer le devis." **Envoyer** reste le premier bouton, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point peut encore être amélioré, une ligne le précise : "Le brouillon est prêt. Une question : …".
- Un long brouillon affiche ses trois premières lignes. **Afficher plus**, ou un appui sur le texte, affiche la suite. **Vérifier et envoyer** affiche toujours le brouillon en entier.

Quand deux approches conviennent, **Autre approche**, sous le brouillon, permet de lire la deuxième. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques modifications sous le champ. Appuyez sur l’une d’elles pour la demander immédiatement, comme si vous l’aviez saisie puis enregistrée. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces étapes n’envoie le message.

Elle peut envoyer un e-mail, un message direct Slack ou un message WhatsApp, Telegram, LinkedIn ou X, selon la source. L’article de chaque connexion précise ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Une adresse de lien doit commencer par https://. Le texte collé est inséré en texte brut, sans couleurs ni images.
- Les mises en forme incompatibles avec l’e-mail sont d’abord supprimées. Le message vous montre alors à quoi il ressemblera. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Si elle ne peut pas le faire

- "Impossible d’envoyer ce message depuis ici." signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- **Vous attend**, sans élément qui puisse encore être envoyé, ouvert ou lu, affiche d’abord **Répondre** : indiquez ce dont elle a besoin pour qu’elle poursuive. Si une étape ne peut être réalisée que par vous, comme un paiement dans votre banque, elle affiche **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : répondez-y avec **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans poser de question. La tâche vous explique pourquoi.
- Vous avez posé plusieurs questions ? Chacune propose ses propres choix ou un champ court, parfois prérempli avec votre dernière réponse. **Répondre** les envoie toutes ensemble.
- Quelqu’un vous a demandé des informations ou des fichiers ? Elle prépare la réponse avec ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque une information que vous seul pouvez fournir ? Elle vous la demande et ne rédige que ce qui peut l’être sans cette information, par exemple une réponse confirmant une date. Elle ne rédige pas une réponse qui dit seulement que la suite arrive.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** indique ce qu’elle a tenté.
- Si l’exécution a échoué, votre Machine réessaie automatiquement cette tâche après sa mise à jour.
- Elle réessaie automatiquement une exécution échouée au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Pendant la préparation, la tâche indique en une ligne simple ce que fait votre Machine, par exemple "Lecture des e-mails", "Lecture du PDF" ou "Rédaction du brouillon". Les étapes détaillées restent dans le chat de la tâche.
- Une tâche au statut **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle en indique la raison et une estimation, par exemple "Démarre après la tâche en cours".
- Lorsque l’utilisation le permet, votre Machine garde les principales tâches éligibles prêtes dans **Pour vous**. Quand vous ouvrez le tableau de bord, elle prépare d’autres brouillons en suivant l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si vous avez atteint la limite d’utilisation de votre forfait IA, **Faire** vous l’indique et démarre une fois la limite réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter là-bas. Elle poursuit ensuite automatiquement. Si elle ne le fait pas, appuyez sur **Continuer** : votre Machine vérifie d’abord à nouveau son navigateur et, si le site affiche toujours la page de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche indique ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Elle reprend automatiquement une fois Slack connecté.
