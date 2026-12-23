---
title: Rédaction
area: settings
summary: Vos signatures e-mail et quelques indications sur votre façon d’écrire, par canal. Les brouillons les suivent.
covers: settings:writing
code: dashboard.html, machine/sending/signatures.py, authorship.py, machine/learning/loop.py
order: 3
keywords: tone, style, voice, write like me, sound like me, my style, wording, formal, informal
translated: 5f49f911e58fd33d
---
## Signatures

Dans **Paramètres**, **Rédaction**, chaque compte e-mail a une signature pour les e-mails que vous envoyez. **Importer depuis Gmail** reprend celle de Gmail. Pour Outlook, **Chercher dans les e-mails envoyés** la retrouve dans vos messages envoyés. Modifiez-la à votre goût, puis appuyez sur **Enregistrer**, qui apparaît dès que vous modifiez quelque chose.

## Votre façon d’écrire

Quelques lignes pour chaque canal, comme les e-mails ou Slack, et une autre pour tous les canaux. Les brouillons les suivent. Elles sont mises à jour automatiquement à partir de vos messages, notes et modifications. Modifiez l’une d’elles et appuyez sur **Enregistrer**, ou **Retirer**.

Tant qu’elle ne connaît pas votre façon d’écrire, elle rédige des brouillons simples : des phrases courtes, des mots courants et une longueur proche de celle du message auquel elle répond. Quand vous écrivez plus longuement ou dans un style plus formel, vos indications prennent le dessus.

Une réponse dans un chat, par exemple sur WhatsApp, Telegram, Slack ou Teams, est à peu près aussi longue que vos messages récents avec cette personne, si vous avez assez échangé. Sans historique, elle se limite à une ou deux phrases.

Le moyen le plus rapide de lui apprendre : modifier un brouillon avant de l’envoyer. Elle apprend de vos modifications.

Elle apprend uniquement à partir de ce que vous avez écrit vous-même. Pour les e-mails, elle consulte vos messages envoyés. Un brouillon envoyé tel quel n’est jamais considéré comme votre texte, même si vous avez choisi l’option proposée.

Vous avez déjà utilisé OpenClaw ? Les brouillons utilisent son `USER.md`, et non `AGENTS.md` ou `SOUL.md`. Conservez les règles sur la rédaction des brouillons dans `USER.md`, ou indiquez-les avec **Demander des modifications**.

### Elle continue d’apprendre

Environ deux fois par jour, quand elle dispose d’assez de nouvelles données, elle examine les brouillons que vous avez modifiés, les tâches que vous avez signalées comme inutiles ou mises en attente, ainsi que les corrections apportées dans le chat d’une tâche. Elle apporte ensuite quelques petits ajustements à votre façon d’écrire, à vos règles et aux faits qu’elle connaît. Ces vérifications sont mises en pause lorsque les limites de votre forfait sont presque atteintes.

**Apprentissage**, **Modifications** affiche chaque mise à jour et sa raison. **Annuler** permet de revenir en arrière. Les lignes que vous avez écrites vous-même restent telles quelles.

### Quand une indication est incorrecte

Corrigez-la là où vous la voyez :

- Dans **Paramètres**, **Rédaction**, modifiez le texte dans le champ du canal concerné, puis appuyez sur **Enregistrer**. Votre formulation sera alors conservée.
- Ou indiquez-le dans le chat d’une tâche, par exemple : « Je ne mets en minuscule que le début des phrases, pas les noms. » Le chat affiche **Enregistré dans Votre façon d’écrire**, avec **Modifier**.
- **Apprentissage**, **Ce que j’ai appris** répertorie aussi chaque indication, avec **Modifier**.

Soyez précis : les brouillons suivent les indications au mot près. « En minuscule » tout seul met aussi les noms en minuscule, alors que « les phrases commencent par une minuscule, les noms gardent leurs majuscules » ne le fait pas. Les habitudes restent propres à leur canal. Ainsi, une habitude de chat ne s’applique jamais à vos e-mails.
