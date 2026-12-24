---
title: Problèmes sur votre ordinateur
area: troubleshooting
summary: Votre Machine lit les journaux de son propre ordinateur et vous signale les vrais problèmes, avec leur cause et une solution. Une solution ne s’exécute que si vous appuyez sur **Faire**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 7a1bf9b097359e17
---
## Ce que votre Machine lit

Sous Linux avec systemd, votre Machine lit les journaux de votre propre session utilisateur : vos services et les rapports de plantage de vos programmes. Sur Omarchy, elle vérifie aussi Hyprland et la barre. Elle ne lit jamais les journaux de tout le système et ne demande jamais d’accès supplémentaire.

Elle lit quel service s’est arrêté, comment il s’est arrêté et quel programme a planté. Elle ne lit jamais le contenu des lignes de journal. Ainsi, aucun texte des journaux n’est conservé ni ne quitte votre ordinateur.

## Ce qui constitue un problème

Un service qui redémarre sans cesse, qui a échoué plusieurs fois dans la journée ou qui reste arrêté, un service à court de mémoire et un programme qui a planté. Sur Omarchy, cela inclut aussi les plantages de Hyprland ou de la barre, ainsi que les erreurs dans vos paramètres Hyprland.

Un seul redémarrage ou un seul échec est normal et ne déclenche aucun signalement. Il en va de même pour un service qui a échoué quelques fois, puis a fonctionné de nouveau correctement, comme un service interrompu avec votre réseau qui a repris ensuite. C’est aussi le cas d’un service qui a échoué sans que rien ne demande son démarrage : il n’est pas activé et aucun autre service ni minuteur ne le démarre.

Une tâche lancée uniquement par un minuteur n’est pas considérée comme arrêtée pendant qu’elle attend sa prochaine exécution prévue. Une tâche à faire apparaît si elle échoue deux fois de suite ou trois fois dans la journée. Une exécution réussie par la suite clôt cette tâche, même si la tâche est inactive entre deux exécutions.

Les navigateurs pilotés par des tests et des agents (headless, Playwright, Puppeteer, CI) ne déclenchent aucun signalement. Il en va de même pour un programme qui s’arrête pendant l’arrêt ou le redémarrage de son service. Les exécutions de développement sont également ignorées : ce qu’exécute un agent de programmation, les tests et les programmes lancés depuis un dossier temporaire ou de cache. Si un programme plante sans cesse, une seule tâche à faire indique à quelle fréquence et quand cela s’est produit.

Un script est désigné par son propre nom, comme machine/backup/core.py, et non par python3 ou node. Un service que votre Machine exécute pour l’une de vos connexions porte le nom de cette connexion, comme Signal.

## Ce que vous recevez

Une tâche à faire qui décrit ce qui s’est passé en termes simples, explique pourquoi c’est important et indique quoi faire. Les commandes qui expliquent le problème se trouvent sous **Afficher plus**, sauf pour un service qui redémarre sans cesse : son chat examine le problème pour vous. Posez une question dans son chat et The Machine l’examine. Toute modification qu’elle apporte attend votre accord, comme avec **Faire**.

Lorsqu’une solution sans risque est disponible, la tâche à faire propose **Faire**. Si l’un de vos services reste arrêté, cette action le redémarre. Sur Omarchy, elle relance la barre. **Faire** exécute uniquement cette commande, et le résultat s’affiche dans le chat de la tâche. Elle ne touche jamais aux services de The Machine ni à l’OpenClaw Gateway.

Un même problème ne génère pas plus d’une tâche à faire toutes les deux semaines, et jamais tant que la tâche correspondante est encore ouverte. Le nombre de nouvelles tâches est limité à deux par jour. Une tâche à faire concernant un service arrêté se clôt lors du prochain contrôle de fonctionnement de Machine, dès que le service redémarre ou est supprimé.

Pour un service qui continue de fonctionner, une tâche à faire concernant des échecs ou des redémarrages antérieurs se clôt dès que le service a fonctionné normalement pendant au moins 30 minutes. Une tâche à faire concernant des échecs antérieurs reste ouverte tant que son chat est utilisé.

## Dans un terminal

`assistant doctor` affiche les mêmes problèmes survenus au cours de la dernière journée.

## Autres ordinateurs

Sur macOS, Windows et les ordinateurs sans systemd, votre Machine ne lit rien et l’indique dans `assistant doctor`.

Sur une Machine hébergée, c’est à nous de maintenir le serveur en fonctionnement : les problèmes sont transmis à l’équipe The Machine, pas à vous sous forme de tâches à faire.

## Désactiver cette fonction

Définissez `"computer_logs": false` dans config.json et redémarrez le service.
