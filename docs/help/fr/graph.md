---
title: Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, toujours à jour automatiquement.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: a77335451c4a0391
---
Votre Machine crée une vue d’ensemble des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, de vos réunions et de vos décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous échangez, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme les affaires dans un CRM.

Vos propres modifications s’affichent immédiatement. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées apparaissent dans les 30 minutes.

## Revenir à l’endroit où vous étiez

La page d’une personne comporte un lien de retour, sur ordinateur comme sur téléphone : **‹ Boîte de réception** si vous l’avez ouverte depuis une conversation de la boîte de réception, ou **‹ Personnes** pour revenir à la liste des personnes.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Retour de votre navigateur fait la même chose. D’autres fiches de Graph peuvent aussi renvoyer à l’onglet depuis lequel vous les avez ouvertes, par exemple **‹ Tâches** ou **‹ Agenda**.

## Mise à jour du jour

Une ligne discrète en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir qui et quoi a changé. Un nom ouvre sa page avec **Modifications récentes** affiché. Un petit point marque chaque ligne et chaque vignette du tableau modifiée aujourd’hui. Le décompte porte uniquement sur les modifications faites par votre Machine depuis minuit.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres. Personnes : proximité, dernier contact, organisation, propriétaire, tag et **A un projet ouvert**. Organisations : secteur, spécialité, taille, pays, dernier contact, propriétaire, tag et **A un projet ouvert**. Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

Les filtres sélectionnés s’affichent au-dessus de la liste, avec **Effacer**. Dans Projets, la liste et le tableau utilisent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Personnes et Organisations peuvent être triées par proximité, par contact le plus récent ou le plus ancien, et par nom. Organisations peut aussi être triée par taille. Projets peut être trié par activité récente, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert dans un fichier de tableur.

## Champs et tags

Sous Champs sur la page d’une personne, d’une organisation ou d’un projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée pour la garder, **Annuler** ou Échap pour quitter sans l’enregistrer, **Retirer** pour l’effacer.

**Gérer les champs** (**Ajouter un champ** quand il n’y en a aucun) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** permet d’ajouter un tag, par exemple VIP ou partenaire. **×** permet de le retirer. Les tags s’affichent dans les listes (sur téléphone, ceux d’une personne apparaissent sur sa page) et **Filtrer** permet de les retrouver.

## Anniversaire

L’anniversaire d’une personne apparaît sous Coordonnées, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour les personnes proches), un import Facebook, vos notes ou vous. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, et l’année si vous la connaissez (son âge s’affichera alors aussi).

La valeur que vous saisissez prime sur toutes les sources et reste enregistrée. **Retirer** la supprime. Elle ne sera pas rétablie par un contact ou un import.

Si aucun anniversaire n’est renseigné, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires lit le même anniversaire que celui affiché sur la page. Un anniversaire est personnel : il n’est jamais partagé avec votre équipe, même sur une fiche partagée.

## Importer un tableur

**Importer un CSV…**, sous le menu de tri de Personnes, Organisations ou Projets, permet d’ajouter un tableur enregistré au format CSV.

1. Vérifiez les colonnes. Votre Machine devine leur contenu à partir des en-têtes et des données, et vous pouvez corriger ses choix. Lorsque votre modèle peut s’exécuter, il vérifie aussi les colonnes et donne une courte explication en cas d’incertitude. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les présente avant et après modification : espaces superflus, noms en majuscules, numéros de téléphone au format international, erreurs dans les adresses e-mail (gmial.com), sites Web réduits à leur domaine, dates et valeurs dans n’importe quel format (« 12 k€ » correspond à 12000), plusieurs tags dans une cellule, étape écrite différemment et doublons. Décochez un type de correction ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est reconnue par son adresse e-mail (sinon par son nom et son organisation), une organisation par son site Web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, permet d’annuler le dernier import tant que les fiches concernées n’ont pas changé depuis. Si cela écraserait une correction ultérieure, un message vous en explique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire** sous Avec vous, sur sa page. Il s’agit de vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. **Propriétaire** dans Filtrer affiche uniquement les fiches dont vous êtes propriétaire. Chaque modification apparaît dans la chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé la fiche, une organisation (Personnes) ou un état (Projets). Ce que vous ajoutez ici vous appartient.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags, et leurs fiches apparaissent dans les vôtres. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).
