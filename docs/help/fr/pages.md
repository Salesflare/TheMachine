---
title: Pages
area: graph
summary: Des pages privées à votre image, avec les chiffres de vos services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: living_pages.py, page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 3135b079da768a7c
---
**Pages** est une fonctionnalité expérimentale. Lorsqu’elle est activée sur votre Machine, Pages apparaît dans la barre latérale. Les pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, indiquez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité IA par rapport à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de vos indications, puis vous pouvez la corriger. « Nos deux principaux concurrents » est recherché dans les données chiffrées. Si votre Machine vous pose une question, répondez dans le même champ.

Le champ ne modifie que la page. Pour obtenir des conseils ou demander une action, comme « envoyer ça par e-mail tous les lundis », votre Machine propose **Ouvrir dans le chat** : une nouvelle tâche préremplie avec votre phrase, qui reste inactive tant que vous ne l’ajoutez pas.

## Modifier une page

Indiquez ce que vous voulez changer dans le même champ : « les 90 derniers jours », « mettre le tableau en premier », « supprimer les sources ». Vous pouvez aussi faire les changements manuellement :

- **Période** : choisissez-la sous le nom de la page. Un graphique peut avoir sa propre période, dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Touchez × pour en retirer un.
- **⋯** sur un bloc : faites glisser le bloc pour le déplacer, ou touchez ⋯ pour le déplacer, le renommer ou le supprimer, ou pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : écrivez sous le dernier bloc. Les lignes qui commencent par un tiret deviennent une liste. **Ajouter les éléments ouverts aux tâches**, dans le menu ⋯ de la liste, crée des tâches à partir de celle-ci.
- **Tableaux** : touchez une cellule d’un tableau créé à partir de vos messages pour la corriger. Votre version est conservée.
- **Ordre** : dites « trier par date ». Les éléments les plus récents s’affichent en premier, ou les plus proches si tout est à venir. Dites « du plus ancien au plus récent » pour inverser l’ordre.

Chaque changement peut être annulé avec **Annuler**. Si une opération prend trop de temps ou échoue, rien ne change et votre phrase reste dans le champ pour que vous puissiez réessayer.

## Sources des données

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce. Ils sont récupérés chaque fois que vous ouvrez la page. Les tableaux sont créés à partir de vos messages et de vos réunions, repérés grâce aux mots et au sens, puis actualisés lorsque ces messages changent.

Touchez la ligne sous le nom de la page pour voir ses sources et la date de leur dernière actualisation. L’historique de votre navigateur n’est jamais utilisé.

Lorsqu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité IA, en commençant par celles qui vous mentionnent le moins.

Si une page a besoin d’un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis la page : celle-ci se remplit automatiquement une fois la première récupération des données terminée.
