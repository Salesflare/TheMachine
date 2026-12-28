---
title: Expériences
area: cards
summary: Testez ce qui vous fait davantage citer dans les réponses des IA. The Machine trouve les sujets et rédige les pages. Vous lancez chaque test, et elle vous dit honnêtement ce qu’il a donné.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
translated: c2e117f1fb039430
---
Un objectif peut lancer des expériences, de petits tests pour voir ce qui le fait progresser. Pour l’instant, cela concerne un seul type d’objectif : être cité plus souvent dans les réponses d’assistants IA comme ChatGPT, avec [Rankshift](rankshift.md) ou [Trakkr](trakkr.md) connecté.

Les expériences sont d’abord testées sur quelques Machines. Vous ne les verrez peut-être pas encore.

## Activer les expériences

Dans **Apprentissage**, ouvrez **Ce que j’ai appris**. Sous **Objectifs**, appuyez sur **Modifier** pour un objectif, cochez **Lancer des expériences**, puis enregistrez. **L’IA qu’elle peut utiliser** définit la quantité de votre modèle d’IA qu’elle peut utiliser chaque semaine : **Un peu**, **Normal** ou **Beaucoup**.

Environ une fois par semaine, elle examine vos chiffres pour repérer les sujets sur lesquels vos concurrents sont cités, mais vous presque jamais. Quand un test peut vous apprendre quelque chose, une tâche vous propose les pages qu’elle a rédigées, uniquement à partir du contenu de votre propre site Web.

## Lancer un test

La tâche présente le test en entier : ce qui changerait, ce qu’elle a observé et la façon dont les résultats seront évalués. Les sujets qui recevront une page sont tirés au sort. Les autres restent inchangés pour servir de comparaison.

1. Ouvrez chaque page, appuyez sur **Copier**, puis collez-la sur votre site Web. Les titres et le texte en gras sont également copiés.
2. Appuyez sur **En ligne**. Cela lance uniquement la mesure. The Machine ne publie pas les pages à votre place.

## Si votre site Web est sur GitHub

Si GitHub est connecté et que Claude est votre IA sur votre propre ordinateur Linux, **Modifier** sur l’objectif vous demande aussi le **Dépôt GitHub du site Web**. Les nouveaux tests apportent alors les modifications au code de votre site Web, prêtes à être fusionnées.

Seuls les fichiers de pages peuvent être modifiés, comme le texte, les styles et les modèles, jamais les packages, les scripts ou les paramètres. Les fichiers contenant des clés ne sont pas lus.

**Code pour** dans la tâche affiche chaque ligne. **Fusionner et démarrer** crée une pull request contenant exactement ce code et la fusionne une fois les vérifications réussies, selon les règles de votre dépôt. Si une vérification manuelle est nécessaire, la pull request reste en attente. Si votre dépôt utilise une file de fusion, vous devez fusionner la pull request vous-même. Si une vérification échoue, rien n’est fusionné et une tâche vous en indique la raison.

Le code est ajouté à la version la plus récente de votre site Web. Si l’un des mêmes fichiers a été modifié, renommé ou supprimé depuis, rien n’est fusionné et une nouvelle proposition est créée. Dans le rare cas où cela arrive au moment même de la fusion, une tâche vous en informe et aucune mesure n’est effectuée.

La fusion publie aussi les modifications si votre dépôt le fait. La mesure commence quand GitHub indique que votre site Web est à jour, ou quand vous appuyez sur **En ligne**.

## Mettre une proposition de côté

**En suggérer une autre** met la proposition de côté pour en proposer une autre. **Pas nécessaire** la met de côté définitivement : le même test ne sera pas proposé à nouveau, sauf si l’objectif ou les chiffres changent réellement. Une proposition laissée sans réponse disparaît après deux semaines.

Chaque lancement apparaît dans [Activité](activity.md) et génère une notification. Vous verrez donc si un test a été lancé sans vous.

## Résultats

Après six semaines, une tâche vous indique si le test a fonctionné, s’il n’a rien apporté ou si les résultats ne permettent pas de conclure. Les deux premières semaines ne sont pas prises en compte, car il faut d’abord que les pages soient repérées. Le test se termine plus tôt si les sujets ayant reçu une nouvelle page diminuent nettement. **Ce que j’ai appris** sur l’objectif conserve tous les résultats, et la prochaine proposition en tient compte.

S’il y a peu de sujets, une version plus restreinte du test peut être proposée. Elle peut indiquer que vos sujets ont progressé davantage que les autres, mais pas que les pages en sont la cause.

## Quand aucun test n’est proposé

L’objectif vous en indique la raison : aucun service connecté ne mesure les résultats, l’historique est trop court, vous suivez trop peu de questions ou votre site Web de marque n’est pas identifié. Ajoutez alors son adresse à l’objectif. Si vous suivez trop peu de questions, **Questions à suivre en premier** vous indique lesquelles ajouter dans Rankshift ou Trakkr.

## Mettre en pause ou arrêter

**Mettre en pause** l’objectif empêche le lancement de nouveaux tests, mais les tests en cours continuent d’être mesurés. **Arrêter** met fin à un test. Si une modification est en cours de fusion à ce moment-là, The Machine vous le signale, car il est alors trop tard pour l’arrêter. Décochez **Lancer des expériences** dans **Modifier** pour toutes les arrêter. C’est aussi ainsi que vous désactivez les expériences pour un objectif qui ne peut encore en lancer aucune : dans ce cas, il n’y a rien à mettre en pause.

## Limites

Une expérience ne peut rien envoyer ni dépenser. Elle ne fusionne que le code que vous avez approuvé, et aucune autre IA ou agent ne peut en lancer une par l’intermédiaire de The Machine. Sur votre propre ordinateur, il y a toutefois une limite : une action classique [Faire](do-it.md) ou un transfert à un agent de programmation s’exécute en votre nom. Il pourrait donc appuyer sur le bouton à votre place, tout comme il pourrait déjà modifier vos fichiers. La notification est là pour vous en informer.
