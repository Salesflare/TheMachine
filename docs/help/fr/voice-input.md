---
title: Saisie vocale
area: cards
summary: Parlez au lieu de taper. Vos paroles s’affichent dans le champ de message pour que vous puissiez les vérifier. Rien n’est envoyé.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 9dc9d7a919be8e9e
---
## Parler au lieu de taper

Appuyez sur le micro dans une zone de message : dans le chat d’une tâche, **Nouvelle tâche**, **Aide** ou le champ de modification d’un brouillon. Parlez, puis appuyez sur la coche. Vous pouvez aussi maintenir le micro enfoncé pendant que vous parlez, puis le relâcher quand vous avez terminé.

Pendant l’écoute, un minuteur et les paroles reconnues jusque-là s’affichent dans le champ. Appuyez sur la croix pour arrêter sans rien conserver. L’enregistrement s’arrête automatiquement au bout de 2 minutes.

Le texte s’affiche dans le champ, à l’emplacement de votre curseur. Rien n’est envoyé : relisez-le, modifiez ce que vous voulez, puis envoyez-le vous-même.

## Où va votre voix

Choisissez une option dans **Paramètres**, **Général**, sous **Saisie vocale**. Une courte indication précise celle qui est utilisée.

- **Automatique** (par défaut) : OpenAI transcrit l’enregistrement lorsque votre Machine utilise OpenAI (avec une clé OpenAI ou un forfait ChatGPT qui prend en charge l’audio). Sinon, votre Machine le fait elle-même et l’enregistrement ne la quitte jamais.
- **Sur cette Machine** : la transcription se fait toujours sur votre Machine, même si OpenAI est configuré.
- **Avec OpenAI** : la transcription se fait toujours avec OpenAI.

L’enregistrement est supprimé dès que le texte est retranscrit.

## Préparation

Pour transcrire la voix elle-même, votre Machine télécharge d’abord un modèle vocal (150 à 500 MB) en arrière-plan, quand elle est inactive. Pendant ce temps, les Paramètres indiquent **Préparation en cours (en arrière-plan)**. Cette étape est ignorée quand OpenAI est utilisé.

D’ici là, **Automatique** utilise la reconnaissance vocale intégrée à votre navigateur, si elle est disponible, et l’indique sous le champ. Certains navigateurs envoient l’enregistrement à leur fabricant. Si vous choisissez **Sur cette Machine**, votre enregistrement attend et le champ affiche « Préparation de la saisie vocale… » avec le temps restant.

## Paramètres

- **Transcrit** : **Automatique**, **Sur cette Machine** ou **Avec OpenAI**.
- **Précision** (uniquement sur votre Machine) : **Plus précis** donne de meilleurs résultats dans la plupart des langues. **Plus rapide** est plus rapide, mais comporte plus d’erreurs. C’est l’option par défaut sur une Machine Standard.
- **Langue** : **Détecter** fonctionne avec toutes les langues de l’application. Choisir la vôtre est un peu plus rapide.
- **Votre voix** (uniquement si l’expérience des étiquettes vocales est activée pour [Écouter toute la journée](wear-os.md#listen-all-day)) : ce que votre Machine a appris à partir de vos extraits audio, pour que ses notes puissent indiquer ce que vous avez dit. **Supprimer** efface ces informations.

Pour parler à voix haute avec The Machine, consultez [Parler en direct](talk-live.md).

## En cas de problème

Si rien ne se passe quand vous appuyez sur le micro, commencez par vérifier les deux premiers points.

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur. Dans l’application mobile, cette option se trouve dans les autorisations de l’application.
- **Le microphone est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Aucun microphone détecté** : connectez-en un et réessayez.
- **Le microphone n’a pas pu démarrer** : une autre application est peut-être en train de l’utiliser. Fermez cette application et réessayez.
- **Impossible de joindre votre Machine** : votre enregistrement est conservé et transcrit dès que votre Machine est de nouveau disponible. Pour réessayer plus tôt, appuyez sur **Essayer maintenant**.
- **Je n’ai rien entendu** : rapprochez-vous du micro ou parlez un peu plus longtemps.
