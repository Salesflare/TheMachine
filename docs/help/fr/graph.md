---
title: The Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, mis à jour automatiquement.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 7ff4a3b1ce8b34b2
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme les opportunités dans un CRM.

Vos propres modifications s’affichent immédiatement. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées apparaissent dans les 30 minutes.

## Revenir à la page précédente

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un seul lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, comme **Boîte de réception**, **Tâches** ou **Agenda**, ou à la liste correspondante, comme **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Précédent de votre navigateur fait la même chose.

## Recherche

Le champ de recherche dans Personnes, Organisations ou Projets explore tout votre Graph. Les résultats de la page s’affichent d’abord, puis les autres sous **Ailleurs dans votre Graph**.

Vous pouvez aussi décrire qui ou ce que vous cherchez, dans vos propres mots : *fondateurs de logiciels en Belgique à qui je n’ai pas parlé depuis l’été*. Si aucun résultat ne porte ce nom, appuyez sur Entrée ou sur **Filtrer les personnes par « … »**. Votre Machine configure alors les filtres pour vous. Ils s’affichent au-dessus de la liste, comme les autres filtres, pour que vous voyiez ce qu’elle a compris.

Si un critère ne peut pas être utilisé comme filtre, ou si rien dans votre Graph ne correspond, votre Machine vous le signale en une ligne et applique le reste. Une nouvelle description remplace les filtres déjà définis. Dans **Équipe**, et sans modèle, le champ sert uniquement à rechercher.

Votre modèle reçoit votre phrase et les valeurs de filtre que vous utilisez, comme vos secteurs, vos tags et vos tableaux. Il ne reçoit jamais les personnes, les organisations ni les projets de la liste.

## Mis à jour aujourd’hui

Une discrète ligne en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir les changements et les personnes concernées. Un nom ouvre la page correspondante, avec **Modifications récentes** ouvert. Un petit point marque chaque ligne et chaque vignette de tableau modifiée aujourd’hui. Seules les modifications apportées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres.

- Personnes : poste, ce que cette personne est pour vous, organisation, secteur, pays, ville, proximité, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Organisations : secteur, spécialité, ce que cette organisation est pour vous, taille, pays, ville, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

**Poste**, **Ce que cette personne est pour vous** et **Ville** acceptent plusieurs termes séparés par des virgules, comme *fondateur, PDG*. Le secteur d’une personne est celui de son organisation, tout comme son pays et sa ville si ces informations ne sont pas connues pour la personne elle-même. **En contact depuis** et **Aucun contact depuis** acceptent une date.

Les filtres sélectionnés s’affichent au-dessus de la liste. Touchez-en un pour le modifier, **×** pour le retirer ou **Effacer** pour tous les supprimer. Dans Projets, la liste et le tableau utilisent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de classer la liste. Les personnes et les organisations peuvent être triées par proximité, par contact le plus récent ou le plus ancien, et par nom. Les organisations peuvent aussi être triées par taille. Les projets peuvent être triés par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Dans la section Champs d’une personne, d’une organisation ou d’un projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée pour la garder, **Annuler** ou Échap pour quitter sans enregistrer, **Retirer** pour la supprimer.

**Gérer les champs** (**Ajouter un champ** lorsqu’il n’y en a aucun) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** permet d’ajouter un tag, comme VIP ou partenaire. **×** permet de le retirer. Les tags apparaissent dans les listes (sur téléphone, ceux d’une personne s’affichent sur sa page) et **Filtrer** permet de les rechercher.

## Anniversaire

L’anniversaire d’une personne s’affiche dans la section Contact, avec sa provenance : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour les contacts proches), un import Facebook, vos notes ou vous-même. **Modifier** permet de l’ajouter ou de le corriger : indiquez le mois et le jour, ainsi que l’année si vous la connaissez. L’âge de la personne s’affiche alors également.

La valeur que vous saisissez est prioritaire sur toutes les autres sources et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Si aucun anniversaire n’est renseigné, **Ajouter l’anniversaire** dans Champs permet de l’ajouter. La routine Anniversaires lit le même anniversaire que celui affiché sur la page. Un anniversaire est une information personnelle : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri de Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine leur contenu à partir des en-têtes et des valeurs, et vous pouvez modifier ses choix. Si votre modèle est disponible, il les vérifie aussi et indique brièvement les cas où il n’est pas sûr. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les présente sous forme d’avant et d’après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes de frappe dans les e-mails (gmial.com), sites web réduits à leur domaine, dates et valeurs dans n’importe quel format (« €12k » devient 12000), plusieurs tags dans une même cellule, étape écrite différemment et lignes en double. Décochez un type de correction ou une ligne pour ne pas l’appliquer.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est reconnue par son e-mail (ou, à défaut, par son nom et son organisation), une organisation par son site web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète les fiches correspondantes. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, permet de revenir sur le dernier import tant que les fiches concernées n’ont pas changé depuis. Si cela risque d’écraser une correction ultérieure, votre Machine vous en indique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. **Propriétaire** dans Filtrer affiche uniquement les fiches dont vous êtes propriétaire. Chaque modification apparaît dans la chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé la fiche, une organisation (Personnes) ou l’état (Projets). Ce que vous ajoutez ici reste à vous.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags, et leurs fiches s’affichent dans votre Machine. Chaque fil de discussion indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Quand plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou touchez une liste **via** raccourcie pour voir toutes les personnes qui l’ont partagée.
