---
title: Zoom
area: connections
summary: Les résumés et transcriptions de l’AI Companion pour les réunions que vous animez, ainsi que vos propres notes My Notes. Elle se contente de lire.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## Ce qu’elle lit

Le résumé de l’AI Companion pour chaque réunion Zoom que vous animez et sa transcription, si Zoom en a une : les réunions des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi votre nom et votre adresse e-mail Zoom pour savoir à qui appartiennent les réunions.

Les résumés nécessitent un forfait Zoom payant, l’activation de l’AI Companion pendant la réunion et l’absence de chiffrement de bout en bout.

Pour une réunion animée par quelqu’un d’autre, Zoom conserve vos notes IA (My Notes) dans votre propre compte Zoom. Votre Machine les lit pour les réunions Zoom de votre agenda, même lorsqu’elles sont organisées par une autre entreprise, dès que votre connexion Zoom autorise la lecture de My Notes.

Zoom vous envoie aussi un e-mail lorsque les notes sont prêtes. Après vérification que l’e-mail provient bien de Zoom et qu’il contient le résumé, la réunion l’affiche jusqu’à l’arrivée de la copie de Zoom. Si l’e-mail contient seulement un lien, la réunion affiche **Notes dans Zoom**, qui ouvre les notes dans Zoom.

## Ce qu’elle en fait

Chaque résumé est associé à la réunion correspondante dans votre agenda. Il apparaît dans les **Notes** de cette réunion, et la transcription dans sa **Transcription**, avec la mention **De Zoom**, à côté de tout ce que vous avez ajouté. Votre Machine crée des tâches à partir des prochaines étapes qui vous reviennent. Rien n’est envoyé tant que vous ne l’envoyez pas.

## Ce qu’elle peut faire

Elle ne fait que lire, et uniquement vos propres réunions. Elle ne crée, ne modifie ni ne supprime jamais rien dans Zoom. Votre connexion Zoom reste sur votre Machine.

## Connecter Zoom

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis accédez à **Plus de sources**.
2. Ouvrez Zoom, choisissez Professionnel ou Personnel, puis cliquez sur **Connecter Zoom**.
3. Connectez-vous à Zoom et autorisez The Machine (créée par Salesflare).

Ou, dans le tableau de bord : ouvrez **Connexions**, puis **Réunions**, sélectionnez Zoom et cliquez sur **Se connecter avec Zoom**. Une fois la connexion terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Réunions**, sélectionnez Zoom et cliquez sur **Se connecter avec Zoom**.

Une connexion Maton existante continue de fonctionner. Ouvrez-la et cliquez sur **Se connecter avec Zoom**. Utilisez le même compte Zoom pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Zoom, **Détails** et enfin **Déconnecter**. La lecture s’arrête. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de Zoom sur votre page de configuration.

## Désinstaller l’application sur Zoom

Connectez-vous sur marketplace.zoom.us, ouvrez Gérer, puis Applications ajoutées, et supprimez The Machine. Elle ne pourra plus rien lire. Les données déjà importées restent sur votre Machine jusqu’à ce que vous les supprimiez : consultez [Annuler et supprimer](cancel-and-delete.md).
