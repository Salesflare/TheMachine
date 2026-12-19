---
title: Faire et ce qui est envoyé
area: cards
summary: Faire prépare le travail. Rien n’est envoyé, payé ni modifié avant votre approbation.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: ac84e6ca90d33784
---
## Ce que fait Faire

**Faire** demande à votre Machine de préparer la tâche : rédiger une réponse, chercher des informations ou remplir un formulaire. Elle utilise vos comptes et son propre navigateur, comme vous le feriez.

Pour une tâche d’achat, **Faire** peut [trouver des produits avec Shop](shop.md). Vous choisissez un article, puis vous vérifiez et payez au moment du paiement.

Le bouton indique ce qu’elle rédige : **Rédiger une réponse** pour répondre à un e-mail ou à un message de chat, **Rédiger un e-mail** ou **Rédiger un message** pour en créer un, et **Rédiger** pour un document. Pour tout le reste, comme une réservation, un paiement ou un formulaire, le bouton indique **Faire**. Dans tous les cas, elle prépare seulement le travail : vous le vérifiez avant tout envoi.

Le remplissage d’un formulaire ou la navigation dans un assistant est plus rapide : un modèle rapide clique et saisit les valeurs, puis votre Machine vérifie le résultat. Ce modèle ne saisit jamais de mot de passe ni de code et s’arrête avant tout clic qui envoie, paie ou supprime quelque chose.

Pendant que votre Machine travaille dans son navigateur, la tâche et son chat affichent la page en direct, y compris entre les étapes, jusqu’à ce que le travail soit terminé. Cliquez sur l’image pour ouvrir le navigateur. Dans la tâche, la page s’ouvre en plus grand, avec **Arrêter** : un clic met immédiatement fin à cette exécution.

Avant un suivi ou un transfert, elle vérifie si de nouvelles réponses sont arrivées, y compris celles d’un collègue. Si la demande a déjà été traitée, la tâche l’indique. Si elle a modifié un document ou une page, la tâche contient un lien vers celui-ci.

Quand une tâche difficile aboutit sur un site ou dans un flux de travail, votre Machine en conserve les étapes sous forme de compétence, sans aucune information personnelle. Les tâches suivantes sur ce site s’en servent comme guide, jamais comme autorisation : l’envoi ou le paiement attend toujours votre accord. Ces compétences apparaissent dans **Apprentissage > Compétences**, sous **Appris lors d’une tâche**.

Si les étapes d’une compétence échouent sur trois tâches consécutives, votre Machine la désactive. Elle le fera jusqu’à ce qu’une tâche ultérieure montre ce qui fonctionne maintenant ou que vous la réactiviez.

## Rien n’est envoyé sans votre accord

- Une réponse est préparée sous forme de brouillon. **Vérifier et envoyer** l’ouvre pour que vous puissiez la modifier. Elle est envoyée uniquement lorsque vous appuyez sur **Envoyer maintenant** (ou sur Ctrl+Entrée, ⌘Entrée sur un Mac).
- Le bouton affiche **Envoi…** pendant l’enregistrement de vos modifications et le lancement de l’envoi. Si l’enregistrement échoue, le bouton réapparaît et la fenêtre vous indique pourquoi.
- Si une tâche comprend au moins deux e-mails, un seul bouton dans son chat permet de tous les vérifier. Ils s’affichent l’un après l’autre avec **Suivant**, puis la dernière étape les envoie tous. Chacun est indiqué comme envoyé uniquement après son envoi.
- Un e-mail s’affiche tel qu’il apparaîtra, avec du texte en gras, des listes et des liens. Un message Slack ou de chat est en texte brut.
- **Demander des modifications** dans la même fenêtre : indiquez les changements souhaités et votre Machine refait le brouillon.
- Une réponse porte sur le dernier e-mail du fil, et la source de la tâche ouvre cet e-mail.
- Une étape qui valide une action, comme envoyer, payer ou réserver, attend votre confirmation ou que vous le demandiez dans le chat. La confirmation d’une étape ne débloque pas les autres : la tâche se ferme uniquement quand toutes les étapes sont terminées.
- La tâche et son chat indiquent ce qu’une telle étape va envoyer avant que vous appuyiez dessus. Une invitation à un événement de l’agenda affiche son titre, son horaire, ses invités et indique si un lien de réunion sera ajouté.
- Les agendas connectés sont pris en compte pour rechercher un horaire : votre Machine consulte vos réunions de ces jours-là avant de vous proposer des horaires.
- Dans le chat d’une tâche, un brouillon n’est jamais envoyé dans le même message que celui qui l’a rédigé.
- Tant que vous n’avez pas approuvé le résultat, la tâche reste sous **Pour vous**, avec le statut **Préparée**. La liste indique une seule fois que rien ne sera envoyé avant votre approbation. **Préparée** signifie qu’un brouillon ou un résultat est prêt à être approuvé. Si le travail s’arrête sans résultat parce qu’elle a besoin de vous (pour une décision, une information manquante, une connexion ou un choix), la tâche affiche plutôt **Vous attend**, avec une ligne qui précise ce dont elle a besoin. C’est aussi le cas si elle s’est contentée de répondre ou d’expliquer (« Réponse fournie. Rien n’a encore été fait. »), avec **Faire** en premier. La même règle s’applique à sa notification et au récap du matin. Elle indique qu’un brouillon a été envoyé uniquement après son envoi.
- Un brouillon qui ne peut pas encore être utilisé, par exemple une proposition sans son prix, affiche aussi **Vous attend** : la question apparaît dans la ligne et **Répondre** permet d’y accéder. Le brouillon reste dans la tâche, avec **Envoyer** sous **⋯** ou **Copier le brouillon** au-dessus des boutons. Ajoutez vous-même l’information manquante pour que son statut redevienne **Préparée**.
- Une réponse d’attente, qui promet seulement de faire le travail (« Je vous enverrai le devis »), affiche **Vous attend** : « Réponse d’attente prête. Il reste à envoyer le devis. » **Envoyer** reste en premier et la tâche demeure ouverte après l’envoi.
- Un brouillon qui peut être envoyé tel quel reste **Préparée**. Si un point pourrait encore être amélioré, la ligne le précise : « Le brouillon est prêt. Une question : … ».
- Un long brouillon affiche ses 3 premières lignes. **Afficher plus**, ou un clic sur le texte, permet de lire la suite. **Vérifier et envoyer** affiche toujours le texte complet.

Quand deux approches conviennent, **Autre approche** sous le brouillon permet de lire la seconde. **Utiliser ce brouillon** remplace le premier. Vous pouvez ensuite le vérifier, le modifier ou l’envoyer comme d’habitude. La plupart des brouillons ne proposent qu’une seule approche.

**Demander des modifications** suggère parfois quelques changements sous le champ de texte. Appuyez sur l’un d’eux pour le demander immédiatement, comme si vous l’aviez saisi et enregistré. Pour demander autre chose, saisissez votre propre instruction. Aucune de ces actions n’envoie le message.

Selon la source, votre Machine peut envoyer un e-mail, un message privé Slack ou un message WhatsApp, Telegram, LinkedIn ou X. L’article de chaque connexion précise ce qu’elle peut envoyer.

## Modifier un e-mail

- Utilisez les boutons au-dessus du texte, ou `Ctrl B` pour le gras, `Ctrl I` pour l’italique et `Ctrl K` pour un lien (`⌘` sur un Mac). Des boutons permettent aussi de créer une liste à puces ou numérotée.
- Un lien doit commencer par https://. Le texte collé est inséré en texte brut, sans couleurs ni images.
- Les mises en forme incompatibles avec les e-mails sont d’abord supprimées, et le message vous montre à quoi il ressemblera. Appuyez de nouveau sur **Envoyer maintenant** pour l’envoyer.
- L’e-mail est envoyé exactement comme il apparaît, avec une copie en texte brut pour les applications de messagerie qui n’affichent pas la mise en forme.

## Quand l’envoi est impossible

- « Impossible d’envoyer ceci depuis cette page. » signifie que vous devez copier le brouillon avec **Copier le brouillon** et l’envoyer vous-même.
- Pour un brouillon destiné à une page Web, comme un formulaire ou une publication, le bouton indique **Faire** : votre Machine remplit la page dans son navigateur et la soumet après votre clic.
- Si **Vous attend** apparaît sans contenu pouvant être envoyé, ouvert ou lu, la tâche propose d’abord **Répondre** : indiquez ce dont elle a besoin et elle poursuivra. Si une étape ne peut être effectuée que par vous, comme un paiement dans votre banque, elle propose **Marquer comme fait**.
- **Attend votre aide** signifie qu’elle a une question : **Répondre**. **Bloqué** signifie qu’elle s’est arrêtée sans avoir de question. La tâche vous indique pourquoi.
- Plusieurs questions ? Chacune a ses propres choix ou un champ à remplir, parfois prérempli avec votre réponse précédente. **Répondre** les envoie toutes en même temps.
- Quelqu’un vous a demandé des informations ou des fichiers ? Votre Machine rédige une réponse à partir de ce qu’elle a trouvé et ne vous demande que le reste.
- Il manque quelque chose que vous seul possédez ? Elle vous le demande et ne rédige que ce qui peut être envoyé sans cette information, comme une réponse confirmant une date. Elle ne rédige pas une réponse qui dit simplement que l’information suivra.
- **Réessayer** relance la tâche. **Demander des modifications** permet de demander autre chose. Pour une tâche bloquée, **Réessayer** apparaît en premier, et **Détails** affiche ce qu’elle a tenté.
- Si la tâche est bloquée parce que l’exécution a échoué, votre Machine la relance une fois après sa mise à jour.
- Elle relance automatiquement une exécution en échec au maximum deux fois. Ensuite, elle attend un nouvel élément, comme un nouveau message ou votre réponse dans son chat, ou que vous appuyiez sur **Réessayer**.
- Si le service d’IA est surchargé ou cesse brièvement de répondre, la tâche vous en informe et continue avec une solution de remplacement fonctionnelle que vous avez configurée. Sans solution de remplacement, elle réessaie à intervalles de plus en plus longs pendant six heures au maximum, sans utiliser ses tentatives habituelles. Si elle ne peut toujours pas continuer, appuyez sur **Réessayer**.
- Pendant la préparation, la tâche indique en termes simples ce que fait votre Machine, par exemple « Lecture des e-mails », « Lecture du PDF » ou « Rédaction du brouillon ». Les étapes détaillées restent dans le chat de la tâche.
- Une tâche marquée **En préparation…** démarre en quelques secondes. Si elle doit attendre, elle indique pourquoi et donne une estimation, par exemple « Démarre après la tâche en cours ».
- Votre Machine garde les tâches prioritaires admissibles prêtes dans **Pour vous**, dans la limite de l’utilisation disponible. Quand vous ouvrez le tableau de bord, elle prépare d’autres brouillons en suivant l’ordre de la liste. Les brouillons attendent pendant que vous utilisez **Faire** ou demandez quelque chose dans le chat d’une tâche. Rien n’est envoyé sans votre accord.
- **Faire** est prioritaire sur les brouillons préparés en arrière-plan. Si la limite d’utilisation de votre forfait d’IA est atteinte, **Faire** vous l’indique et démarre quand la limite est réinitialisée.
- Un site vous demande de vous connecter : appuyez sur **Se connecter**, ou sur **Ouvrir le navigateur** et connectez-vous dans le navigateur. Votre Machine reprend ensuite automatiquement. Si elle ne le fait pas, appuyez sur **Continuer** : elle vérifie d’abord de nouveau son navigateur et, si le site affiche toujours l’écran de connexion, elle vous le signale au lieu de recommencer.
- Un code envoyé sur votre téléphone ou une autorisation manquante l’arrête. La tâche vous indique ce dont elle a besoin, puis propose **Continuer** ou **Réessayer**. Si une source n’est pas connectée, comme Slack, **Connecter Slack** apparaît dans la tâche. Votre Machine reprend automatiquement une fois Slack connecté.
