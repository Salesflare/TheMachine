---
title: Saisie vocale
area: cards
summary: Parlez au lieu de taper. Vos paroles s’affichent dans la zone de message pour que vous puissiez les vérifier. Rien n’est envoyé.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2643a776bdb3c086
---
## Parlez au lieu de taper

Appuyez sur le micro dans une zone de message : le chat d’une tâche, **Nouvelle tâche**, **Aide** ou la zone de modification d’un brouillon. Parlez, puis appuyez sur la coche. Vous pouvez aussi maintenir le bouton du micro enfoncé pendant que vous parlez, puis le relâcher quand vous avez terminé.

Pendant l’écoute, la zone affiche un minuteur et ce qu’elle a compris jusque-là. Appuyez sur la croix pour arrêter sans rien conserver. L’enregistrement s’arrête automatiquement au bout de 2 minutes.

Le texte s’affiche dans la zone, à l’endroit où se trouvait votre curseur. Rien n’est envoyé : relisez-le, modifiez ce que vous voulez, puis envoyez-le vous-même.

## Où votre voix est transcrite

Choisissez l’option dans **Paramètres**, **Général**, sous **Saisie vocale**. Une courte indication précise celle qui est utilisée.

- **Automatique** (par défaut) : OpenAI transcrit l’enregistrement lorsque votre Machine utilise OpenAI (avec une clé OpenAI ou un forfait ChatGPT compatible avec l’audio). Sinon, votre Machine le transcrit elle-même et l’enregistrement ne la quitte jamais.
- **Avec Microsoft Azure** : sur une Machine hébergée sans OpenAI, ou avec votre propre clé Azure pour **Parler en direct**, **Automatique** peut vous demander une fois si ce que vous dites peut être envoyé à Microsoft Azure pour être transcrit. L’audio n’est pas conservé. Les messages vocaux envoyés à votre propre bot Telegram et les notes vocales WhatsApp passent alors par le même service, jusqu’à 300 minutes par mois. Au-delà, votre Machine prend le relais jusqu’au 1er. Avec votre propre clé, il n’y a pas de limite. Choisissez **Garder sur cette Machine** pour que rien ne soit envoyé à Microsoft Azure. [Écouter toute la journée](wear-os.md#listen-all-day) n’envoie jamais l’audio à Microsoft Azure.
- **Sur cette Machine** : toujours sur votre Machine, même si vous avez configuré OpenAI. Cela vaut aussi pour les messages vocaux envoyés à [votre propre bot Telegram](telegram.md).
- **Avec OpenAI** : la transcription se fait toujours avec OpenAI.

Sans OpenClaw, le modèle de reconnaissance vocale indiqué pour votre adresse IA personnelle est utilisé en premier, après avoir transcrit un court enregistrement de test. Un forfait ChatGPT seul ne suffit pas dans ce cas, alors votre Machine effectue la transcription.

L’enregistrement est supprimé dès que le texte est récupéré.

## Préparation

Pour transcrire la parole directement sur votre Machine, elle télécharge d’abord en arrière-plan un modèle de reconnaissance vocale (40 à 500 Mo), quand elle est au calme. Pendant ce temps, **Paramètres** affiche **Préparation (en arrière-plan)**. Cette étape est ignorée lorsque votre Machine utilise OpenAI.

En attendant, **Automatique** utilise la reconnaissance vocale intégrée à votre navigateur, si celui-ci en propose une, et l’indique sous la zone. Certains navigateurs envoient l’enregistrement à leur éditeur. Si vous choisissez **Sur cette Machine**, votre enregistrement attend et la zone affiche « Préparation de la voix… » avec le temps restant.

## Paramètres

- **Transcrit** : **Automatique**, **Sur cette Machine** ou **Avec OpenAI**.
- **Précision** (sur votre Machine, lorsqu’elle dispose de plusieurs modèles) : **Plus précis** convient le mieux à la plupart des langues. **Plus rapide** transcrit plus vite, mais fait davantage d’erreurs. C’est l’option par défaut sur une Machine Standard.
- **Langue** : **Détecter** fonctionne avec toutes les langues de l’application. Choisir la vôtre est un peu plus rapide.
- **Votre voix** (uniquement si l’expérience d’étiquetage des voix est activée pour [Écouter toute la journée](wear-os.md#listen-all-day)) : ce que votre Machine a appris à partir de vos extraits, pour que ses notes puissent indiquer ce que vous avez dit. **Supprimer** efface ces données.

Pour parler à The Machine en direct, à voix haute, consultez [Parler en direct](talk-live.md).

## Si ça ne fonctionne pas

Si rien ne se passe quand vous appuyez sur le micro, commencez par les deux premières solutions.

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur. Dans l’application mobile, vérifiez les autorisations de l’application.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Aucun microphone détecté** : connectez-en un, puis réessayez.
- **Impossible de démarrer le microphone** : une autre application l’utilise peut-être. Fermez cette application, puis réessayez.
- **Impossible de joindre votre Machine** : votre enregistrement est conservé et transcrit lorsque votre Machine est de nouveau disponible. Pour réessayer plus tôt, appuyez sur **Essayer maintenant**.
- **Aucune parole détectée** : rapprochez-vous du micro ou parlez un peu plus longtemps.
