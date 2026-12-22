---
title: Faire, et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié avant votre approbation.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 0bb6454852920166
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vérifiez votre commande et payez au moment de passer à la caisse.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Le remplissage d’un formulaire ou les étapes d’un assistant de configuration vont plus vite : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant qu’elle travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce qu’elle ait terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, la page s’affiche en plus grand, avec **Arrêter** : une seule pression met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, elle vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle vous l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un flux de travail, votre Machine conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pendant trois tâches d’affilée, votre Machine la désactive. Elle la réactive si une tâche ultérieure montre ce qui fonctionne désormais, ou si vous la réactivez vous-même.

## Rien n’est envoyé sans votre accord

- Une réponse est renvoyée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez le modifier. Il est envoyé uniquement si vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement des modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous explique pourquoi.
- Pour deux e-mails ou plus dans une même tâche, un seul bouton dans le chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chacun n’est indiqué comme envoyé qu’une fois qu’il l’a été.
- Un e-mail s’affiche tel qu’il apparaîtra, avec le texte en gras, les listes et les liens. Un message Slack ou de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez ce qu’il faut modifier et votre Machine reprend le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui confirme une action, comme envoyer, payer ou réserver, attend votre confirmation, ou que vous le demandiez dans le chat. Confirmer une étape ne valide pas les autres : la tâche ne se ferme que lorsque chaque étape est terminée.
- La tâche et son chat vous montrent ce qu’une telle étape va envoyer avant que vous appuyiez dessus. Une invitation à un événement d’agenda affiche son titre, l’heure, les invités et indique si un lien de réunion est ajouté.
- **Déjà fait**, au-dessus d’une étape, renvoie à une autre tâche qui a déjà effectué la même action : payé le même numéro de facture, réservé la même réservation, ou ajouté le même événement, problème, commentaire ou document. **Tenté… résultat inconnu** signifie qu’une tentative précédente n’a pas été confirmée à cet endroit : votre Machine vérifie avant de réessayer. Une somme, un bénéficiaire ou une formulation qui correspond ne suffit jamais à afficher cette mention, et elle n’apparaît jamais pour une tâche récurrente. Vous pouvez tout de même confirmer.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions pour ces jours avant de vous proposer des heures.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui où il a été rédigé.
- En attendant votre approbation, la tâche reste sous **Pour vous**, avec le statut **Préparée**. La liste précise qu’elle ne sera envoyée qu’après votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail se termine sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est également le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse fournie. Rien n’a encore été fait. »), avec **Faire** en premier. Il en va de même pour sa notification et le récap du matin. Elle indique qu’un brouillon a été envoyé uniquement une fois l’envoi effectué.
- Un brouillon qui ne peut pas encore être utilisé, comme une proposition sans son prix, affiche aussi **Vous attend** : la question apparaît sur sa ligne et **Répondre** permet d’y répondre. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que le statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement que le travail sera fait (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. À faire : envoyer le devis. » **Envoyer** reste la première action, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un élément peut encore être amélioré, sa ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, affiche la suite. **Vérifier et envoyer** affiche toujours le texte en entier.

Quand deux approches conviennent, **Autre approche**, sous le brouillon, vous permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques changements sous la zone de saisie. Appuyez sur l’un d’eux pour le demander immédiatement, comme si vous l’aviez saisi puis enregistré. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces actions n’envoie le message.

Selon la source, elle peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion indique ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est inséré en texte brut, sans couleurs ni images.
- Les mises en forme incompatibles avec l’e-mail sont d’abord supprimées, puis le message affiche le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il s’affiche, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas la mise en forme.

## En cas de blocage

- « Impossible d’envoyer cet élément depuis ici. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Pour un brouillon destiné à une page web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et l’envoie après que vous avez appuyé dessus.
- Si le statut est **Vous attend** et qu’aucun élément ne peut encore être envoyé, ouvert ou lu, la tâche affiche d’abord **Répondre** : indiquez ce dont elle a besoin pour qu’elle continue. Si seule une action que vous devez effectuer vous-même est possible, comme un paiement depuis votre compte bancaire, la tâche affiche **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans question. La tâche vous explique pourquoi.
- Vous avez demandé plusieurs choses ? Chaque question a ses propres choix ou un court champ de réponse, parfois prérempli avec votre réponse précédente. **Répondre** envoie toutes les réponses en même temps.
- On vous a demandé des informations ou des fichiers ? La tâche prépare une réponse avec les éléments trouvés et ne vous demande que ce qui manque.
- Il manque un élément que vous seul avez ? Elle vous le demande et ne prépare que ce qui peut être envoyé sans lui, comme une réponse confirmant une date. Elle ne prépare pas une réponse qui dit simplement que l’élément suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** affiche ce qu’elle a essayé.
- La tâche est bloquée parce que l’exécution elle-même a échoué ? Après la mise à jour de votre Machine, elle réessaie automatiquement cette tâche une fois.
- Elle réessaie automatiquement une exécution échouée deux fois au maximum. Ensuite, elle attend un nouvel élément, comme un nouveau message ou ce que vous écrivez dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de repli fonctionnelle que vous avez configurée. Sans solution de repli, elle réessaie au bout de quelques secondes, puis à intervalles de plus en plus longs pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF », « Réflexion » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche au statut **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous en indique la raison et le délai approximatif, par exemple « Démarre après la tâche en cours ».
- Votre Machine garde les tâches prioritaires qui peuvent être lancées dans **Pour vous**, selon l’utilisation disponible. Quand vous ouvrez le tableau de bord, elle prépare d’autres brouillons dans l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre quand la limite est réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** et connectez-vous dans le navigateur. Elle continue ensuite automatiquement. Si ce n’est pas le cas, appuyez sur **Continuer** : votre Machine vérifie d’abord à nouveau son navigateur. Si le site affiche toujours la page de connexion, elle vous l’indique au lieu de recommencer depuis le début.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche précise ce dont elle a besoin, puis affiche **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, la tâche affiche **Connecter Slack** et elle continue automatiquement une fois Slack connecté.
