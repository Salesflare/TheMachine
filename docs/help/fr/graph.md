---
title: Le Graph
area: graph
summary: Les personnes, organisations et projets de vos messages, tenus à jour automatiquement.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: d6cc83122e111b92
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Vous n’avez rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme des ventes dans un CRM.

Vos propres modifications s’affichent aussitôt. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées apparaissent dans les 30 minutes.

## Revenir à la page précédente

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un seul lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, comme **Boîte de réception**, **Tâches** ou **Agenda**, ou à la liste correspondante, comme **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Précédent de votre navigateur fait la même chose.

## Rechercher

Le champ de recherche dans Personnes, Organisations ou Projets parcourt tout votre Graph. Les résultats de la page s’affichent en premier, puis les autres sous **Ailleurs dans votre Graph**.

Vous pouvez aussi décrire la personne ou la chose recherchée dans vos propres mots : *des fondateurs de logiciels en Belgique à qui je n’ai pas parlé depuis l’été*. Si aucun résultat ne porte ce nom, appuyez sur Entrée ou sur **Filtrer les personnes par « … »**. Votre Machine définit les filtres à votre place. Ils s’affichent au-dessus de la liste, comme les autres filtres, pour que vous puissiez voir ce qu’elle a compris.

Si un critère ne peut pas être utilisé comme filtre, ou si aucun élément de votre Graph ne correspond, votre Machine vous l’indique en une ligne et applique les autres critères. Une nouvelle description remplace les filtres précédents. Dans **Équipe**, et sans modèle, le champ sert uniquement à rechercher.

Votre modèle reçoit votre phrase et les valeurs des filtres que vous avez définis, comme vos secteurs d’activité, vos tags et vos tableaux. Il ne reçoit jamais les personnes, organisations ou projets de la liste.

## Mis à jour aujourd’hui

Une ligne discrète en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, comme **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir les éléments modifiés et les changements. Un nom ouvre la page correspondante, avec **Modifications récentes** affiché. Un petit point marque chaque ligne et chaque tuile de tableau modifiée aujourd’hui. Seules les modifications effectuées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres.

- Personnes : poste, ce que la personne représente pour vous, organisation, secteur d’activité, pays, ville, proximité, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Organisations : secteur d’activité, spécialité, ce que l’organisation représente pour vous, taille, pays, ville, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

**Poste**, **Ce que cette personne est pour vous** et **Ville** acceptent plusieurs mots séparés par des virgules, comme *fondateur, PDG*. Le secteur d’activité d’une personne est celui de son organisation, tout comme son pays et sa ville si les siens ne sont pas connus. **En contact depuis** et **Aucun contact depuis** acceptent une date.

Les filtres choisis s’affichent au-dessus de la liste. Touchez-en un pour le modifier, **×** pour le retirer, ou **Effacer** pour tous les supprimer. Dans Projets, la liste et le tableau partagent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Personnes et Organisations peuvent être triées par proximité, date du dernier contact, du plus récent au plus ancien ou par nom. Organisations peut aussi être triée par taille. Projets peut être trié par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Dans la section Champs d’une personne, d’une organisation ou d’un projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée pour la valider, **Annuler** ou Échap pour abandonner, **Retirer** pour l’effacer.

**Gérer les champs** (**Ajouter un champ** si aucun champ n’existe) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** ajoute un tag, comme VIP ou partenaire. **×** le retire. Les tags s’affichent dans les listes. Sur téléphone, ceux d’une personne s’affichent sur sa page. Vous pouvez les rechercher avec **Filtrer**.

## Anniversaire

L’anniversaire d’une personne s’affiche sous Contact, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), un import Facebook, vos notes ou vous-même. **Modifier** permet de l’ajouter ou de le corriger : indiquez le mois et le jour, ainsi que l’année si vous la connaissez. L’âge de la personne s’affiche alors aussi.

La date que vous saisissez est prioritaire sur toutes les sources et est conservée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Si aucun anniversaire n’est enregistré, **Ajouter l’anniversaire** dans Champs permet de l’ajouter. La routine Anniversaires lit la même date que celle affichée sur la page. Un anniversaire est une information personnelle : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri de Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine à quoi elles correspondent d’après leurs en-têtes et leur contenu. Vous pouvez modifier chaque correspondance. Si votre modèle peut s’exécuter, il les vérifie aussi et indique brièvement ses doutes. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les affiche avant et après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites web réduits à leur nom de domaine, dates et valeurs dans n’importe quel format (« €12k » devient 12000), plusieurs tags dans une même cellule, étape écrite différemment et doublons de lignes. Décochez un type de correction ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà dans votre Graph ou est ignorée, avec une explication. Une personne correspond à une fiche par son adresse e-mail (ou, à défaut, par son nom et son organisation), une organisation par son site web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète les fiches correspondantes. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, annule le dernier import si les fiches n’ont pas été modifiées depuis. Si cela écrasait une correction plus récente, un message vous en indique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. C’est vous, sauf si vous choisissez une personne de votre Fleet Travail. **Propriétaire** dans Filtrer n’affiche que vos fiches. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé la fiche, une organisation (Personnes) ou un état (Projets). Les éléments que vous ajoutez ici vous appartiennent.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags. Les éléments de vos collègues s’affichent aussi dans votre Machine. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Quand plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou touchez la liste **via** raccourcie pour voir qui l’a partagé.
