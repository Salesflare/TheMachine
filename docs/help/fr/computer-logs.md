---
title: Problèmes sur votre ordinateur
area: troubleshooting
summary: Votre Machine lit les journaux de son propre ordinateur et vous signale les vrais problèmes, leur cause et comment les résoudre. Une solution ne s’exécute que lorsque vous appuyez sur **Faire**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 4db69f6f57a21bea
---
## Ce qu’elle lit

Sous Linux avec systemd, votre Machine lit les journaux de votre session utilisateur : vos propres services et les rapports de plantage de vos programmes. Sur Omarchy, elle vérifie aussi Hyprland et la barre. Elle ne lit jamais les journaux de tout le système et ne demande jamais d’accès supplémentaire.

Elle lit quel service s’est arrêté, comment il s’est terminé et quel programme a planté. Elle ne lit jamais le contenu des lignes de journal. Aucun texte de journal n’est donc conservé ni ne quitte votre ordinateur.

## Ce qui constitue un problème

Un service qui redémarre sans cesse, qui a échoué plusieurs fois dans la journée ou qui reste arrêté, un service qui a manqué de mémoire, et un programme qui a planté. Sur Omarchy, les plantages de Hyprland ou de la barre, ainsi que les erreurs dans vos paramètres Hyprland, sont aussi pris en compte.

Un seul redémarrage ou un seul échec est normal et ne déclenche aucune alerte. Il en va de même pour un service qui a échoué quelques fois ou manqué de mémoire, mais qui fonctionne de nouveau correctement, comme un service qui s’est arrêté avec votre réseau puis a redémarré. Un service qui a échoué ne déclenche pas non plus d’alerte si rien ne demande son démarrage : s’il n’est pas activé et qu’aucun autre service ni minuteur ne le démarre.

Un travail lancé uniquement par un minuteur n’est pas considérée comme arrêtée pendant qu’elle attend sa prochaine exécution programmée. Une tâche apparaît si elle échoue deux fois de suite ou trois fois dans la journée. Une exécution réussie par la suite clôt cette tâche, même si la tâche est inactive entre deux exécutions.

Les navigateurs pilotés par des tests et des agents (headless, Playwright, Puppeteer, CI) ne déclenchent aucune alerte. C’est aussi le cas d’un programme qui s’arrête pendant l’arrêt ou le redémarrage de son service. Les exécutions de développement ne déclenchent pas non plus d’alerte : ce qu’exécute un agent de programmation, les tests et les programmes lancés depuis un dossier temporaire ou de cache. Un programme qui plante à répétition génère une seule tâche, qui indique à quelle fréquence et quand cela s’est produit.

Un script est désigné par son propre nom, comme machine/backup/core.py, et non par python3 ou node. Un service que votre Machine exécute pour l’une de vos connexions porte le nom de celle-ci, comme Signal.

## Ce que vous recevez

Une tâche qui explique simplement ce qui s’est passé, pourquoi c’est important et ce que vous pouvez faire. Les commandes qui expliquent le problème se trouvent sous **Afficher plus**, sauf pour un service qui redémarre sans cesse : son chat examine le problème pour vous. Posez une question dans son chat et The Machine l’examinera. Toute modification attend votre accord, comme avec **Faire**.

Lorsqu’une solution sans risque est disponible, la tâche propose **Faire**. Si l’un de vos services reste arrêté, cette action le redémarre. Sur Omarchy, elle rétablit aussi la barre. **Faire** exécute uniquement cette commande, et le résultat apparaît dans le chat de la tâche. Elle ne touche jamais aux propres services de The Machine ni à un OpenClaw Gateway, si vous en avez un.

Indiquez pourquoi avec **Pas nécessaire** et cette préférence s’appliquera au prochain problème : « ne pas créer de tâche quand je ne peux rien y faire » permet d’ignorer ce type de problème, pour ce service ou pour tous, selon le sens de vos mots. Un problème qui persiste sera quand même signalé, sauf si vous indiquez que vous ne voulez pas non plus recevoir cette alerte. **Apprentissage** indique ce qui a été retenu. Si vous l’oubliez à cet endroit, ces tâches réapparaîtront.

Un même problème génère au maximum une tâche toutes les deux semaines, et jamais tant que sa tâche est encore ouverte. Vous recevrez au maximum deux nouvelles tâches par jour. Une tâche signalant qu’un service est arrêté est clôturée lors de la prochaine vérification de l’état de votre Machine, dès que le service redémarre ou que l’erreur est effacée.

Pour un service toujours en cours d’exécution, une tâche concernant des échecs, des redémarrages ou des problèmes de mémoire passés est clôturée lorsque le service a fonctionné correctement pendant au moins 30 minutes. Une tâche concernant des échecs passés reste ouverte tant que son chat est utilisé.

## Dans un terminal

`assistant doctor` affiche les mêmes problèmes survenus au cours des dernières 24 heures.

## Autres ordinateurs

Sur macOS, Windows et les ordinateurs sans systemd, elle ne lit rien et l’indique dans `assistant doctor`.

Pour une Machine hébergée, nous nous chargeons de maintenir le serveur en fonctionnement : ses problèmes sont transmis à l’équipe The Machine et ne vous sont pas signalés sous forme de tâches.

## Désactiver

Définissez `"computer_logs": false` dans config.json, puis redémarrez le service.
