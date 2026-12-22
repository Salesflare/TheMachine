---
title: Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, mis à jour automatiquement.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 4a4a2a634b015461
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, de vos réunions et de vos décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme les affaires dans un CRM.

Vos propres modifications s’affichent immédiatement. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées apparaissent sous 30 minutes.

## Retour là où vous étiez

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un seul lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, par exemple **Boîte de réception**, **Tâches** ou **Agenda**, ou à sa liste, par exemple **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Retour de votre navigateur fait la même chose.

## Recherche

Le champ de recherche dans Personnes, Organisations ou Projets parcourt tout votre Graph. Les résultats de la page s’affichent en premier, puis les autres sous **Ailleurs dans votre Graph**.

Vous pouvez aussi décrire la personne ou la chose que vous cherchez, dans vos propres mots : *fondateurs de logiciels en Belgique à qui je n’ai pas parlé depuis l’été*. Si aucun résultat ne porte ce nom, appuyez sur Entrée ou sur **Filtrer les personnes par « … »**. Votre Machine configure les filtres pour vous. Ils s’affichent au-dessus de la liste comme les autres filtres, pour que vous voyiez ce qu’elle a compris.

Si un critère ne peut pas être filtré, ou si rien dans votre Graph ne correspond, votre Machine l’indique sur une ligne et applique le reste des critères. Une nouvelle description remplace les filtres précédents. Dans **Équipe**, et sans modèle, le champ sert uniquement à rechercher.

Votre modèle reçoit votre phrase et les valeurs de filtre que vous avez choisies, comme vos secteurs d’activité, vos tags et vos tableaux. Il ne reçoit jamais les personnes, les organisations ou les projets de la liste.

## Mis à jour aujourd’hui

Une discrète ligne en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Appuyez dessus pour voir qui et quoi a changé. Un nom ouvre sa page, avec **Modifications récentes** ouvert. Un petit point marque chaque ligne et chaque vignette de tableau modifiée aujourd’hui. Seules les modifications effectuées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres.

- Personnes : poste, ce que cette personne est pour vous, organisation, secteur d’activité, pays, ville, proximité, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Organisations : secteur d’activité, spécialité, ce que cette personne est pour vous, taille, pays, ville, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

**Poste**, **Ce que cette personne est pour vous** et **Ville** acceptent plusieurs mots séparés par des virgules, par exemple *fondateur, PDG*. Le secteur d’activité d’une personne est celui de son organisation, tout comme son pays et sa ville si les siens sont inconnus. **En contact depuis** et **Aucun contact depuis** acceptent une date.

Les filtres sélectionnés s’affichent au-dessus de la liste. Appuyez sur l’un d’eux pour le modifier, sur **×** pour le retirer ou sur **Effacer** pour tous les supprimer. Dans Projets, la liste et le tableau utilisent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de classer la liste. Personnes et Organisations peuvent être triées par proximité, date du dernier contact, de la plus récente à la plus ancienne, ou par nom. Organisations peut aussi être trié par taille. Projets peut être trié par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Sous Champs, sur une personne, une organisation ou un projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée pour la valider, **Annuler** ou Échap pour l’annuler, **Retirer** pour la supprimer.

**Gérer les champs** (**Ajouter un champ** si aucun champ n’est présent) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** ajoute un tag, comme VIP ou partenaire. **×** le retire. Les tags s’affichent dans les listes. Sur téléphone, ceux d’une personne s’affichent sur sa page. **Filtrer** permet de les trouver.

## Anniversaire

L’anniversaire d’une personne s’affiche sous Contact, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), un import Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, puis l’année si vous la connaissez. L’âge de la personne s’affiche alors aussi.

La date que vous indiquez prend le dessus sur toutes les sources et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablit pas.

Si aucune date n’est indiquée, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires lit la même date que celle affichée sur la page. Un anniversaire est personnel : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri de Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine à quoi elles correspondent à partir de leurs en-têtes et de leur contenu. Vous pouvez modifier ses choix. Lorsque votre modèle peut être utilisé, il vérifie aussi les colonnes et indique brièvement les cas où il n’est pas sûr. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les présente avant et après : espaces en trop, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites web réduits à leur domaine, dates et valeurs dans n’importe quel format (« 12k € » devient 12000), plusieurs tags dans une cellule, étape écrite différemment et même ligne présente deux fois. Décochez un type de correction ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est reconnue par son adresse e-mail (ou, à défaut, par son nom et son organisation), une organisation par son site web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, permet d’annuler le dernier import tant que les fiches concernées n’ont pas été modifiées depuis. Si cela risque d’écraser une correction ultérieure, un message vous en indique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. C’est vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. **Propriétaire** dans Filtrer n’affiche que vos fiches. Chaque modification apparaît dans la chronologie correspondante.

## Équipe

**Équipe**, à côté de Personnel, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste par personne ayant partagé la fiche, par organisation (Personnes) ou par état (Projets). Tout ce que vous ajoutez ici vous appartient.

Les échanges avec les clients sont partagés avec les Machines de vos collègues, avec leur propriétaire, leurs champs et leurs tags, et les leurs apparaissent dans la vôtre. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés aux vôtres. Si plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou appuyez sur la liste **via** abrégée pour voir toutes les personnes qui l’ont partagé.
