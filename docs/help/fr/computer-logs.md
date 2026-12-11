---
title: Problèmes sur votre ordinateur
area: troubleshooting
summary: Votre Machine lit les journaux de son propre ordinateur et vous signale les vrais problèmes, avec leur cause et une solution. Elle n’exécute une solution que si vous appuyez sur **Faire**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 66d4ade9c371d949
---
## Ce qu’elle lit

Sous Linux avec systemd, votre Machine lit le journal de votre session utilisateur : vos propres services et les rapports de plantage de vos programmes. Sur Omarchy, elle vérifie aussi Hyprland et la barre. Elle ne lit jamais le journal de tout le système et ne demande jamais d’autorisations supplémentaires.

Elle lit quel service s’est arrêté, comment il s’est terminé et quel programme a planté. Mais pas le contenu des lignes du journal : aucun texte du journal n’est conservé ni ne quitte votre ordinateur.

## Ce qui constitue un problème

Un service qui redémarre sans cesse, qui a échoué plusieurs fois dans la journée ou qui reste arrêté, un service à court de mémoire, et un programme qui a planté. Sur Omarchy, elle signale aussi les plantages de Hyprland ou de la barre, ainsi que les erreurs dans vos paramètres Hyprland.

Un seul redémarrage ou un seul échec est normal et ne déclenche aucune alerte. C’est aussi le cas d’un service qui a échoué quelques fois, puis a refonctionné normalement, comme un service interrompu par une coupure réseau puis rétabli, et d’un service en échec que rien ne cherche à lancer : il n’est pas activé et aucun autre service ni minuteur ne le démarre.

Une tâche lancée uniquement par un minuteur n’est pas considérée comme arrêtée pendant qu’elle attend sa prochaine exécution planifiée. Une tâche est créée si elle échoue deux fois de suite ou trois fois dans la journée. Une exécution réussie ultérieure clôt cette tâche, même si la tâche planifiée est inactive entre deux exécutions.

Les navigateurs pilotés par des tests et des agents (headless, Playwright, Puppeteer, CI) ne déclenchent aucune alerte. C’est aussi le cas d’un programme qui s’arrête pendant l’arrêt ou le redémarrage de son service. Les exécutions de développement sont également ignorées : ce qu’exécute un agent de programmation, les tests et les programmes lancés depuis un dossier temporaire ou de cache. Si un programme plante sans cesse, une seule tâche indique combien de fois et à quel moment.

Un script est désigné par son propre nom, comme backup.py, et non par python3 ou node. Un service exécuté par votre Machine pour l’une de vos connexions porte le nom de cette connexion, comme Signal.

## Ce que vous recevez

Une tâche qui explique en termes simples ce qui s’est passé, pourquoi c’est important et ce que vous pouvez faire. Les commandes qui expliquent pourquoi se trouvent sous **Afficher plus**, sauf pour un service qui redémarre sans cesse : son chat examine le problème pour vous. Posez la question dans son chat, et The Machine examine le problème. Tout changement attend votre accord, comme lorsque vous appuyez sur **Faire**.

Quand une correction sans risque est possible, la tâche propose le bouton **Faire**. Pour un de vos services qui reste arrêté, cette action le redémarre. Sur Omarchy, elle rétablit aussi la barre. **Faire** n’exécute que cette commande, et le résultat s’affiche dans le chat de la tâche. Elle ne touche jamais aux services propres à The Machine ni à OpenClaw Gateway.

Un même problème ne crée pas plus d’une tâche toutes les deux semaines, et jamais tant que la tâche correspondante est encore ouverte. Deux nouvelles tâches au maximum sont créées par jour. Une tâche concernant un service arrêté se clôt lors du prochain contrôle de santé de votre Machine, dès que le service redémarre ou est supprimé.

Pour un service qui continue de fonctionner, une tâche concernant des échecs ou des redémarrages passés se clôt une fois que le service a fonctionné normalement pendant au moins 30 minutes. Une tâche concernant des échecs passés reste ouverte tant que son chat est utilisé.

## Dans un terminal

`assistant doctor` répertorie les mêmes problèmes survenus au cours de la dernière journée.

## Autres ordinateurs

Sur macOS, Windows et les ordinateurs sans systemd, elle ne lit rien et l’indique dans `assistant doctor`.

Sur une Machine hébergée, c’est à nous de maintenir le serveur en fonctionnement : les problèmes sont transmis à l’équipe The Machine, et non à vous sous forme de tâches.

## Désactiver cette fonction

Définissez `"computer_logs": false` dans config.json et redémarrez le service.
