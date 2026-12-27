---
title: Pages
area: graph
summary: Des pages privées à façonner vous-même, avec vos tableaux, vos tâches et votre agenda, les chiffres de vos services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: c1d0540d73075552
---
**Pages** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Vos pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, décrivez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans les réponses de l’IA face à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de votre demande, puis vous pouvez la corriger. « Nos deux principaux concurrents » est recherché dans les chiffres. Si votre Machine vous pose une question, répondez dans le même champ.

Une page consulte d’abord ce que votre Machine conserve elle-même : vos tableaux, projets, personnes, tâches, objectifs, routines et votre agenda. Demandez « qui avance dans le parcours des testeurs », et elle trouve le tableau correspondant, même si son nom utilise d’autres mots. La page affiche alors :

- le nombre de projets à chaque étape et leur durée moyenne à cette étape
- qui a changé d’étape, de laquelle à laquelle, et quand
- qui n’a pas changé d’étape pendant toute la période
- qui a atteint la dernière étape, et en combien de jours

Si vous avez plusieurs tableaux, choisissez-en un autre à côté de la période pour afficher toute la page à son sujet. Le nom choisi par la page évolue avec elle ; celui que vous lui avez donné reste le même. Le nom d’un projet ouvre ce projet.

Les informations déjà disponibles s’affichent immédiatement. Les recherches dans vos messages, notes et réunions prennent plus de temps, jusqu’à quelques minutes. Le nom de la page et ses sections s’affichent tout de suite, puis chaque section se remplit dès qu’elle est prête. Au-dessus du champ, vous voyez ce que la page est en train de faire, avec **Arrêter**.

Vous pouvez quitter la page, fermer l’application ou continuer à la modifier en attendant. Si vous écrivez autre chose dans le champ, la page en tient compte. Dans la liste, la page affiche **En cours de création**. Vous recevez une notification quand elle est prête si vous ne la consultez pas. Une seule page est créée à la fois.

Si une information est introuvable, la page indique ce qui manque. Elle signale aussi si elle a peut-être trouvé moins de résultats qu’il n’y en a. Sous chaque tableau, elle précise le nombre de messages consultés et la période couverte. Si la création s’arrête alors que certaines sections ne sont pas encore remplies, les résultats trouvés sont conservés. Choisissez **Continuer** pour compléter le reste. Si vous atteignez la limite de votre forfait IA, la création attend, puis reprend automatiquement. Les modifications qui ne nécessitent aucune recherche restent possibles.

Le champ sert uniquement à modifier la page. Pour obtenir un conseil ou demander une action, par exemple « envoyer ceci par e-mail tous les lundis », la page vous propose **Ouvrir dans le chat**. Cela crée une nouvelle tâche avec votre phrase préremplie, qui ne sera exécutée que si vous l’ajoutez.

## Modifier la page

Indiquez dans le même champ ce que vous souhaitez modifier : « les 90 derniers jours », « mettre le tableau en premier », « supprimer les sources ». Vous pouvez aussi effectuer ces modifications manuellement :

- **Période** : choisissez-la sous le nom de la page. Un graphique peut avoir sa propre période, dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Appuyez sur × pour en retirer un.
- **⋯** sur un bloc : faites glisser le bloc pour le déplacer, ou appuyez dessus pour le déplacer, le renommer ou le supprimer, ou pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : écrivez sous le dernier bloc. Les lignes commençant par un tiret deviennent une liste. Dans le menu ⋯ de la liste, **Ajouter les éléments ouverts aux tâches** les transforme en tâches.
- **Tableaux** : appuyez sur une cellule d’un tableau créé à partir de vos messages pour la corriger. Votre version est conservée.
- **Ordre** : demandez « trier par date ». Les éléments les plus récents s’affichent en premier, ou les plus proches si tout est à venir. Demandez « les plus anciens en premier » pour inverser l’ordre.

**Marques dans les réponses de l’IA** et **Par modèle d’IA** affichent la moyenne pour la période choisie et indiquent si elle a augmenté ou diminué par rapport à la période précédente. Si le nombre de jours est insuffisant pour une comparaison fiable, la cellule le précise. Un service qui ne fournit que son dernier chiffre pour chaque modèle d’IA affiche uniquement ce chiffre.

Si rien ne change, le champ vous en indique la raison : la page affiche déjà cette information, elle ne peut pas faire cela (et précise ce qu’elle peut faire), ou elle n’a rien trouvé à ce sujet.

Chaque modification peut être annulée avec **Annuler**. Si votre phrase est momentanément incompréhensible, rien ne change et elle reste dans le champ pour que vous puissiez réessayer.

## D’où viennent les informations

Les informations que votre Machine conserve elle-même sont calculées à partir de vos données chaque fois que vous ouvrez la page, sans IA. Les changements d’étape dans un tableau sont connus à partir du premier changement conservé. La ligne sous le nom de la page indique depuis quand. Si la période remonte plus loin, il n’y a rien à comparer : la page affiche uniquement les informations conservées.

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce. Ils sont consultés chaque fois que vous ouvrez la page. Les tableaux sont créés à partir de vos messages, notes et réunions, en recherchant des mots et leur sens.

Chaque ligne provient de messages que votre Machine peut retrouver, et tout chiffre qui n’y figure pas est omis. Quand vous ouvrez une page, les tableaux datant de plus d’un jour sont actualisés si leurs messages ont changé. La création d’une page ne fait que lire : elle n’envoie, ne modifie et n’ouvre rien d’autre.

Appuyez sur la ligne sous le nom de la page pour voir ses sources et leur date de mise à jour. Votre historique de navigation n’est jamais utilisé.

Pendant qu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans les réponses de l’IA, en commençant par celles qui vous mentionnent le moins.

Si une page nécessite un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis cette page. Elle se remplira automatiquement une fois la première lecture terminée.
