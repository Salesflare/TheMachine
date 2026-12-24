---
title: Pages
area: graph
summary: Des pages privées à votre image, avec les chiffres de vos services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: a228efed028a52be
---
**Pages** est une fonctionnalité expérimentale. Quand elle est activée pour votre Machine, Pages apparaît dans la barre latérale. Vos pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, indiquez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans les réponses de l’IA face à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de ces informations, puis vous pouvez la corriger. La recherche de « nos deux principaux concurrents » se fait dans les chiffres. Si elle vous pose une question, répondez dans le même champ.

Ce champ ne modifie que la page. Pour demander conseil ou lancer une action, comme « envoyer ceci tous les lundis par e-mail », elle propose **Ouvrir dans le chat** : une nouvelle tâche préremplie avec votre phrase, qui ne sera créée que lorsque vous l’ajouterez.

## Modifier la page

Indiquez ce que vous voulez changer dans le même champ : « les 90 derniers jours », « placer le tableau en premier », « supprimer les sources ». Vous pouvez aussi faire les changements vous-même :

- **Période** : choisissez-la sous le nom de la page. Un graphique peut avoir sa propre période, dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Appuyez sur × pour en retirer un.
- **⋯** sur un bloc : faites glisser le bloc pour le déplacer, ou appuyez sur ⋯ pour le déplacer, le renommer ou le supprimer, ou encore pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : écrivez sous le dernier bloc. Les lignes qui commencent par un tiret deviennent une liste. **Ajouter les éléments ouverts aux tâches** dans le menu ⋯ de la liste crée des tâches à partir de ces éléments.
- **Tableaux** : appuyez sur une cellule d’un tableau créé à partir de vos messages pour la modifier. Votre version est conservée.
- **Ordre** : dites « trier par date ». Les éléments les plus récents s’affichent en premier, ou les plus proches si tout est à venir. Dites « du plus ancien au plus récent » pour inverser l’ordre.

Chaque modification peut être annulée avec **Annuler**. Si une opération prend trop de temps ou échoue, rien ne change et votre phrase reste dans le champ. Vous pouvez donc réessayer.

## Origine des données

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce. Ils sont récupérés chaque fois que vous ouvrez la page. Les tableaux sont créés à partir de vos messages et réunions, repérés grâce aux mots qu’ils contiennent et à leur sens. Ils sont mis à jour lorsque ces messages changent.

Appuyez sur la ligne sous le nom de la page pour voir ses sources et leur niveau de fraîcheur. L’historique de votre navigateur n’est jamais utilisé.

Pendant qu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans les réponses de l’IA, en commençant par celles qui vous mentionnent le moins.

Si une page nécessite un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis la page : celle-ci se remplira automatiquement une fois la première lecture terminée.
