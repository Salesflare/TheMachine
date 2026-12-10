---
title: Le Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, mis à jour automatiquement.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07715408eb296907
---
Votre Machine crée une vue d’ensemble des personnes avec qui vous échangez et de leurs activités, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs collaborateurs et leurs projets.
- [Projets](projects.md) : les activités en cours, présentées sur des tableaux avec des étapes, comme les ventes dans un CRM.

Vos propres modifications s’affichent immédiatement. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées s’affichent sous 30 minutes.

## Revenir à l’endroit où vous étiez

Sur un ordinateur, une page ouverte depuis un autre endroit, comme un nom dans une conversation de la boîte de réception, affiche **‹ Boîte de réception** (ou **‹ Tâches**, **‹ Agenda**) en haut à gauche. Ce bouton vous ramène au même endroit : au même filtre, à la conversation toujours ouverte et à la liste où vous en étiez. Les boutons Précédent de votre navigateur et de votre souris font la même chose.

Une page ouverte depuis le Graph affiche plutôt le chemin propre au Graph. Sur un téléphone, utilisez **‹ Personnes** ou le bouton Précédent de votre téléphone.

## Mis à jour aujourd’hui

Une ligne discrète en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir qui et ce qui a changé. Un nom ouvre la page correspondante avec **Modifications récentes** ouvert. Un petit point marque chaque ligne et chaque vignette de tableau modifiées aujourd’hui. Seules les modifications apportées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres. Pour les personnes : proximité, dernier contact, organisation, propriétaire, tag et **A un projet ouvert**. Pour les organisations : secteur d’activité, spécialité, taille, pays, dernier contact, propriétaire, tag et **A un projet ouvert**. Pour les projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

Les filtres sélectionnés s’affichent au-dessus de la liste, avec **Effacer**. Pour les projets, la liste et le tableau partagent le même filtre. Sur un téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Les personnes et les organisations sont triées par proximité, date du dernier contact (du plus récent au plus ancien) et nom. Les organisations peuvent aussi être triées par taille. Les projets sont triés par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Sous Champs, sur une fiche de personne, d’organisation ou de projet, cliquez sur une valeur pour la modifier. **Enregistrer** ou Entrée valide la modification, **Annuler** ou Échap l’abandonne, et **Retirer** efface la valeur.

**Gérer les champs** (**Ajouter un champ** lorsqu’il n’y en a aucun) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** permet d’ajouter un champ de texte, un nombre, une date ou un choix dans une liste.

**+ Tag** permet d’ajouter un tag, comme VIP ou partenaire. **×** permet de le retirer. Les tags s’affichent dans les listes (sur un téléphone, ceux d’une personne s’affichent sur sa page) et **Filtrer** permet de les retrouver.

## Anniversaire

L’anniversaire d’une personne s’affiche sous Coordonnées, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), une importation depuis Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, ainsi que l’année si vous la connaissez. Son âge s’affiche alors aussi.

La date que vous indiquez remplace toutes les autres sources et est conservée. **Retirer** la supprime. Un contact ou une importation ne la rétablira pas.

Si aucune date n’est indiquée, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires lit la même date que celle affichée sur la page. Un anniversaire est une information personnelle : il n’est jamais partagé avec votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri des personnes, des organisations ou des projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine à quoi elles correspondent à partir des en-têtes et de leur contenu. Vous pouvez modifier ces correspondances. Lorsque votre modèle peut être exécuté, il vérifie aussi les colonnes et indique brièvement les cas où il n’est pas sûr. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les affiche avant et après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites web réduits à leur domaine, dates et valeurs dans n’importe quel format (« €12k » correspond à 12000), plusieurs tags dans une cellule, nom d’étape écrit différemment et doublons. Décochez un type de correction ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est identifiée par son adresse e-mail (ou, à défaut, par son nom et son organisation), une organisation par son site web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète les fiches correspondantes. Une cellule vide ne change rien.

**Annuler** juste après l’importation, ou **Annuler le dernier import** sous le menu de tri, permet d’annuler la dernière importation tant que les fiches concernées n’ont pas changé depuis. Si cette annulation devait écraser une correction plus récente, un message vous en explique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. **Propriétaire** dans Filtrer affiche uniquement vos fiches. Chaque modification apparaît dans la chronologie.

## Équipe

**Équipe**, à côté de Mes éléments, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé l’élément, une organisation (Personnes) ou un état (Projets). Les éléments que vous ajoutez ici vous appartiennent.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags. Les éléments de vos collègues s’affichent aussi dans votre Machine. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).
