---
title: Pages
area: graph
summary: Des pages privées que vous créez avec les personnes que vous connaissez, vos tableaux et vos tâches, les chiffres de services connectés, des tableaux tirés de vos messages et vos propres mots.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_making.py, machine/knowledge/page_query.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_kept.py, machine/knowledge/page_work.py, machine/knowledge/page_fill.py, machine/knowledge/page_answer.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: ebe4e5387f5293db
---
**Pages** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Vos pages restent privées.

## Créer une page

Choisissez **Nouvelle page**. Dans le champ en bas, décrivez ce que la page doit afficher, dans la langue de votre choix, par exemple « notre visibilité dans les réponses des IA face à deux concurrents » ou « un tableau des devis pour le jardin ». Vous pouvez aussi commencer à écrire. Vous pouvez également demander une page dans le chat d’une tâche.

Votre Machine crée la meilleure page possible à partir de votre demande. Vous pouvez ensuite la corriger. « Nos deux plus grands concurrents » est recherché dans les chiffres. Si votre Machine vous pose une question, répondez dans le même champ.

Une page commence par consulter ce que votre Machine conserve elle-même : vos tableaux, projets, personnes, organisations, anniversaires, promesses, documents partagés, tâches, objectifs, routines et agenda. Elle ne recherche dans vos messages que ce qu’elle ne conserve pas elle-même.

Posez des questions sur des personnes ou des organisations pour compter ou répertorier toutes les personnes que vous connaissez : « mes contacts LinkedIn par poste », « les entreprises par secteur » ou « à qui n’ai-je pas parlé depuis trois mois ? ». La recherche peut se faire par poste, organisation, pays, secteur, étiquette, application, dernier contact ou année de connexion.

Posez une question et la réponse s’affiche en grand en haut, avec les lignes qui la justifient en dessous : « combien de personnes dont je connais la date d’anniversaire », « quelle semaine a compté le plus de réunions », « quand est mon prochain vol », « quel est notre retard sur notre principal concurrent ». Votre Machine calcule la réponse à partir de ces lignes, sans jamais la deviner.

Les factures et autres éléments trouvés dans vos messages sont répertoriés avec le message correspondant, sans être additionnés ni comptés : un élément manquant fausserait le total. Si la page ne peut pas calculer le résultat, elle vous le signale.

Indiquez le nom d’un projet, d’une étape ou d’une personne : seuls les résultats correspondants s’affichent, avec leur nombre total.

Touchez un nombre pour voir les personnes qu’il inclut. Les personnes sur lesquelles votre Machine ne sait rien sont également comptées, afin que le total soit juste. Une liste affiche les 30 premiers résultats et indique le nombre total avec **Tout afficher**.

Dites « qui avance dans le parcours des testeurs » : votre Machine trouve le tableau qui convient, même si son nom l’exprime autrement. La page affiche alors :

- le nombre de projets à chaque étape et leur durée moyenne à cette étape
- qui a changé d’étape, de laquelle à laquelle, et quand
- qui n’a pas changé d’étape pendant toute la période
- qui a atteint la dernière étape, avec sa valeur, ou le nombre de jours nécessaires sur un tableau sans valeurs

Si vous avez plusieurs tableaux, choisissez-en un autre à côté de la période. Toute la page porte alors sur ce tableau. Le nom que la page s’est donné change avec le tableau ; celui que vous lui avez donné reste le même. Touchez le nom d’un projet pour l’ouvrir.

Les informations qu’elle connaît déjà s’affichent tout de suite. Les recherches dans vos messages, notes et réunions prennent plus de temps : généralement une dizaine de secondes, parfois quelques minutes. Le nom de la page et ses sections s’affichent immédiatement, puis chaque section se remplit dès qu’elle est prête. Au-dessus du champ, vous voyez ce qu’elle fait, avec **Arrêter**.

Vous pouvez quitter la page, fermer l’application ou continuer à la modifier. Si vous écrivez autre chose dans le champ, votre Machine en tient compte. Dans la liste, la page indique **En cours de création**. Vous recevez une notification lorsqu’elle est prête si vous ne la consultez pas. Une seule page est créée à la fois.

Elle effectue ses recherches avec vos mots, avec d’autres mots pour désigner la même chose et dans les autres langues utilisées pour vous écrire. Demandez par exemple les vœux d’anniversaire : elle indique aussi combien vous en avez reçus sur chaque application et à qui vous n’avez pas encore répondu. Pour le savoir, elle vérifie si vous avez répondu dans la même conversation.

Avant d’indiquer qu’elle ne trouve pas quelque chose, votre Machine vérifie une nouvelle fois ce qu’elle conserve elle-même. Si elle pense qu’il y a peut-être d’autres résultats, la page vous le signale. **Réessayer** lance une recherche plus approfondie, qui prend plus de temps.

Sous chaque tableau, vous voyez le nombre de messages consultés et la période concernée. Si la création s’interrompt alors qu’il reste des sections à remplir, les résultats déjà trouvés sont conservés et **Continuer** reprend le travail. Lorsque vous atteignez la limite de votre forfait IA, la création se met en pause puis reprend automatiquement. Vous pouvez toujours effectuer les modifications qui ne nécessitent aucune recherche.

Le champ sert uniquement à modifier la page. Pour obtenir des conseils ou demander une action, comme « envoyer cet e-mail tous les lundis », votre Machine propose **Ouvrir dans le chat**. Cela crée une nouvelle tâche préremplie avec votre phrase, qui ne fait rien tant que vous ne l’ajoutez pas.

## Pages créées par votre IA principale

Cette fonctionnalité est d’abord testée sur quelques Machines. Sur celles-ci, votre IA principale recherche étape par étape les informations nécessaires à la création d’une page : elle compte, additionne et compare vos données, et consulte vos messages si nécessaire. Elle peut répondre à une question en plusieurs parties, comme « tout sur Oak Joinery, avec ses tâches en cours et ses derniers e-mails ».

La création d’une page prend généralement environ une minute, et jusqu’à trois minutes pour une page volumineuse. Vous voyez ce qu’elle fait au-dessus du champ. Les premières lignes apparaissent dans la page au bout d’une dizaine de secondes. Vous pouvez quitter la page : vous recevrez une notification lorsqu’elle sera prête si vous ne la consultez pas.

Les chiffres sont calculés à partir de vos données, jamais saisis par l’IA. Si une semaine ou un mois n’est compté qu’en partie, ou si des messages manquent peut-être dans une liste, la page vous le signale. Ce qu’elle n’a pas trouvé apparaît en bas.

Indiquez dans le champ ce que vous souhaitez modifier : la page est recréée en tenant compte de votre demande. Le contenu précédent reste affiché jusqu’à ce que la nouvelle page soit prête. Il reste aussi si la modification échoue ou si vous touchez **Arrêter**. Vos propres mots restent en place, et une partie supprimée reste supprimée. **Annuler** rétablit la version précédente. Si la modification échoue, la page vous le signale et propose **Réessayer**.

Lorsque vous ouvrez une page datant de plus d’un jour, elle est recréée pendant que vous consultez la version précédente. Une page que vous avez modifiée manuellement n’est recréée que si vous le demandez.

Une page existante est mise à jour comme décrit ci-dessus, jusqu’à ce que vous choisissiez **La recréer** dans le menu **⋯** en haut. Elle est alors recréée à partir de votre demande initiale. Vos propres mots restent en place, et **Annuler** rétablit la version précédente.

Cette fonctionnalité est compatible avec un forfait ChatGPT et GPT-6.2 Sol. Avec une autre IA, les pages sont créées et modifiées comme décrit ci-dessus.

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

Les chiffres proviennent des services que vous avez connectés, comme Rankshift, Trakkr, Stripe ou Salesforce. Ils sont consultés chaque fois que vous ouvrez la page. Si un service n’a fourni que les mêmes derniers chiffres, le graphique s’arrête au dernier jour où les chiffres étaient différents et le précise.

La page s’ouvre immédiatement avec les derniers chiffres disponibles. Ils sont mis à jour dès que les plus récents sont consultés. Si cela prend longtemps ou échoue, la page reste affichée et indique la date de ses chiffres. Les tableaux sont créés à partir de vos messages, notes et réunions, en recherchant les mots utilisés et leur sens.

Chaque ligne provient de messages que votre Machine peut retrouver. Les chiffres absents de ces messages sont ignorés. Lorsque vous ouvrez une page, tout tableau datant de plus d’un jour est actualisé si ses messages ont changé. La création d’une page ne fait que lire : elle n’envoie, ne modifie et n’ouvre rien d’autre.

Touchez la ligne sous le nom de la page pour voir les sources et leur date de mise à jour. L’historique de votre navigateur n’est jamais utilisé.

Lorsqu’un objectif exécute des [expériences](experiments.md), une page peut aussi afficher les questions posées par votre service de visibilité dans les réponses des IA, en commençant par celles qui vous mentionnent le moins.

Si une page nécessite un service que vous n’avez pas connecté, elle vous indique lequel. Connectez-le depuis la page : celle-ci se remplit automatiquement une fois la première recherche terminée.
