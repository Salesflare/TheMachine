---
title: Le Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, tenus à jour automatiquement.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 9477221e7cf2bbb4
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, sur des tableaux avec des étapes, comme les affaires dans un CRM.

Vos propres modifications s’affichent aussitôt. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les détails recherchés apparaissent sous 30 minutes.

## Revenir où vous étiez

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un seul lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, par exemple **Boîte de réception**, **Tâches** ou **Agenda**, ou à la liste correspondante, comme **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la conversation ouverte et au même endroit dans la liste. Le bouton Retour de votre navigateur fait la même chose.

## Rechercher

Le champ de recherche des pages Personnes, Organisations et Projets parcourt tout votre Graph. Les résultats de la page s’affichent d’abord, puis les autres sous **Ailleurs dans votre Graph**.

Vous pouvez aussi décrire la personne ou la chose que vous cherchez, dans vos propres mots : *des fondateurs de logiciels en Belgique à qui je n’ai pas parlé depuis l’été*. Si aucun résultat ne porte ce nom, appuyez sur Entrée ou sur **Filtrer les personnes par « … »**, et votre Machine définit les filtres à votre place. Ils s’affichent au-dessus de la liste comme n’importe quel filtre, pour que vous puissiez voir ce qu’elle a compris.

Si certains critères ne peuvent pas être filtrés, ou si aucun élément de votre Graph ne correspond, un message vous l’indique sur une ligne, et les autres critères sont appliqués. Une nouvelle description remplace les filtres déjà définis. Dans **Équipe**, et sans modèle, le champ sert uniquement à rechercher.

Votre modèle reçoit votre phrase et les valeurs de filtre que vous avez, comme vos secteurs, vos tags et vos tableaux. Il ne reçoit jamais les personnes, les organisations ni les projets de la liste.

## Mis à jour aujourd’hui

Une discrète ligne en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir les personnes et les éléments modifiés. Un nom ouvre sa page avec **Modifications récentes** affiché. Un petit point marque chaque ligne et chaque vignette de tableau modifiée aujourd’hui. Le décompte inclut uniquement les modifications apportées par votre Machine depuis minuit.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres.

- Personnes : poste, ce que cette personne est pour vous, organisation, secteur, pays, ville, proximité, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Organisations : secteur, spécialité, ce que cette organisation est pour vous, taille, pays, ville, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

**Poste**, **Ce que cette personne est pour vous** et **Ville** acceptent plusieurs termes séparés par des virgules, comme *fondateur, PDG*. Le secteur d’une personne est celui de son organisation. C’est aussi le cas de son pays et de sa ville si les siens sont inconnus. **En contact depuis** et **Aucun contact depuis** acceptent une date.

Les filtres sélectionnés s’affichent au-dessus de la liste. Touchez-en un pour le modifier, **×** pour le retirer, ou **Effacer** pour tous les supprimer. Dans Projets, la liste et le tableau utilisent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Les Personnes et les Organisations peuvent être triées par proximité, date du dernier contact, du plus récent au plus ancien, et par nom. Les Organisations peuvent aussi être triées par taille. Les Projets peuvent être triés par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Sous Champs, sur la page d’une personne, d’une organisation ou d’un projet, cliquez sur une valeur pour la modifier. **Enregistrer** ou Entrée valide la modification. **Annuler** ou Échap l’abandonne. **Retirer** vide le champ.

**Gérer les champs** (**Ajouter un champ** si aucun champ n’est présent) permet d’ajouter ou de retirer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** ajoute un tag, comme VIP ou partenaire. **×** le retire. Les tags apparaissent dans les listes (sur téléphone, ceux d’une personne apparaissent sur sa page) et **Filtrer** permet de les rechercher.

## Anniversaire

L’anniversaire d’une personne apparaît sous Coordonnées, avec sa provenance : ses contacts Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), un import Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, ainsi que l’année si vous la connaissez. Son âge s’affiche alors également.

La valeur que vous saisissez remplace toutes les autres et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Si aucun anniversaire n’est indiqué, **Ajouter l’anniversaire**, sous Champs, permet de l’ajouter. La routine Anniversaires lit le même anniversaire que celui affiché sur la page. Un anniversaire est personnel : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri des pages Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine leur contenu à partir des en-têtes et des données qu’elles contiennent. Vous pouvez modifier chaque correspondance. Lorsque votre modèle peut être utilisé, il vérifie aussi les colonnes et donne une courte explication en cas d’incertitude. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les présente sous forme d’avant et d’après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes de frappe dans les adresses e-mail (gmial.com), sites Web réduits à leur domaine, dates et valeurs quel que soit leur format (« €12k » devient 12000), plusieurs tags dans une même cellule, étape écrite différemment et ligne en double. Décochez un type de correction ou une ligne pour ne pas l’appliquer.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne correspond à une fiche selon son adresse e-mail (ou, à défaut, son nom et son organisation), une organisation selon son site Web ou son nom, et un projet selon son nom.
4. **Importer** ajoute les nouvelles fiches et complète les fiches correspondantes. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, permet d’annuler le dernier import tant que les fiches concernées n’ont pas été modifiées depuis. Si cela risque d’écraser une correction ultérieure, un message vous en explique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans un Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. **Propriétaire** dans Filtrer permet d’afficher uniquement les fiches dont vous êtes propriétaire. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de Personnel, affiche les éléments partagés par vos collègues, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de limiter les résultats selon la personne qui a partagé l’élément, une organisation (Personnes) ou un état (Projets). Les éléments que vous ajoutez ici vous appartiennent.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags. Les éléments partagés par vos collègues apparaissent dans votre Machine. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés aux vôtres. Quand plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Pointez ou touchez une liste **via** raccourcie pour voir toutes les personnes qui l’ont partagé.
