---
title: Ne plus utiliser OpenClaw sur votre ordinateur
area: getting-started
summary: Laissez une Machine installée avec OpenClaw travailler seule, avec le modèle et les clés que vous avez déjà.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
Pour une Machine installée avec OpenClaw sur votre ordinateur. Elle peut effectuer tout son travail seule, sans rien reconfigurer. OpenClaw reste à vous : son IA, ses clés, ses outils, ses chats et ses fichiers ne changent pas. Seul le plugin de The Machine y est désactivé, et un petit module est ajouté pour que les clés restent hors des chats enregistrés, comme avant. Vous ne le souhaitez pas ? Ajoutez `--without-key-guard` à l’étape 3.

## Si vous utilisez OpenClaw et souhaitez que The Machine fonctionne sans lui

1. Dans un terminal, lancez `assistant openclaw unused`. Cela ne change encore rien : la commande indique ce qui est transféré, ce qui ne l’est pas et ce qui fonctionnera moins bien.
2. Si une connexion vous est demandée, lancez `assistant openclaw sign-ins` et ouvrez le lien. Un **Forfait ChatGPT** nécessite une connexion à The Machine elle-même, avec l’option **Aussi pour les tâches qu’elle effectue seule** activée. Un **Forfait Claude** s’active via Claude Code sur cet ordinateur.
3. La liste vous convient ? Lancez `assistant openclaw unused --yes`. Votre Machine pose d’abord une courte question pour chaque clé et chaque adresse. Si elle n’obtient pas de réponse, elle continue d’utiliser OpenClaw et vous indique pourquoi.

Un modèle qui ne prend le relais qu’en cas de problème avec le modèle principal, et auquel vous n’êtes pas connecté ici, n’est pas transféré. La liste le précise.

À partir de là, choisissez l’IA dans **Paramètres**, **Modèle**. Les changements effectués dans OpenClaw ne s’appliquent plus à The Machine.

Conservez le dossier d’OpenClaw, `~/.openclaw`. Les notes et compétences de votre assistante, ses règles pour les outils et vos serveurs d’outils s’y trouvent toujours. Le programme OpenClaw lui-même peut cesser de fonctionner. Si le dossier a disparu, le tableau de bord indique ce qui manque.

Pour revenir en arrière, démarrez OpenClaw, puis lancez `assistant openclaw back`. Le plugin de The Machine y est alors réactivé. Si votre Machine ne démarre pas ainsi, elle continue de fonctionner sans OpenClaw comme avant. Sinon, elle reprend les paramètres d’OpenClaw et supprime sa propre copie des clés, y compris celles que vous avez ajoutées dans The Machine entre-temps.
