---
title: Zoom
area: connections
summary: L’AI Companion résume et transcrit les réunions que vous organisez, ainsi que vos propres notes My Notes. La connexion est en lecture seule.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## Ce qu’elle lit

Le résumé de l’AI Companion pour chaque réunion Zoom que vous organisez, et sa transcription si Zoom en a une : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi votre nom et votre adresse e-mail Zoom pour savoir à qui appartiennent les réunions.

Les résumés nécessitent un forfait Zoom payant, l’AI Companion activé pendant la réunion et l’absence de chiffrement de bout en bout.

Pour une réunion organisée par quelqu’un d’autre, Zoom conserve vos notes IA (My Notes) dans votre propre compte Zoom. Votre Machine les lit pour les réunions Zoom de votre agenda, même lorsqu’elles sont organisées par une autre entreprise, dès que votre connexion Zoom autorise la lecture de My Notes.

Zoom vous envoie aussi un e-mail lorsque les notes sont prêtes. Si cet e-mail est vérifié comme provenant bien de Zoom et qu’il contient le résumé, la réunion l’affiche jusqu’à ce que la copie de Zoom soit disponible. S’il contient seulement un lien, la réunion affiche **Notes dans Zoom**, qui ouvre les notes dans Zoom.

## Ce qu’elle en fait

Chaque résumé est associé à la réunion correspondante dans votre agenda. Il s’affiche dans **Notes** pour cette réunion, et la transcription dans **Transcription**, avec la mention **De Zoom**, à côté de tout ce que vous avez ajouté. Votre Machine crée des tâches à partir des prochaines étapes qui vous reviennent. Rien n’est envoyé tant que vous ne l’envoyez pas.

## Ce qu’elle peut faire

Elle se contente de lire, et uniquement les réunions que vous organisez. Elle ne crée, ne modifie et ne supprime jamais rien dans Zoom. Votre connexion Zoom reste sur votre Machine.

## Connecter Zoom

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup, puis accédez à **Autres sources**.
2. Ouvrez Zoom, choisissez le compte professionnel ou personnel, puis appuyez sur **Connecter Zoom**.
3. Connectez-vous à Zoom et autorisez The Machine (créée par Salesflare).

Ou, dans le tableau de bord : **Connexions**, **Réunions**, choisissez Zoom, puis appuyez sur **Se connecter avec Zoom**. Une fois terminé, vous revenez au tableau de bord.

Sur votre propre ordinateur, une fois [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Réunions**, choisissez Zoom et appuyez sur **Se connecter avec Zoom**.

Une connexion Maton existante continue de fonctionner. Ouvrez cette connexion, puis appuyez sur **Se connecter avec Zoom**. Utilisez le même compte Zoom pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Zoom, appuyez sur **Détails**, puis sur **Déconnecter**. La lecture s’arrête. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Zoom sur votre page de configuration.

## Désinstaller l’application dans Zoom

Connectez-vous à marketplace.zoom.us, ouvrez Manage, puis Added Apps, et supprimez The Machine. Elle ne pourra plus rien lire. Les données déjà importées restent sur votre Machine jusqu’à ce que vous les supprimiez : consultez [Annuler et supprimer](cancel-and-delete.md).
