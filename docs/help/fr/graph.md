---
title: Le Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, toujours à jour automatiquement.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07c7a3fd396c86a1
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Vous n’avez rien à configurer, et tout reste sur votre Machine.

- [Contacts](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs équipes et leurs projets.
- [Projets](projects.md) : ce qui se passe, sur des tableaux avec des étapes, comme les affaires dans un CRM.

Vos propres modifications apparaissent aussitôt. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées apparaissent dans les 30 minutes.

## Revenir à la page précédente

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, par exemple **Boîte de réception**, **Tâches** ou **Agenda**, ou à la liste correspondante, par exemple **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Précédent de votre navigateur fait la même chose.

## Rechercher

Le champ de recherche des sections Personnes, Organisations et Projets parcourt tout votre Graph. Les résultats de la page s’affichent d’abord, puis les autres sous **Ailleurs dans votre Graph**.

## Mis à jour aujourd’hui

Une ligne discrète en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Appuyez dessus pour voir qui et quoi a changé. Un nom ouvre sa page avec **Modifications récentes** affiché. Un petit point marque chaque ligne et chaque vignette de tableau modifiées aujourd’hui. Seules les modifications effectuées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres. Personnes : proximité, dernier contact, organisation, propriétaire, tag et **A un projet ouvert**. Organisations : secteur, spécialité, taille, pays, dernier contact, propriétaire, tag et **A un projet ouvert**. Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

Les filtres sélectionnés s’affichent au-dessus de la liste, avec **Effacer**. Pour les projets, la liste et le tableau partagent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Les personnes et les organisations peuvent être triées par proximité, par contact le plus récent ou le plus ancien, ou par nom. Les organisations peuvent aussi être triées par taille. Les projets peuvent être triés par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Dans la section Champs d’une personne, d’une organisation ou d’un projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée pour la conserver, **Annuler** ou Échap pour quitter sans la modifier, **Retirer** pour la supprimer.

**Gérer les champs** (**Ajouter un champ** si la liste est vide) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** permet d’ajouter un champ : texte, nombre, date ou choix dans une liste.

**+ Tag** permet d’ajouter un tag, comme VIP ou partenaire. **×** permet de le retirer. Les tags apparaissent dans les listes. Sur téléphone, les tags d’une personne apparaissent sur sa page. **Filtrer** permet de les rechercher.

## Anniversaire

L’anniversaire d’une personne apparaît sous Contact, avec sa provenance : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour les contacts proches), un import Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, et l’année si vous la connaissez. Son âge s’affiche alors aussi.

La date que vous indiquez est prioritaire sur toutes les autres sources et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Si aucun anniversaire n’est indiqué, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires utilise la même date que celle affichée sur la page. Un anniversaire est une information personnelle : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri des sections Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine à quoi elles correspondent en fonction de leurs en-têtes et de leur contenu. Vous pouvez modifier ces correspondances. Quand votre modèle peut être exécuté, il vérifie aussi les colonnes et indique brièvement les cas où il n’est pas sûr. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les affiche sous forme d’avant et d’après : espaces en trop, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites Web sous forme de nom de domaine, dates et valeurs dans n’importe quel format (« €12k » correspond à 12000), plusieurs tags dans une même cellule, étape écrite différemment et ligne en double. Décochez un type de correction ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est reconnue par son adresse e-mail, ou par son nom et son organisation si elle n’en a pas. Une organisation est reconnue par son site Web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne modifie rien.

**Annuler**, juste après l’import, ou **Annuler le dernier import**, sous le menu de tri, annule le dernier import si les fiches n’ont pas été modifiées depuis. Si cela risque d’écraser une correction ultérieure, un message vous en indique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. Le filtre **Propriétaire** affiche uniquement les fiches dont vous êtes propriétaire. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste en fonction de la personne qui a partagé la fiche, d’une organisation (Personnes) ou de l’état d’un projet (Projets). Les éléments que vous ajoutez ici vous appartiennent.

Les informations sur vos clients sont partagées avec les Machines de vos collègues, avec leur propriétaire, leurs champs et leurs tags. Les informations de vos collègues apparaissent aussi sur votre Machine. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Quand plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou touchez la liste **via** raccourcie pour voir toutes les personnes qui l’ont partagé.
