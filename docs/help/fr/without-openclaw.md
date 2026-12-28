---
title: Arrêter d’utiliser OpenClaw sur votre ordinateur
area: getting-started
summary: Laissez votre Machine installée avec OpenClaw sur votre ordinateur travailler seule, avec le modèle et les clés que vous utilisez déjà.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
Cet article concerne une Machine installée avec OpenClaw sur votre ordinateur. Elle peut effectuer tout son travail seule, sans rien reconfigurer. OpenClaw reste à vous : son IA, ses clés, ses outils, ses chats et ses fichiers restent tels quels. Seul le plug-in de The Machine est désactivé, et un petit module est ajouté pour que les clés ne soient pas conservées dans les chats enregistrés d’OpenClaw, comme avant. Vous ne le souhaitez pas ? Ajoutez `--without-key-guard` à l’étape 3.

## Si vous utilisez OpenClaw et souhaitez que The Machine fonctionne sans lui

1. Dans un terminal, exécutez `assistant openclaw unused`. Rien ne change pour le moment : la commande récapitule ce qui est conservé, ce qui ne l’est pas et ce qui en fera moins.
2. Si un message vous demande de vous connecter, exécutez `assistant openclaw sign-ins` et ouvrez le lien. Un **Forfait ChatGPT** nécessite une connexion pour The Machine elle-même, avec l’option **Aussi pour les tâches qu’elle effectue seule** activée. Un **Forfait Claude** continue de passer par Claude Code sur cet ordinateur.
3. La liste vous convient ? Exécutez `assistant openclaw unused --yes`. Votre Machine pose d’abord une courte question à chaque clé et à chaque adresse. Si l’une d’elles ne répond pas, elle continue d’utiliser OpenClaw et vous indique pourquoi.

Un modèle de secours qui ne sert qu’en cas de panne du modèle principal et qui n’est pas connecté ici reste de côté. La liste le signale.

À partir de là, choisissez l’IA dans **Paramètres**, **Modèle**. Les changements apportés à OpenClaw ne s’appliquent plus à The Machine.

Conservez le dossier OpenClaw, `~/.openclaw`. Les notes et compétences de votre assistante, ses règles concernant les outils et vos serveurs d’outils sont toujours là. Le programme OpenClaw lui-même peut être arrêté. Si le dossier a disparu, le tableau de bord vous indique ce qui manque.

## Utiliser The Machine depuis votre OpenClaw

Vos chats avec OpenClaw n’ont plus accès aux outils du plug-in de The Machine. Pour utiliser à nouveau The Machine depuis OpenClaw, connectez-la comme une IA : consultez « Depuis OpenClaw » dans [Connexions IA](ai-connections.md).

- À nouveau disponibles : vos tâches, ce que The Machine a appris, la mémorisation, les routines et la modification d’un brouillon.
- Disponibles uniquement dans le tableau de bord : oublier quelque chose, surveiller une page Web et signaler un bug.

## Revenir en arrière

Pour revenir en arrière, démarrez OpenClaw, puis exécutez `assistant openclaw back`. Le plug-in de The Machine est alors réactivé dans OpenClaw. Si votre Machine ne démarre pas de cette façon, elle continue de fonctionner sans OpenClaw, comme avant. Sinon, elle reprend les paramètres d’OpenClaw et supprime sa propre copie des clés, y compris celles que vous avez ajoutées dans The Machine depuis.
