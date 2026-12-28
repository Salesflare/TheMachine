---
title: Pages
area: graph
summary: Des pages privées que vous créez avec les personnes que vous connaissez, vos tableaux et vos tâches, les chiffres de services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_kept.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 96831a6622b42ea3
---
**Pages** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Vos pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, décrivez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans les réponses des IA face à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de votre demande. Vous pouvez ensuite la corriger. « Nos deux plus grands concurrents » est recherché dans les chiffres. Si votre Machine vous pose une question, répondez dans le même champ.

Une page commence par consulter ce que votre Machine conserve elle-même : vos tableaux, projets, personnes, organisations, anniversaires, promesses, documents partagés, tâches, objectifs, routines et agenda. Elle ne recherche dans vos messages que ce qu’elle ne conserve pas elle-même.

Posez des questions sur des personnes ou des organisations pour compter ou répertorier toutes les personnes que vous connaissez : « mes contacts LinkedIn par poste », « les entreprises par secteur » ou « à qui n’ai-je pas parlé depuis trois mois ? ». La recherche peut se faire par poste, organisation, pays, secteur, étiquette, application, dernier contact ou année de connexion.

Touchez un nombre pour voir les personnes qu’il inclut. Les personnes sur lesquelles votre Machine ne sait rien sont également comptées, afin que le total soit juste. Une liste affiche les 30 premiers résultats et indique le nombre total avec **Tout afficher**.

Dites « qui avance dans le parcours des testeurs » : votre Machine trouve le tableau qui convient, même si son nom l’exprime autrement. La page affiche alors :

- le nombre de projets à chaque étape et leur durée moyenne à cette étape
- qui a changé d’étape, de laquelle à laquelle, et quand
- qui n’a pas changé d’étape pendant toute la période
- qui a atteint la dernière étape, et le nombre de jours que cela a pris

Si vous avez plusieurs tableaux, choisissez-en un autre à côté de la période. Toute la page porte alors sur ce tableau. Le nom que la page s’est donné change avec le tableau ; celui que vous lui avez donné reste le même. Touchez le nom d’un projet pour l’ouvrir.

Les informations que votre Machine connaît déjà s’affichent immédiatement. Les recherches dans vos messages, notes et réunions prennent plus de temps, jusqu’à quelques minutes. Le nom de la page et ses sections s’affichent tout de suite, puis chaque section se remplit dès qu’elle est prête. Le champ indique ce que votre Machine est en train de faire, avec **Arrêter**.

Vous pouvez quitter la page, fermer l’application ou continuer à la modifier. Si vous écrivez autre chose dans le champ, votre Machine en tient compte. Dans la liste, la page indique **En cours de création**. Vous recevez une notification lorsqu’elle est prête si vous ne la consultez pas. Une seule page est créée à la fois.

Avant d’indiquer qu’une information est introuvable, votre Machine vérifie une nouvelle fois ce qu’elle conserve elle-même. Si les résultats ne sont peut-être pas exhaustifs, la page le précise.

Sous chaque tableau, vous voyez le nombre de messages consultés et la période concernée. Si la création s’interrompt alors qu’il reste des sections à remplir, les résultats déjà trouvés sont conservés et **Continuer** reprend le travail. Lorsque vous atteignez la limite de votre forfait IA, la création se met en pause puis reprend automatiquement. Vous pouvez toujours effectuer les modifications qui ne nécessitent aucune recherche.

Le champ sert uniquement à modifier la page. Pour obtenir des conseils ou demander une action, comme « envoyer cet e-mail tous les lundis », votre Machine propose **Ouvrir dans le chat**. Cela crée une nouvelle tâche préremplie avec votre phrase, qui ne fait rien tant que vous ne l’ajoutez pas.

## Modifier une page

Indiquez les modifications dans le même champ : « les 90 derniers jours », « mettre le tableau en premier », « supprimer les sources ». Vous pouvez aussi effectuer les modifications manuellement :

- **Période** : choisissez une période sous le nom de la page. Un graphique peut avoir sa propre période dans son menu ⋯.
- **Comparer** : ajoutez jusqu’à trois concurrents à un graphique. Touchez × pour en retirer un.
- **⋯** sur un bloc : faites glisser le bloc pour le déplacer, ou touchez-le pour le déplacer, le renommer ou le supprimer, ou pour afficher un graphique sous forme de tableau.
- **Vos propres mots** : écrivez sous le dernier bloc. Les lignes qui commencent par un tiret deviennent une liste. **Ajouter les éléments ouverts aux tâches**, dans le menu ⋯ de la liste, les transforme en tâches.
- **Tableaux** : touchez une cellule d’un tableau créé à partir de vos messages pour la corriger. Votre version est conservée.
- **Commande** : dites « trier par date ». Les éléments les plus récents s’affichent en premier, ou les plus proches si tout est à venir. Dites « du plus ancien au plus récent » pour inverser l’ordre.

**Marques dans les réponses de l’IA** et **Par modèle d’IA** affichent la moyenne de la période choisie et indiquent si elle a augmenté ou diminué par rapport à la période précédente. Si le nombre de jours est insuffisant pour une comparaison fiable, la cellule l’indique. Un service qui ne fournit que son dernier chiffre pour chaque modèle d’IA affiche uniquement ce chiffre.

Si rien ne change, le champ en explique la raison : la page affiche déjà ce résultat, la page ne peut pas effectuer cette action et indique ce qu’elle peut faire, ou elle n’a rien trouvé à ce sujet.

Chaque modification peut être annulée avec **Annuler**. Si votre phrase est incompréhensible à ce moment-là, rien ne change et elle reste dans le champ pour que vous puissiez réessayer.

## D’où viennent les informations

Les informations que votre Machine conserve elle-même sont calculées à partir de vos données chaque fois que vous ouvrez la page, sans IA. L’IA classe uniquement les intitulés de poste, une seule fois et sans les noms, car « Founder » et « Oprichter » désignent le même métier.

Les changements d’étape dans un tableau sont connus à partir du premier changement conservé. La ligne sous le nom de la page indique depuis quand. Si la période remonte plus loin, il n’y a rien à comparer : la page indique donc uniquement les données conservées.

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce. Ils sont consultés chaque fois que vous ouvrez la page. Lorsqu’un service répète uniquement ses derniers chiffres, le graphique s’arrête au dernier jour où les chiffres diffèrent et le précise. Les tableaux sont créés à partir de vos messages, notes et réunions, en recherchant des mots et leur sens.

Chaque ligne provient de messages que votre Machine peut retrouver. Les chiffres absents de ces messages sont ignorés. Lorsque vous ouvrez une page, tout tableau datant de plus d’un jour est actualisé si ses messages ont changé. La création d’une page ne fait que lire : elle n’envoie, ne modifie et n’ouvre rien d’autre.

Touchez la ligne sous le nom de la page pour voir les sources et leur date de mise à jour. L’historique de votre navigateur n’est jamais utilisé.

Lorsqu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans les réponses des IA, en commençant par celles qui vous mentionnent le moins.

Si une page nécessite un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis la page : celle-ci se remplit automatiquement une fois la première recherche terminée.
