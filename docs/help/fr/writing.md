---
title: Rédaction
area: settings
summary: Vos signatures e-mail et quelques lignes par canal pour définir votre style d’écriture. Les brouillons les respectent.
covers: settings:writing
code: dashboard.html, machine/sending/signatures.py, machine/authorship.py, machine/learning/loop.py
order: 3
keywords: tone, style, voice, write like me, sound like me, my style, wording, formal, informal
translated: 82e30297e2a9a95d
---
## Signatures

Dans **Paramètres**, **Rédaction**, chaque compte e-mail a une signature pour les e-mails que vous envoyez. **Importer depuis Gmail** récupère celle de Gmail. Pour Outlook, **Chercher dans les e-mails envoyés** la retrouve dans vos messages envoyés. Modifiez-la à votre goût, puis cliquez sur **Enregistrer**, qui apparaît dès que vous changez quelque chose.

## Votre style d’écriture

Quelques lignes par canal, comme les e-mails ou Slack, et une pour tous les canaux. Les brouillons les respectent. Elles sont mises à jour automatiquement à partir de vos messages, notes et modifications. Modifiez une ligne et cliquez sur **Enregistrer**, ou **Retirer**.

Tant qu’elle ne connaît pas votre style, l’assistante rédige des brouillons simples : phrases courtes, mots courants, et à peu près aussi longs que le message auquel ils répondent. Quand vous écrivez plus longuement ou dans un style plus formel, vos consignes priment.

Une réponse dans un chat, comme sur WhatsApp, Telegram, Slack ou Teams, est à peu près aussi longue que vos messages récents avec cette personne, si vous en avez écrit suffisamment. Sinon, elle se limite à une ou deux phrases.

Le plus rapide pour lui apprendre votre style : modifiez un brouillon avant de l’envoyer. Elle apprend de vos modifications.

Elle apprend uniquement à partir de ce que vous avez écrit vous-même. Pour les e-mails, elle consulte vos messages envoyés. Un brouillon envoyé tel quel ne compte jamais comme un texte que vous avez écrit, même si vous avez choisi l’alternative proposée.

Vous avez déjà utilisé OpenClaw ? Les brouillons utilisent son `USER.md`, pas son `AGENTS.md` ni son `SOUL.md`. Gardez les règles sur la rédaction des brouillons dans `USER.md`, ou indiquez-les avec **Demander des modifications**.

### Elle continue d’apprendre

Environ deux fois par jour, lorsqu’il y a suffisamment de nouveautés, elle examine les brouillons que vous avez modifiés, les tâches que vous avez écartées ou mises en attente, ainsi que les corrections dans le chat d’une tâche. Elle apporte ensuite quelques petites modifications à votre style d’écriture, à vos règles et à vos faits. Ces vérifications sont suspendues lorsque vous approchez des limites de votre forfait.

**Apprentissage**, **Modifications** affiche chaque mise à jour et sa raison. **Annuler** l’annule. Les lignes que vous avez écrites vous-même restent telles quelles.

### Quand une ligne est incorrecte

Corrigez-la là où vous la voyez :

- Dans **Paramètres**, **Rédaction**, modifiez le texte dans le champ de ce canal, puis cliquez sur **Enregistrer**. Votre formulation sera alors conservée.
- Ou indiquez-le dans le chat de n’importe quelle tâche, par exemple : « Je ne mets en minuscules que le début des phrases, pas les noms. » Le chat affiche **Enregistré dans Votre style d’écriture**, avec **Modifier**.
- **Apprentissage**, **Ce que j’ai appris** répertorie aussi chaque ligne, avec **Modifier**.

Soyez précise : les brouillons suivent les lignes mot pour mot. « En minuscules » seul met aussi les noms en minuscules. « Les phrases commencent par une minuscule, les noms gardent leur majuscule » ne le fait pas. Les habitudes restent propres à leur canal : une habitude de chat ne s’applique donc jamais à vos e-mails.
