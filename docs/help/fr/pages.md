---
title: Pages
area: graph
summary: Des pages privées que vous façonnez vous-même, avec les chiffres de vos services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 67af98d20f3097e8
---
**Pages** est une expérimentation. Quand cette fonctionnalité est activée pour votre Machine, elle apparaît dans la barre latérale. Les pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, indiquez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans les réponses de l’IA par rapport à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de votre demande. Vous pouvez ensuite la corriger. « Nos deux principaux concurrents » est recherché dans les chiffres. Si elle vous pose une question, répondez dans le même champ.

Ce champ ne modifie que la page. Pour obtenir des conseils ou demander une action, comme « envoyer ceci par e-mail tous les lundis », elle propose **Ouvrir dans le chat** : une nouvelle tâche préremplie avec votre phrase, qui ne sera exécutée que si vous l’ajoutez.

## Modifier une page

Indiquez dans le même champ ce que vous souhaitez modifier : « les 90 derniers jours », « mettre le tableau en premier », « supprimer les sources ». Vous pouvez aussi le faire manuellement :

- **Période** : choisissez-la sous le nom de la page. Un graphique peut avoir sa propre période, dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Le signe × en retire un.
- **⋯** sur un bloc : faites-le glisser pour le déplacer, ou sélectionnez-le pour le déplacer, le renommer ou le supprimer, ou encore pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : écrivez sous le dernier bloc. Les lignes qui commencent par un tiret deviennent une liste. **Ajouter les éléments ouverts aux tâches**, dans le menu ⋯ de la liste, crée des tâches à partir de ces éléments.
- **Tableaux** : sélectionnez une cellule d’un tableau créé à partir de vos messages pour la corriger. Votre version est conservée.
- **Ordre** : dites « trier par date ». Les éléments les plus récents s’affichent en premier, ou les plus proches si tout est à venir. Dites « du plus ancien au plus récent » pour inverser l’ordre.

Chaque modification peut être annulée avec **Annuler**. Si une opération prend trop de temps ou échoue, rien ne change et votre phrase reste dans le champ pour que vous puissiez réessayer.

## D’où viennent les données

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce, et sont récupérés chaque fois que vous ouvrez la page. Les tableaux sont créés à partir de vos messages et de vos réunions, retrouvés grâce aux mots utilisés et à leur sens, puis actualisés quand ces messages changent.

Sélectionnez la ligne sous le nom de la page pour voir ses sources et leur fraîcheur. L’historique de votre navigateur n’est jamais utilisé.

Pendant qu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans les réponses de l’IA, en commençant par celles qui vous mentionnent le moins.

Si une page a besoin d’un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis cette page. Celle-ci se remplit automatiquement une fois la première récupération terminée.
