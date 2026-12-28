---
title: Zoom
area: connections
summary: Les résumés et les transcriptions d’AI Companion pour les réunions que vous animez, ainsi que vos notes My Notes. Votre Machine se contente de lire.
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## Ce que votre Machine lit

Le résumé de chaque réunion Zoom que vous animez et sa transcription, si Zoom en a une : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi votre nom et votre adresse e-mail Zoom pour savoir à qui appartiennent les réunions.

Les résumés nécessitent un forfait Zoom payant, AI Companion activé pendant la réunion et l’absence de chiffrement de bout en bout.

Pour les réunions animées par quelqu’un d’autre, Zoom conserve vos notes IA (My Notes) dans votre propre compte Zoom. Votre Machine les lit pour les réunions Zoom de votre agenda, même lorsqu’elles sont organisées par une autre entreprise, dès que votre connexion Zoom autorise la lecture de My Notes.

Zoom vous envoie aussi un e-mail lorsque les notes sont prêtes. Une fois l’e-mail vérifié comme provenant bien de Zoom et si le résumé s’y trouve, la réunion l’affiche jusqu’à l’arrivée de la copie de Zoom. Si l’e-mail contient uniquement un lien, la réunion affiche **Notes dans Zoom**, qui permet de les ouvrir dans Zoom.

## Ce qu’elle en fait

Chaque résumé est associé à la réunion correspondante dans votre agenda. Il apparaît dans les **Notes** de cette réunion, et la transcription dans sa **Transcription**, avec la mention **De Zoom**, à côté de tout ce que vous avez ajouté. Votre Machine crée des tâches à partir des prochaines étapes qui vous concernent. Rien n’est envoyé tant que vous ne l’envoyez pas.

## Ce qu’elle peut faire

Votre Machine se contente de lire, et uniquement vos propres réunions. Elle ne crée, ne modifie ni ne supprime jamais rien dans Zoom. Votre connexion Zoom reste sur votre Machine.

## Connecter Zoom

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis accédez à **Plus de sources**.
2. Ouvrez Zoom, choisissez un compte professionnel ou personnel, puis appuyez sur **Connecter Zoom**.
3. Connectez-vous à Zoom et autorisez The Machine (créée par Salesflare).

Vous pouvez aussi accéder à **Connexions**, puis à **Réunions** dans le tableau de bord, choisir Zoom et appuyer sur **Se connecter avec Zoom**. Vous reviendrez au tableau de bord une fois la procédure terminée.

Sur votre propre ordinateur, une fois qu’elle est [associée à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Réunions**, choisissez Zoom et appuyez sur **Se connecter avec Zoom**.

Une connexion Maton existante reste fonctionnelle. Ouvrez-la et appuyez sur **Se connecter avec Zoom**. Utilisez le même compte Zoom pour conserver votre historique et vos paramètres.

## Déconnecter Zoom

- Dans le tableau de bord, ouvrez **Connexions**, choisissez Zoom, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Zoom sur votre page de configuration.

## Désinstaller dans Zoom

Connectez-vous sur marketplace.zoom.us, ouvrez Gérer, puis Applications ajoutées, et supprimez The Machine. Elle ne pourra alors plus rien lire. Les données déjà importées restent sur votre Machine jusqu’à leur suppression. Consultez [Annuler et supprimer](cancel-and-delete.md).
