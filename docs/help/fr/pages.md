---
title: Pages
area: graph
summary: Des pages privées à créer vous-même, avec vos tableaux, tâches et agenda, les chiffres de vos services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 8f409055170ae96b
---
**Pages** est une fonctionnalité expérimentale. Quand elle est activée pour votre Machine, elle apparaît dans la barre latérale. Vos pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, indiquez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans les réponses de l’IA face à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de votre demande, et vous pouvez ensuite la corriger. « Nos deux principaux concurrents » est recherché dans les chiffres. Si votre Machine vous pose une question, répondez dans le même champ.

Une page examine d’abord ce que votre Machine conserve elle-même : vos tableaux, projets, personnes, tâches, objectifs, routines et votre agenda. Demandez « qui avance dans le pipeline de test » et elle trouve le tableau qui correspond, même si son nom utilise d’autres mots. La page affiche ensuite :

- le nombre de projets à chaque étape, et le temps moyen passé à chacune
- qui a changé d’étape, de laquelle à laquelle, et quand
- qui n’a pas changé d’étape pendant toute la période
- qui a atteint la dernière étape, et le nombre de jours que cela a pris

Si vous avez plusieurs tableaux, choisissez-en un autre à côté de la période. Toute la page portera alors sur celui-ci. Le nom choisi par la page change au fil du temps, mais pas celui que vous lui avez donné. Le nom d’un projet ouvre le projet.

Le champ sert uniquement à modifier la page. Pour obtenir des conseils ou demander une action, comme « envoyer cet e-mail tous les lundis », votre Machine propose **Ouvrir dans le chat**. Une nouvelle tâche est alors créée avec votre phrase déjà saisie, mais elle n’est envoyée nulle part tant que vous ne l’ajoutez pas.

## Modifier la page

Indiquez ce que vous souhaitez modifier dans le même champ : « 90 derniers jours », « placer le tableau en premier », « supprimer les sources ». Vous pouvez aussi faire les modifications vous-même :

- **Période** : choisissez-la sous le nom de la page. Un graphique peut avoir sa propre période, accessible dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Appuyez sur × pour en retirer un.
- **⋯** sur un bloc : faites glisser le bloc pour le déplacer, ou appuyez sur ⋯ pour le déplacer, le renommer ou le supprimer, ou pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : saisissez du texte sous le dernier bloc. Les lignes qui commencent par un tiret deviennent une liste. **Ajouter les éléments ouverts aux tâches**, dans le menu ⋯ de la liste, les transforme en tâches.
- **Tableaux** : appuyez sur une cellule d’un tableau créé à partir de vos messages pour la corriger. Votre version est conservée.
- **Ordre** : dites « trier par date ». Les éléments les plus récents apparaissent en premier, ou les plus proches dans le temps si tout est à venir. Dites « du plus ancien au plus récent » pour inverser l’ordre.

**Marques dans les réponses de l’IA** et **Par modèle d’IA** affichent la moyenne de la période choisie et indiquent si elle a augmenté ou diminué par rapport à la période précédente. S’il n’y a pas assez de jours pour une comparaison équitable, la cellule le signale. Un service qui ne fournit que son dernier chiffre pour chaque modèle d’IA affiche uniquement celui-ci.

Si rien ne change, le champ explique pourquoi : la page affiche déjà ces informations, elle ne peut pas effectuer cette action (et indique ce qu’elle peut faire), ou elle n’a rien trouvé à ce sujet.

Chaque modification peut être annulée avec **Annuler**. Si une opération prend trop de temps ou échoue, rien ne change et votre phrase reste dans le champ pour que vous puissiez réessayer.

## D’où viennent les données

Les données que votre Machine conserve elle-même sont calculées à partir de vos propres informations chaque fois que vous ouvrez la page, sans IA. Les changements d’étape d’un tableau sont connus à partir du premier changement conservé : la ligne sous le nom de la page indique depuis quand. Si la période remonte plus loin, il n’y a rien à comparer. La page affiche donc uniquement les informations conservées.

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce, et sont récupérés chaque fois que vous ouvrez la page. Les tableaux sont créés à partir de vos messages et réunions, en fonction des mots utilisés et du sens, puis actualisés lorsque ces messages changent.

Appuyez sur la ligne sous le nom de la page pour voir ses sources et leur fraîcheur. L’historique de votre navigateur n’est jamais utilisé.

Lorsqu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans les réponses de l’IA, en commençant par celles qui vous mentionnent le moins.

Si une page a besoin d’un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis la page, et celle-ci se remplira automatiquement une fois la première récupération terminée.
