---
title: Arrêter d’utiliser OpenClaw sur votre propre ordinateur
area: getting-started
summary: Laissez une Machine installée avec OpenClaw effectuer ses tâches seule, avec le modèle et les clés que vous utilisez déjà.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
Pour une Machine installée avec OpenClaw sur un ordinateur qui vous appartient. Elle peut effectuer toutes ses tâches seule, sans rien reconfigurer. OpenClaw reste à vous : son IA, ses clés, ses outils, ses chats et ses fichiers ne changent pas. Seul le plug-in de The Machine est désactivé sur cet ordinateur.

## Si vous utilisez OpenClaw et voulez que The Machine fonctionne sans lui

1. Dans un terminal, exécutez `assistant openclaw unused`. Rien ne change pour l’instant : la commande indique ce qui est conservé, ce qui ne l’est pas et ce qui fonctionne moins bien.
2. Si vous êtes invité à vous connecter, exécutez `assistant openclaw sign-ins` et ouvrez le lien. Un **Forfait ChatGPT** nécessite de vous connecter à The Machine elle-même, avec **Aussi pour les tâches qu’elle effectue seule** activé. Le **Forfait Claude** fonctionne via Claude Code sur cet ordinateur.
3. La liste vous convient ? Exécutez `assistant openclaw unused --yes`. Votre Machine vous pose d’abord une courte question pour chaque clé et adresse. Si l’une d’elles ne fonctionne pas, elle continue d’utiliser OpenClaw et vous explique pourquoi.

Un modèle qui ne prend le relais qu’en cas de défaillance du modèle principal et auquel vous n’êtes pas connecté ici reste de côté. La liste le signale.

Dès lors, vous choisissez l’IA dans **Paramètres**, **Modèle**. Les changements que vous apportez à OpenClaw ne s’appliquent plus à The Machine.

Conservez le dossier d’OpenClaw, `~/.openclaw`. Les notes et compétences de votre assistante, ses règles pour les outils et vos serveurs d’outils sont toujours là. Le programme OpenClaw lui-même peut s’arrêter. Si le dossier a disparu, le tableau de bord vous indique ce qui manque.

Pour revenir en arrière, démarrez OpenClaw, puis exécutez `assistant openclaw back`. Le plug-in de The Machine est alors réactivé sur cet ordinateur. Si votre Machine ne démarre pas ainsi, elle continue de fonctionner sans OpenClaw comme avant. Sinon, elle utilise à nouveau les paramètres d’OpenClaw et supprime sa propre copie des clés, y compris celles que vous avez ajoutées dans The Machine depuis.
