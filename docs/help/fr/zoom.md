---
title: Zoom
area: connections
summary: Les résumés et transcriptions de l’AI Companion pour les réunions que vous organisez, ainsi que vos propres notes. L’intégration ne fait que lire.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## Ce que l’intégration lit

Le résumé de l’AI Companion pour chaque réunion Zoom que vous organisez, ainsi que sa transcription si Zoom en propose une : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi votre nom et votre adresse e-mail Zoom pour savoir à qui sont les réunions.

Les résumés nécessitent un forfait Zoom payant, l’AI Companion activé pendant la réunion et l’absence de chiffrement de bout en bout.

Pour une réunion organisée par quelqu’un d’autre, Zoom conserve vos notes IA (My Notes) dans votre propre compte Zoom. Votre Machine les lit pour les réunions Zoom de votre agenda, même si elles sont organisées par une autre entreprise, dès que votre connexion Zoom autorise la lecture de My Notes.

Zoom vous envoie aussi un e-mail lorsque les notes sont prêtes. Si cet e-mail est vérifié comme provenant bien de Zoom et contient le résumé, celui-ci s’affiche dans la réunion jusqu’à ce que la copie de Zoom soit disponible. S’il ne contient qu’un lien, la réunion affiche **Notes dans Zoom**, qui permet de les ouvrir dans Zoom.

## Ce que l’intégration en fait

Chaque résumé est associé à la réunion correspondante dans votre agenda. Il apparaît dans **Notes** de cette réunion, et la transcription dans **Transcription**, avec la mention **De Zoom**, à côté des éléments que vous avez ajoutés. Votre Machine crée des tâches à partir des prochaines étapes qui vous reviennent. Rien n’est envoyé tant que vous ne l’envoyez pas.

## Ce que l’intégration peut faire

Elle ne fait que lire, et uniquement vos propres réunions. Elle ne crée, ne modifie et ne supprime jamais rien dans Zoom. Votre connexion Zoom reste sur votre Machine.

## Connecter l’intégration

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup, puis accédez à **Plus de sources**.
2. Ouvrez Zoom, choisissez professionnel ou personnel, puis cliquez sur **Connecter Zoom**.
3. Connectez-vous à Zoom et autorisez The Machine (créée par Salesflare).

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **Réunions**, choisissez Zoom, puis cliquez sur **Se connecter avec Zoom**. Une fois l’opération terminée, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Réunions**, choisissez Zoom et cliquez sur **Se connecter avec Zoom**.

## Retirer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez Zoom, puis **Détails** et cliquez sur **Déconnecter**. L’intégration cesse alors de lire vos données. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de Zoom sur votre page de configuration.

## Désinstaller l’intégration dans Zoom

Connectez-vous à marketplace.zoom.us, ouvrez Manage, puis Added Apps, et supprimez The Machine. Elle ne pourra alors plus rien lire. Les données déjà importées restent sur votre Machine jusqu’à ce que vous les supprimiez : consultez [Annuler et supprimer](cancel-and-delete.md).
