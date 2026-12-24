---
title: Problèmes sur votre ordinateur
area: troubleshooting
summary: Votre Machine lit les journaux de son propre ordinateur et vous signale les vrais problèmes, avec leur cause et une solution. Une solution ne s’exécute que lorsque vous appuyez sur **Faire**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: aa3804300707a8ae
---
## Ce que votre Machine lit

Sous Linux avec systemd, votre Machine lit le journal de votre propre session utilisateur : vos services et les rapports de plantage de vos programmes. Sur Omarchy, elle vérifie aussi Hyprland et la barre. Elle ne lit jamais le journal complet du système et ne demande jamais d’autorisations supplémentaires.

Elle lit quel service s’est arrêté, comment il s’est terminé et quel programme a planté. Elle ne lit jamais le contenu d’une ligne du journal. Aucun texte du journal n’est donc conservé ni ne quitte votre ordinateur.

## Ce qui est considéré comme un problème

Un service qui redémarre sans cesse, qui a échoué plusieurs fois en une journée ou qui reste arrêté, un service qui a manqué de mémoire et un programme qui a planté. Sur Omarchy, les plantages de Hyprland ou de la barre, ainsi que les erreurs dans vos paramètres Hyprland, sont aussi concernés.

Un seul redémarrage ou un seul échec est normal et ne déclenche aucune alerte. C’est aussi le cas d’un service qui a échoué quelques fois puis a bien fonctionné, comme un service interrompu par une perte de réseau puis rétabli, et d’un service en échec que rien ne tente de lancer : un service qui n’est pas activé et qu’aucun autre service ni minuteur ne démarre.

Une tâche lancée uniquement par un minuteur n’est pas considérée comme arrêtée pendant qu’elle attend sa prochaine exécution planifiée. Une tâche apparaît si elle échoue deux fois de suite ou trois fois dans la journée. Une exécution réussie par la suite clôt cette tâche, même si le travail est inactif entre deux exécutions.

Les navigateurs pilotés par des tests et des agents (headless, Playwright, Puppeteer, CI) ne déclenchent aucune alerte. C’est aussi le cas d’un programme qui s’arrête pendant l’arrêt ou le redémarrage de son service. Les exécutions de développement sont également ignorées : ce qu’exécute un agent de programmation, les tests et les programmes lancés depuis un dossier temporaire ou de cache. Un programme qui plante sans cesse crée une seule tâche, qui indique la fréquence et les heures des plantages.

Un script est désigné par son propre nom, comme machine/backup/core.py, et non par python3 ou node. Un service que votre Machine exécute pour l’une de vos connexions porte le nom de cette connexion, comme Signal.

## Ce que vous recevez

Une tâche qui explique en termes simples ce qui s’est passé, pourquoi c’est important et ce que vous pouvez faire. Les commandes qui expliquent le problème se trouvent sous **Afficher plus**, sauf pour un service qui redémarre sans cesse : le chat de ce service examine le problème pour vous. Posez une question dans ce chat et The Machine examine le problème. Toute modification attend votre accord, comme avec **Faire**.

Lorsqu’une solution sans risque est disponible, la tâche propose **Faire**. Pour un service à vous qui reste arrêté, cette action le redémarre. Sur Omarchy, elle rétablit la barre. **Faire** n’exécute que cette commande, et le résultat s’affiche dans le chat de la tâche. Elle ne touche jamais aux services propres à The Machine ni à un OpenClaw Gateway, si vous en avez un.

Un même problème ne crée pas plus d’une tâche toutes les deux semaines, et jamais tant que la tâche correspondante est encore ouverte. Au maximum, deux nouvelles tâches sont créées par jour. Une tâche concernant un service arrêté se clôt lors de la prochaine vérification de l’état de votre Machine, dès que le service redémarre ou est supprimé.

Pour un service qui continue de fonctionner, une tâche concernant des échecs ou des redémarrages passés se clôt dès que le service a fonctionné correctement pendant au moins 30 minutes. Une tâche concernant des échecs passés reste ouverte tant que son chat est utilisé.

## Dans un terminal

`assistant doctor` affiche les mêmes problèmes survenus au cours de la dernière journée.

## Autres ordinateurs

Sur macOS, Windows et les ordinateurs sans systemd, votre Machine ne lit rien et l’indique dans `assistant doctor`.

Sur une Machine hébergée, le serveur est à nous de le faire fonctionner : ses problèmes sont transmis à l’équipe The Machine, pas à vous sous forme de tâches.

## Désactiver cette fonction

Définissez `"computer_logs": false` dans config.json, puis redémarrez le service.
