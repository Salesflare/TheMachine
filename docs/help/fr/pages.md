---
title: Pages
area: graph
summary: Des pages privées que vous créez à votre façon, avec les chiffres de vos services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: living_pages.py, machine/knowledge/page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: b911cf9fc515536a
---
**Pages** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Vos pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, décrivez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans l’IA par rapport à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de vos indications, et vous pouvez ensuite la corriger. « Nos deux principaux concurrents » est recherché dans les chiffres. Si elle vous pose une question, répondez dans le même champ.

Ce champ sert uniquement à modifier la page. Pour demander un conseil ou une action, comme « envoyer ça par e-mail tous les lundis », elle propose **Ouvrir dans le chat** : une nouvelle tâche préremplie avec votre phrase, qui ne sera créée que lorsque vous l’ajouterez.

## Modifier la page

Indiquez les changements souhaités dans le même champ : « les 90 derniers jours », « mettre le tableau en premier », « supprimer les sources ». Vous pouvez aussi les faire vous-même :

- **Période** : choisissez-la sous le nom de la page. Un graphique peut avoir sa propre période dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Appuyez sur × pour en retirer un.
- **⋯** sur un bloc : faites-le glisser pour le déplacer, ou touchez-le pour le déplacer, le renommer ou le supprimer, ou pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : écrivez sous le dernier bloc. Les lignes qui commencent par un tiret deviennent une liste. **Ajouter les éléments ouverts aux tâches**, dans le menu ⋯ de la liste, les transforme en tâches.
- **Tableaux** : touchez une cellule d’un tableau créé à partir de vos messages pour la corriger. Votre version est conservée.
- **Ordre** : dites « trier par date ». Les éléments les plus récents apparaissent en premier, ou les plus proches dans le temps si tout est à venir. Dites « du plus ancien au plus récent » pour inverser l’ordre.

Chaque modification peut être annulée avec **Annuler**. Si une opération prend trop de temps ou échoue, rien ne change et votre phrase reste dans le champ pour que vous puissiez réessayer.

## D’où viennent les données

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce, et sont récupérés chaque fois que vous ouvrez la page. Les tableaux sont créés à partir de vos messages et réunions, repérés grâce aux mots utilisés et au sens, puis actualisés lorsque ces messages changent.

Touchez la ligne sous le nom de la page pour voir ses sources et savoir à quel point elles sont récentes. L’historique de votre navigateur n’est jamais utilisé.

Pendant qu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans l’IA, en commençant par celles qui vous mentionnent le moins.

Si une page a besoin d’un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis cette page, et celle-ci se remplira automatiquement une fois la première lecture terminée.
