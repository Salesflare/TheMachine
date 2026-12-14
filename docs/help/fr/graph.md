---
title: Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, automatiquement tenus à jour.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 00ee684c14d5ed2f
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme les affaires dans un CRM.

Vos modifications apparaissent tout de suite. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les détails recherchés apparaissent sous 30 minutes.

## Retour à votre point de départ

La page d’une personne comporte un seul lien de retour, sur ordinateur comme sur téléphone : **‹ Boîte de réception** si vous l’avez ouverte depuis une conversation de la boîte de réception, ou **‹ Personnes** pour revenir à la liste des personnes.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Précédent de votre navigateur fait la même chose. D’autres fiches du Graph peuvent aussi renvoyer à l’onglet depuis lequel vous les avez ouvertes, comme **‹ Tâches** ou **‹ Agenda**.

## Mis à jour aujourd’hui

Une discrète mention en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir qui et quoi a changé. Un nom ouvre sa page avec **Modifications récentes** affiché. Un petit point marque chaque ligne et tuile de tableau modifiée aujourd’hui. Seules les modifications effectuées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres. Personnes : proximité, dernier contact, organisation, propriétaire, tag et **A un projet ouvert**. Organisations : secteur, spécialité, taille, pays, dernier contact, propriétaire, tag et **A un projet ouvert**. Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

Les filtres sélectionnés s’affichent au-dessus de la liste, avec **Effacer**. Dans Projets, la liste et le tableau utilisent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Personnes et Organisations se trient par proximité, contact le plus récent ou le plus ancien, et par nom. Organisations peut aussi se trier par taille. Projets se trie par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Sous Champs, sur une personne, une organisation ou un projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée la conserve, **Annuler** ou Échap annule la modification, **Retirer** l’efface.

**Gérer les champs** (**Ajouter un champ** quand il n’y en a aucun) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** ajoute un tag, comme VIP ou partenaire. **×** le supprime. Les tags s’affichent dans les listes. Sur téléphone, ceux d’une personne s’affichent sur sa page. **Filtrer** permet de les retrouver.

## Anniversaire

L’anniversaire d’une personne s’affiche sous Contact, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), un import Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, et l’année si vous la connaissez. Son âge s’affiche alors aussi.

La valeur que vous indiquez est prioritaire sur toutes les sources et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Si aucun anniversaire n’est indiqué, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires lit le même anniversaire que celui affiché sur la page. Un anniversaire est personnel : il n’est jamais transmis à votre équipe, même si la fiche est partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri de Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine leur contenu à partir des en-têtes et des données, et vous pouvez modifier ses choix. Si votre modèle peut être exécuté, il les vérifie aussi et indique brièvement les cas où il n’est pas sûr. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les affiche avant et après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites web réduits à leur domaine, dates et valeurs quel que soit leur format ("€12k" correspond à 12000), plusieurs tags dans une cellule, étape écrite différemment et même ligne en double. Décochez un type ou une ligne pour ne pas y toucher.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne correspond à une fiche selon son adresse e-mail, ou, à défaut, son nom et son organisation. Une organisation correspond selon son site web ou son nom. Un projet correspond selon son nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, annule le dernier import tant que les fiches concernées n’ont pas été modifiées depuis. Si une correction ultérieure risquait d’être écrasée, un message vous en explique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans un Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez quelqu’un de votre Fleet Travail. **Propriétaire** dans Filtrer affiche uniquement les fiches dont vous êtes propriétaire. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé la fiche, une organisation (Personnes) ou un état (Projets). Ce que vous ajoutez dans cette vue vous appartient.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags. Leurs fiches s’affichent dans votre Machine. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Quand plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou touchez la liste **via** abrégée pour voir toutes les personnes qui l’ont partagé.
