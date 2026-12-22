---
title: Expériences
area: cards
summary: Testez ce qui vous fait davantage citer dans les réponses des IA. The Machine repère les sujets et rédige les pages. Vous lancez chaque test, et elle vous dit honnêtement ce qu’il a donné.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 93c57416947f94d6
---
Un objectif peut lancer des expériences : de petits tests pour voir ce qui le fait progresser. Pour le moment, elles concernent un seul type d’objectif : être cité plus souvent dans les réponses d’assistants IA comme ChatGPT, avec [Rankshift](rankshift.md) ou [Trakkr](trakkr.md) connectés.

Les expériences sont d’abord testées sur quelques Machines. Vous ne les verrez peut-être pas encore.

## Activer les expériences

Dans **Appris**, ouvrez **Objectifs**, appuyez sur **Modifier** pour un objectif, cochez **Lancer des expériences**, puis enregistrez. **L’IA qu’elle peut utiliser** détermine la part de votre modèle d’IA qu’elle peut utiliser chaque semaine : **Un peu**, **Normal** ou **Beaucoup**.

Environ une fois par semaine, elle examine vos chiffres pour repérer les sujets où vos concurrents sont cités, mais vous presque jamais. Dès qu’un test peut vous apprendre quelque chose, une tâche apparaît avec les pages qu’elle a rédigées, uniquement à partir du contenu de votre propre site Web.

## Lancer un test

La tâche décrit tout le test : ce qui changerait, ce qu’elle a observé et comment le résultat sera évalué. Les sujets pour lesquels une page sera créée sont tirés au sort. Les autres restent inchangés pour servir de comparaison.

1. Ouvrez chaque page, appuyez sur **Copier**, puis collez-la sur votre site Web. Les titres et le texte en gras sont conservés.
2. Appuyez sur **En ligne**. Cela ne fait que lancer la mesure. The Machine ne publie pas les pages à votre place.

## Si votre site Web est sur GitHub

Si GitHub est connecté et que Claude est votre IA sur votre propre ordinateur Linux, **Modifier** sur l’objectif vous demande aussi le **Dépôt GitHub du site Web**. Les nouveaux tests apportent alors une modification au code de votre site Web, prête à être fusionnée.

Seuls les fichiers de pages peuvent être modifiés, comme le texte, les styles et les modèles. Jamais les paquets, les scripts ou les paramètres. Les fichiers qui contiennent des clés ne sont pas lus.

**Code pour** dans la tâche affiche chaque ligne. **Fusionner et démarrer** crée une demande de fusion avec exactement ce code, puis la fusionne si les vérifications réussissent, selon la configuration de votre dépôt. Si une révision est nécessaire, la demande attend. Si votre dépôt utilise une file d’attente de fusion, vous devez fusionner la demande vous-même. Si une vérification échoue, rien n’est fusionné et une tâche vous en explique la raison.

Le code est ajouté à la version la plus récente de votre site Web. Si l’un des mêmes fichiers a été modifié, renommé ou supprimé entre-temps, rien n’est fusionné et une nouvelle proposition est créée. Dans le rare cas où cela se produit au moment même de la fusion, une tâche vous en informe et aucune mesure n’est effectuée.

La fusion publie aussi les changements si votre dépôt le fait. La mesure commence lorsque GitHub indique que votre site Web est à jour ou lorsque vous appuyez sur **En ligne**.

## Mettre un test de côté

**En suggérer une autre** met le test de côté et en propose un autre. **Pas nécessaire** le met de côté définitivement : le même test ne revient pas tant que l’objectif ou les chiffres n’ont pas vraiment changé. Une proposition laissée sans réponse disparaît après deux semaines.

Chaque lancement apparaît dans [Activité](activity.md) et déclenche une notification. Vous verriez donc si un test avait été lancé sans vous.

## Résultats

Après six semaines, une tâche indique si le test a fonctionné, n’a rien changé ou si son résultat est impossible à déterminer. Les deux premières semaines ne comptent pas, car il faut d’abord que la page soit trouvée. Le test se termine plus tôt si les résultats baissent nettement pour les sujets avec une nouvelle page. **Ce que j’ai appris** sur l’objectif conserve tous les résultats, et la proposition suivante en tient compte.

S’il y a peu de sujets, une version plus petite du test peut être proposée. Elle peut indiquer que vos sujets ont progressé davantage que les autres, mais pas que les pages en sont la cause.

## Quand aucun test n’est proposé

L’objectif en explique la raison : aucun service connecté ne mesure ce résultat, l’historique est trop court, vous suivez trop peu de questions ou The Machine ne connaît pas le site Web de votre marque. Dans ce dernier cas, ajoutez son adresse à l’objectif. Si vous ne suivez pas assez de questions, **Questions à suivre en premier** vous indique lesquelles ajouter dans Rankshift ou Trakkr.

## Mettre en pause ou arrêter

**Mettre en pause** sur l’objectif empêche tout nouveau test de démarrer, mais les tests en cours continuent d’être mesurés. **Arrêter** met fin à un test. Si une modification est en cours de fusion à ce moment-là, The Machine vous le signale, car il n’est alors plus possible de l’arrêter. Décochez **Lancer des expériences** dans **Modifier** pour toutes les arrêter. C’est aussi ainsi que vous désactivez les expériences pour un objectif qui ne peut encore en lancer aucune : il n’y a alors rien à mettre en pause.

## Limites

Une expérience ne peut rien envoyer ni dépenser. Elle ne fusionne que le code que vous avez approuvé, et aucune autre IA ni aucun autre agent ne peut en lancer une via The Machine. Sur votre propre ordinateur, il y a une limite : une commande [Faire](do-it.md) ordinaire ou un transfert à un agent de programmation s’exécute en votre nom. Il pourrait donc lancer une expérience à votre place, tout comme il pourrait déjà modifier vos fichiers. La notification est là pour vous en avertir.
