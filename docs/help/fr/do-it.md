---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié tant que vous n’avez pas approuvé cette étape.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 12a8ae9d8dea575a
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations, remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez la commande et payez au moment du paiement.

Le bouton indique ce que votre Machine rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, votre Machine prépare le travail. Vous le vérifiez avant tout envoi.

Pour remplir un formulaire ou suivre un assistant étape par étape, le travail va plus vite : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent la page en direct, même entre les étapes, jusqu’à ce que le travail soit terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, elle s’affiche en plus grand avec **Arrêter** : un seul clic met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, votre Machine vérifie s’il y a de nouvelles réponses, y compris celles d’un collègue. Si la tâche a déjà été traitée, elle vous l’indique. Si votre Machine a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un flux de travail, votre Machine conserve les étapes sous forme de compétence, sans aucune donnée personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Elles apparaissent dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence ne fonctionnent plus pour trois tâches de suite, votre Machine la désactive. Elle le restera jusqu’à ce qu’une tâche ultérieure lui montre ce qui fonctionne désormais ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse revient sous forme de brouillon. **Vérifier et envoyer** l’ouvre, prête à être modifiée. Elle n’est envoyée que lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur un Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous en indique la raison.
- Si une tâche porte sur deux e-mails ou plus, un seul bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**. La dernière étape les envoie tous. Chaque e-mail n’est indiqué comme envoyé qu’une fois l’envoi effectué.
- Un e-mail s’affiche tel qu’il sera envoyé, avec le texte en gras, les listes et les liens. Un message Slack ou un message de chat est en texte brut.
- Dans la même fenêtre, **Demander des modifications** vous permet d’indiquer ce qu’il faut changer pour que votre Machine refasse le brouillon.
- Une réponse répond au dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui confirme une action, comme envoyer un formulaire, payer ou réserver, attend votre confirmation ou que vous la demandiez dans le chat. Confirmer une étape ne débloque pas les autres : la tâche ne se termine que lorsque toutes les étapes sont faites.
- La tâche et son chat indiquent ce qu’une telle étape va envoyer avant que vous appuyiez dessus. Une invitation d’agenda affiche son titre, son horaire, ses invités et précise si un lien de réunion est ajouté.
- Les agendas connectés sont pris en compte lors de la recherche d’un horaire : votre Machine consulte vos réunions de ces jours-là avant de vous proposer des créneaux.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous ne l’avez pas approuvé, la tâche reste dans **Pour vous**, avec le statut **Préparée**. La liste précise une fois que rien ne sera envoyé avant votre accord. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail s’arrête sans résultat parce que votre intervention est nécessaire (pour prendre une décision, fournir une information manquante, vous connecter ou faire un choix), la tâche affiche plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est aussi le cas si votre Machine s’est contentée de répondre ou d’expliquer (« Réponse envoyée. Rien n’a encore été fait. ») : **Faire** s’affiche en premier. Il en va de même pour la notification et le récap du matin. La tâche indique qu’un brouillon a été envoyé seulement après son envoi.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans son prix, affiche également **Vous attend** : la question apparaît sur la ligne et **Répondre** permet d’y répondre. Le brouillon reste associé à la tâche. **Envoyer** se trouve sous **⋯**, ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que la tâche affiche de nouveau **Préparée**.
- Une réponse provisoire qui promet seulement de faire le travail (« Je vous enverrai le devis ») affiche **Vous attend** : « Réponse provisoire prête. À faire : envoyer le devis. » **Envoyer** reste en première position, et la tâche reste ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un élément pourrait encore être amélioré, la ligne vous le signale : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un appui sur le texte, permet de lire la suite. **Vérifier et envoyer** affiche toujours le texte complet.

Quand deux approches conviennent, **Autre approche** sous le brouillon vous permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** propose parfois quelques retouches sous la zone de texte. Appuyez sur l’une d’elles pour la demander directement, comme si vous l’aviez saisie puis enregistrée. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces étapes n’envoie le message.

Selon la source, votre Machine peut envoyer un e-mail, un message direct Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion précise ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour mettre en gras, `Ctrl I` pour mettre en italique et `Ctrl K` pour ajouter un lien (`⌘` sur un Mac). Des boutons permettent aussi de créer une liste à puces ou une liste numérotée.
- Un lien doit commencer par https://. Le texte collé est inséré en texte brut, sans ses couleurs ni ses images.
- Les mises en forme non prises en charge par un e-mail sont supprimées avant l’envoi. Le message affiche alors le résultat. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme affiché, avec une copie en texte brut pour les applications de messagerie qui ne prennent pas en charge la mise en forme.

## Quand l’envoi est impossible

- « Impossible d’envoyer depuis cette page. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Si **Vous attend** s’affiche sans qu’il y ait encore quoi que ce soit à envoyer, ouvrir ou lire, le bouton **Répondre** apparaît en premier : indiquez ce dont la tâche a besoin pour qu’elle continue. Pour une étape que vous seul pouvez réaliser, comme un paiement dans votre banque, le bouton **Marquer comme fait** apparaît en premier.
- **Attend votre aide** signifie que la tâche a une question : appuyez sur **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans question. La tâche vous indique pourquoi.
- Vous avez posé plusieurs questions ? Chacune propose ses propres choix ou un champ court, parfois déjà rempli avec votre réponse précédente. **Répondre** envoie toutes vos réponses ensemble.
- Quelqu’un vous a demandé des informations ou des fichiers ? Votre Machine rédige la réponse avec les éléments trouvés et ne vous demande que le reste.
- Il manque une information que vous seul connaissez ? Votre Machine vous la demande et ne rédige que ce qui peut l’être sans cette information, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui dit simplement que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** demande autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier et **Détails** indique ce que votre Machine a tenté.
- La tâche est bloquée parce que l’exécution elle-même a échoué ? Après la mise à jour de votre Machine, elle réessaie cette tâche une fois automatiquement.
- Votre Machine réessaie automatiquement une exécution échouée deux fois au maximum. Ensuite, elle attend un nouvel élément, comme un nouveau message ou un message de votre part dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous l’indique et continue avec une solution de secours que vous avez configurée. Si vous n’en avez pas configuré, votre Machine réessaie à intervalles de plus en plus longs pendant six heures maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple « Lecture de l’e-mail », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche affichant **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle vous en indique la raison et le délai approximatif, par exemple « Démarre après la tâche en cours ».
- Votre Machine garde les tâches éligibles les plus prioritaires dans **Pour vous**, prêtes lorsque l’utilisation le permet. Lorsque vous ouvrez le tableau de bord, elle rédige d’autres brouillons en suivant l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** passe avant les brouillons préparés en arrière-plan. Si vous avez atteint la limite d’utilisation de votre forfait d’IA, **Faire** vous l’indique et démarre dès que la limite est réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** pour vous connecter dans le navigateur. Votre Machine reprend ensuite automatiquement. Si elle ne le fait pas, appuyez sur **Continuer** : elle vérifie d’abord à nouveau son navigateur et, si le site affiche toujours sa page de connexion, elle vous l’indique au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante interrompt la tâche. Celle-ci vous indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Votre Machine continue automatiquement une fois Slack connecté.
