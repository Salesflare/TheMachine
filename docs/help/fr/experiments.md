---
title: Expériences
area: cards
summary: Testez ce qui vous fait davantage citer dans les réponses de l’IA. The Machine repère les sujets et rédige les pages. Vous lancez chaque test, puis elle vous dit franchement ce qu’il a donné.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 88d588fcb945aa4b
---
Un objectif peut lancer des expériences : de petits tests pour voir ce qui le fait progresser. Pour l’instant, cette fonctionnalité concerne un seul type d’objectif : être cité plus souvent dans les réponses d’assistantes IA comme ChatGPT, avec [Rankshift](rankshift.md) ou [Trakkr](trakkr.md) connecté.

Les expériences sont d’abord testées sur quelques Machines. Vous ne les voyez donc peut-être pas encore.

## Activer les expériences

Dans **Appris**, ouvrez **Objectifs**, appuyez sur **Modifier** pour un objectif, cochez **Lancer des expériences**, puis enregistrez. **L’IA qu’elle peut utiliser** détermine la part de votre modèle d’IA qu’elle peut utiliser chaque semaine : **Un peu**, **Normal** ou **Beaucoup**.

Environ une fois par semaine, elle analyse vos chiffres pour repérer les sujets où vos concurrents sont cités et où votre marque l’est à peine. Quand un test peut vous apprendre quelque chose, une tâche est proposée avec les pages qu’elle a rédigées, uniquement à partir du contenu de votre propre site Web.

## Lancer un test

La tâche présente le test dans son ensemble : ce qui changerait, ce qu’elle a observé et comment le résultat sera évalué. Les sujets qui auront une page sont tirés au sort. Les autres restent inchangés pour servir de comparaison.

1. Ouvrez chaque page, appuyez sur **Copier**, puis collez-la sur votre site Web. Les titres et le texte en gras sont aussi copiés.
2. Appuyez sur **En ligne**. Cela démarre uniquement la mesure. The Machine ne publie et n’envoie rien.

**En suggérer une autre** met la proposition de côté et la remplace par une autre. **Pas nécessaire** l’écarte définitivement : le même test ne sera pas proposé de nouveau, sauf si l’objectif ou les chiffres changent vraiment. Une proposition laissée de côté disparaît au bout de deux semaines.

Chaque lancement apparaît dans [Activité](activity.md) et déclenche une notification. Vous verriez donc si un test était lancé sans votre accord.

## Résultats

Au bout de six semaines, une tâche indique si le test a fonctionné, n’a rien apporté ou si son résultat est impossible à déterminer. Les deux premières semaines ne sont pas prises en compte, car il faut d’abord que la page soit trouvée. Le test s’arrête plus tôt si les résultats des sujets ayant une nouvelle page baissent nettement. **Ce que j’ai appris**, dans l’objectif, conserve tous les résultats, et la prochaine proposition en tient compte.

S’il y a peu de sujets, un test plus restreint peut être proposé. Il peut montrer que vos sujets ont davantage progressé que les autres, mais jamais que les pages en sont la cause.

## Quand aucun test n’est proposé

L’objectif en indique la raison : aucun service connecté ne mesure ces résultats, l’historique est trop court, vous suivez trop peu de questions ou elle ne connaît pas le site Web de votre marque. Dans ce dernier cas, ajoutez l’adresse à l’objectif. Si vous ne suivez pas assez de questions, **Questions à suivre en premier** vous indique celles à ajouter dans Rankshift ou Trakkr.

## Mettre en pause ou arrêter

**Mettre en pause**, dans l’objectif, empêche le lancement de nouveaux tests, mais les tests en cours continuent d’être mesurés. **Arrêter** met fin à un test. Décochez **Lancer des expériences** dans **Modifier** pour mettre fin à tous les tests. Vous pouvez aussi désactiver cette option dans un objectif qui ne peut pas encore lancer de test. Il n’y a alors rien à mettre en pause.

## Ce que cette fonctionnalité ne peut pas faire

Une expérience ne peut rien envoyer, publier, fusionner ni dépenser. Aucun autre modèle d’IA ou agent ne peut en lancer une dans The Machine. Sur votre propre ordinateur, il y a toutefois une limite : une action [Faire](do-it.md) classique ou un transfert à un agent de programmation s’exécute en votre nom. L’agent peut donc cliquer à votre place, tout comme il peut déjà modifier vos fichiers. C’est pour cela que vous recevez une notification.
