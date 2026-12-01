---
title: Saisie vocale
area: cards
summary: Parlez au lieu de taper. Vos paroles s’affichent dans la zone de message pour que vous puissiez les vérifier. Rien n’est envoyé.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2286de272ef11d1e
---
## Parler au lieu de taper

Touchez le micro dans une zone de message : le chat d’une tâche, **Nouvelle tâche**, **Aide** ou la zone où vous modifiez un brouillon. Parlez, puis touchez la coche. Vous pouvez aussi maintenir le micro enfoncé pendant que vous parlez, puis le relâcher quand vous avez terminé.

Pendant l’écoute, la zone affiche un minuteur et ce qui a été entendu jusque-là. Touchez la croix pour arrêter sans rien conserver. L’enregistrement s’arrête automatiquement au bout de 2 minutes.

Le texte s’affiche dans la zone, à l’endroit où se trouvait votre curseur. Rien n’est envoyé : relisez-le, modifiez ce que vous voulez, puis envoyez-le vous-même.

## Où va votre voix

Choisissez une option dans **Paramètres**, **Général**, sous **Saisie vocale**. Une courte ligne indique celle qui est utilisée.

- **Automatique** (par défaut) : OpenAI transcrit l’enregistrement lorsque votre Machine utilise OpenAI (avec une clé OpenAI ou un forfait ChatGPT qui prend en charge l’audio). Sinon, votre Machine le fait elle-même et l’enregistrement ne la quitte jamais.
- **Sur cette Machine** : toujours sur votre Machine, même si OpenAI est configuré.
- **Avec OpenAI** : toujours avec OpenAI.

L’enregistrement est supprimé dès que le texte est retranscrit.

## Préparation

Pour convertir elle-même la parole en texte, votre Machine télécharge d’abord un modèle de reconnaissance vocale (150 à 500 Mo) en arrière-plan, quand elle est peu sollicitée. Pendant ce temps, les Paramètres affichent **Préparation en cours (en arrière-plan)**. Cette étape est ignorée lorsqu’OpenAI est utilisé.

En attendant, **Automatique** utilise la reconnaissance vocale de votre navigateur si celui-ci en propose une, et l’indique sous la zone. Certains navigateurs envoient l’enregistrement à leur fabricant. Si vous choisissez **Sur cette Machine**, l’enregistrement reste en attente et la zone affiche « Préparation de la saisie vocale… » avec le temps restant.

## Paramètres

- **Transcrit** : **Automatique**, **Sur cette Machine** ou **Avec OpenAI**.
- **Précision** (uniquement sur votre Machine) : **Plus précis** fonctionne mieux pour la plupart des langues. **Plus rapide** est plus rapide, mais fait davantage d’erreurs. C’est l’option par défaut sur une Machine Standard.
- **Langue** : **Détecter** fonctionne avec toutes les langues de l’application. Choisir la vôtre est un peu plus rapide.

Pour parler à voix haute avec The Machine, consultez [Parler en direct](talk-live.md).

## En cas de problème

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur. Dans l’application mobile, l’autorisation se trouve dans les permissions de l’application.
- **Le microphone est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Aucun microphone détecté** : branchez-en un et réessayez.
- **Le microphone n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **Impossible de joindre votre Machine** : votre enregistrement est conservé et retranscrit lorsque votre Machine est de nouveau disponible. Pour réessayer plus tôt, touchez **Essayer maintenant**.
- **Je n’ai rien entendu** : rapprochez-vous du micro ou parlez un peu plus longtemps.
