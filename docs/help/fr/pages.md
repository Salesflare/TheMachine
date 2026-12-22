---
title: Pages
area: graph
summary: Des pages privées que votre Machine tient à jour à partir de vos messages et des services connectés, par exemple pour comparer des devis ou suivre un projet.
covers: tab:pages
code: living_pages.py, living_watch.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-edit.js
order: 8
translated: 86a67b043e87bdd9
---
**Pages** est une expérience en test. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale.

## Créer une page

Choisissez **Nouvelle page** et décrivez avec vos propres mots ce que vous souhaitez suivre, dans la langue de votre choix. Par exemple, comparez les devis de paysagistes, obtenez une vue d’ensemble d’un projet ou consultez les chiffres d’un rapport mensuel. Vous pouvez aussi demander une page dans le chat d’une tâche. Le nom d’une page correspond à ce qu’elle suit. Les pages restent privées.

## Contenu d’une page

The Machine utilise la meilleure source disponible pour le sujet. Les chiffres d’un service que vous avez connecté sont prioritaires, par exemple Rankshift, Trakkr, Stripe ou Salesforce. Viennent ensuite vos messages, notes, rendez-vous et fiches associées. Une page consacrée à des chiffres affiche les plus récents et leur évolution, puis des graphiques et des tableaux, chacun accompagné de sa source. Les pages de l’historique de votre navigateur ne sont jamais utilisées.

S’il n’y a encore rien à afficher, la page indique ce qu’elle attend, par exemple **Connectez Rankshift pour afficher ces données.** Connectez le service depuis cette page. La page se remplit automatiquement dès que la première lecture est terminée.

## Garder les informations à jour

Ouvrez une source sous un bloc pour la vérifier. **Modifier** un bloc, puis choisir **Enregistrer et épingler** permet de conserver votre version, y compris chaque cellule du bloc. Vérifier un élément épingle également le bloc. **Ajouter une tâche** ajoute un élément à votre liste. Ouvrez la tâche pour accéder aux étapes habituelles **Faire** et **Envoyer**.

## Mises à jour

The Machine recherche les changements après dix minutes sans activité, jusqu’à quatre mises à jour automatiques par jour et par page. Une page en attente des données d’un service se remplit dès qu’elles sont disponibles. Les blocs épinglés restent tels que vous les avez laissés. Vérifiez la **Dernière actualisation** en haut de la page ainsi que l’heure de mise à jour de chaque bloc. Au maximum une fois par semaine, un projet faisant l’objet de plusieurs conversations actives peut faire l’objet d’une suggestion de page ici.
