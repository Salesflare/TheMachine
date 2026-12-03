---
title: Problèmes sur votre ordinateur
area: troubleshooting
summary: Votre Machine lit ses propres journaux et vous signale les vrais problèmes, avec leur cause et une solution. Une solution ne s’exécute que si vous cliquez sur **Faire**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## Ce qu’elle lit

Sous Linux avec systemd, votre Machine lit les journaux de votre propre session utilisateur : ceux de vos services et les rapports de plantage de vos programmes. Sous Omarchy, elle vérifie aussi Hyprland et la barre. Elle ne lit jamais les journaux de tout le système et ne demande pas d’accès supplémentaire.

Elle lit quel service s’est arrêté, comment il s’est terminé et quel programme a planté. Elle ne lit jamais le contenu des lignes de journal, qui n’est donc ni conservé ni transmis depuis votre ordinateur.

## Ce qui compte comme un problème

Un service qui redémarre sans cesse, qui a échoué plusieurs fois dans la journée ou qui reste arrêté, un service à court de mémoire et un programme qui a planté. Sous Omarchy, cela inclut aussi un plantage de Hyprland ou de la barre, ainsi que les erreurs dans vos paramètres Hyprland.

Un seul redémarrage ou un seul échec est normal et ne déclenche aucune alerte. C’est aussi le cas d’un service qui a échoué quelques fois avant de fonctionner à nouveau, ainsi que d’un service qui a échoué sans que rien ne demande son démarrage : il n’est pas activé et aucun autre service ni minuteur ne le démarre.

Les navigateurs pilotés par des tests et des agents (headless, Playwright, Puppeteer, CI) ne déclenchent aucune alerte. Il en va de même pour un programme qui s’arrête pendant que son service est arrêté ou redémarré. Les exécutions de développement ne déclenchent pas non plus d’alerte : ce qu’exécute un agent de programmation, les tests et les programmes lancés depuis un dossier temporaire ou de cache. Un programme qui plante à répétition crée une seule tâche indiquant à quelle fréquence et quand cela s’est produit.

Un script est désigné par son propre nom, comme backup.py, et non par python3 ou node. Un service lancé par votre Machine pour l’une de vos connexions porte le nom de celle-ci, comme Signal.

## Ce que vous recevez

Une tâche qui explique en termes simples ce qui s’est passé, pourquoi c’est important et ce que vous pouvez faire. Les commandes qui permettent d’en connaître la cause se trouvent sous **Afficher plus**, sauf pour un service qui redémarre sans cesse : son chat examine le problème pour vous. Posez une question dans son chat et The Machine l’examinera. Vous devez valider toute modification, comme avec **Faire**.

Lorsqu’une solution sans risque est disponible, la tâche propose **Faire**. Si l’un de vos services reste arrêté, cette action le redémarre. Sous Omarchy, elle remet aussi la barre en marche. **Faire** n’exécute que cette commande, et le résultat s’affiche dans le chat de la tâche. Elle ne touche jamais aux propres services de The Machine ni à OpenClaw Gateway.

Un même problème crée au maximum une tâche toutes les deux semaines, et jamais tant que sa tâche est encore ouverte. Deux nouvelles tâches au maximum par jour. Une tâche concernant un service arrêté se ferme automatiquement lorsque le service redémarre ou que son état d’échec est réinitialisé.

## Dans un terminal

`assistant doctor` affiche les mêmes problèmes survenus au cours de la dernière journée.

## Autres ordinateurs

Sous macOS, Windows et sur les ordinateurs sans systemd, elle ne lit rien et l’indique dans `assistant doctor`.

Sur une Machine hébergée, c’est à nous de maintenir le serveur en fonctionnement : ses problèmes sont transmis à l’équipe The Machine, et non à vous sous forme de tâches.

## Désactiver

Définissez `"computer_logs": false` dans config.json et redémarrez le service.
