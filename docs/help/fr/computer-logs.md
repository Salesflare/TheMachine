---
title: Problèmes sur votre ordinateur
area: troubleshooting
summary: Votre Machine lit les journaux de son ordinateur et vous signale les vrais problèmes, leur cause et comment les résoudre. Une correction ne s’exécute que si vous appuyez sur Faire.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 00dbdbaa6b4518f3
---
## Ce qu’elle lit

Sous Linux avec systemd, votre Machine consulte les journaux de votre propre session utilisateur : vos services et les rapports de plantage de vos programmes. Sur Omarchy, elle vérifie aussi Hyprland et la barre. Elle ne consulte jamais les journaux de tout le système et ne demande jamais de droits supplémentaires.

Elle lit quel service s’est arrêté, comment il s’est terminé et quel programme a planté. Elle ne lit jamais le contenu des lignes de journal. Aucun texte des journaux n’est donc conservé ni envoyé hors de votre ordinateur.

## Ce qui est considéré comme un problème

Un service qui redémarre sans cesse, qui a échoué plusieurs fois dans la journée ou qui reste à l’arrêt, un service qui a manqué de mémoire, et un programme qui a planté. Sur Omarchy, cela inclut aussi un plantage de Hyprland ou de la barre, ainsi que des erreurs dans vos paramètres Hyprland.

Un seul redémarrage ou un seul échec est normal et ne déclenche aucune alerte. C’est aussi le cas d’un service qui a échoué quelques fois, puis a refonctionné correctement, comme un service interrompu par une coupure réseau qui a repris ensuite. Même chose pour un service en échec dont personne ne demande le démarrage : il n’est pas activé et aucun autre service ni minuteur ne le démarre.

Les navigateurs pilotés par des tests et des agents (headless, Playwright, Puppeteer, CI) ne déclenchent aucune alerte. C’est aussi le cas d’un programme qui s’arrête pendant l’arrêt ou le redémarrage de son service. Les exécutions de développement ne déclenchent pas d’alerte non plus : celles lancées par un agent de programmation, les tests et les programmes exécutés depuis un dossier temporaire ou de cache. Si un programme plante à répétition, une seule tâche indique à quelle fréquence et quand cela s’est produit.

Un script est désigné par son propre nom, comme backup.py, et non par python3 ou node. Un service que votre Machine exécute pour l’une de vos connexions porte le nom de cette connexion, comme Signal.

## Ce que vous recevez

Une tâche qui explique en termes simples ce qui s’est passé, pourquoi c’est important et ce que vous pouvez faire. Les commandes qui permettent de comprendre la cause se trouvent sous **Afficher plus**, sauf pour un service qui redémarre sans cesse : son chat examine le problème pour vous. Posez une question dans son chat et The Machine examine le problème. Tout changement attend votre accord, comme avec **Faire**.

Lorsqu’une correction sans risque est possible, la tâche propose **Faire**. Si l’un de vos services reste à l’arrêt, cette action le redémarre. Sur Omarchy, elle relance aussi la barre. **Faire** n’exécute que cette commande, et le résultat apparaît dans le chat de la tâche. L’action ne touche jamais aux services de The Machine ni à OpenClaw Gateway.

Un même problème génère au maximum une tâche toutes les deux semaines, et jamais tant que sa tâche est encore ouverte. Vous recevez au maximum deux nouvelles tâches par jour. Une tâche concernant un service à l’arrêt se ferme automatiquement dès que le service redémarre ou que le problème est résolu. Une tâche concernant un service qui a échoué ou redémarré à répétition se ferme automatiquement dès qu’il fonctionne correctement depuis 30 minutes, sauf si vous êtes en train de discuter dans la tâche.

## Dans un terminal

`assistant doctor` liste les mêmes problèmes survenus au cours des dernières 24 heures.

## Autres ordinateurs

Sur macOS, Windows et les ordinateurs sans systemd, elle ne lit rien et l’indique dans `assistant doctor`.

Sur une Machine hébergée, c’est à nous de faire fonctionner le serveur : ses problèmes sont transmis à l’équipe The Machine, et non à vous sous forme de tâches.

## Désactiver

Définissez `"computer_logs": false` dans config.json et redémarrez le service.
