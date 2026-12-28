---
title: Le Graph
area: graph
summary: Les personnes, organisations et projets de vos messages, toujours à jour automatiquement.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 20f15968a3d7574b
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme les affaires dans un CRM.

Vos propres modifications s’affichent immédiatement. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les informations recherchées apparaissent dans les 30 minutes.

## Revenir à la page précédente

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un seul lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, comme **Boîte de réception**, **Tâches** ou **Agenda**, ou à la liste correspondante, comme **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Retour de votre navigateur fait la même chose.

## Recherche

Le champ de recherche des pages Personnes, Organisations ou Projets parcourt tout votre Graph. Les résultats de la page s’affichent en premier, les autres sous **Ailleurs dans votre Graph**.

Vous pouvez aussi décrire la personne ou la chose recherchée dans votre langue : *des fondateurs de logiciels en Belgique à qui je n’ai pas parlé depuis l’été*. Si aucun résultat ne porte ce nom, appuyez sur Entrée ou sur **Filtrer les personnes par « … »** pour que votre Machine définisse les filtres. Ils s’affichent au-dessus de la liste comme n’importe quel filtre, pour que vous puissiez voir ce qu’elle a compris.

Si certains critères ne peuvent pas être filtrés, ou si rien dans votre Graph ne leur correspond, votre Machine vous l’indique en une ligne et applique les autres critères. Une nouvelle description remplace les filtres déjà définis. Dans **Équipe**, sans modèle, le champ sert uniquement à rechercher.

Votre modèle reçoit votre phrase et les valeurs des filtres que vous avez définis, comme vos secteurs, vos tags et vos tableaux. Il ne reçoit jamais les personnes, organisations ou projets de la liste.

## Mis à jour aujourd’hui

Une ligne discrète en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Appuyez dessus pour voir les personnes et les éléments modifiés. Un nom ouvre sa page avec **Modifications récentes** affiché. Un petit point marque chaque ligne et chaque tuile de tableau modifiée aujourd’hui. Seules les modifications effectuées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres.

- Personnes : poste, ce que cette personne est pour vous, organisation, secteur, pays, ville, proximité, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Organisations : secteur, spécialité, ce que cette organisation est pour vous, taille, pays, ville, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

Les champs **Poste**, **Ce que cette personne est pour vous** et **Ville** acceptent plusieurs mots séparés par des virgules, comme *fondateur, PDG*. Le secteur d’une personne est celui de son organisation, tout comme son pays et sa ville si les siens ne sont pas connus. Les champs **En contact depuis** et **Aucun contact depuis** acceptent une date.

Les filtres sélectionnés s’affichent au-dessus de la liste. Appuyez sur l’un d’eux pour le modifier, sur **×** pour le supprimer, ou sur **Effacer** pour tous les supprimer. Dans Projets, la liste et le tableau partagent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de classer la liste. Les personnes et les organisations peuvent être classées par proximité, date du dernier contact, du plus récent au plus ancien, ou par nom. Les organisations peuvent aussi être classées par taille. Les projets peuvent être classés par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Sous Champs, sur la page d’une personne, d’une organisation ou d’un projet, cliquez sur une valeur pour la modifier. **Enregistrer** ou Entrée valide la modification, **Annuler** ou Échap l’annule, et **Retirer** efface la valeur.

**Gérer les champs** (**Ajouter un champ** si aucun champ n’est présent) permet d’ajouter ou de supprimer des champs pour toutes les fiches de ce type. **Nouveau champ** permet d’ajouter un champ : texte, nombre, date ou choix dans une liste.

**+ Tag** permet d’ajouter un tag, comme VIP ou partenaire. Appuyez sur **×** pour le supprimer. Les tags s’affichent dans les listes. Sur téléphone, ceux d’une personne apparaissent sur sa page. **Filtrer** permet de les retrouver.

## Anniversaire

L’anniversaire d’une personne s’affiche sous Contact, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour les personnes proches), un import Facebook, vos notes ou vous-même. **Modifier** permet de l’ajouter ou de le corriger : indiquez le mois et le jour, et l’année si vous la connaissez. Son âge s’affiche alors aussi.

La date que vous avez saisie l’emporte sur toutes les autres sources et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Quand deux sources indiquent des jours différents, les deux dates peuvent s’afficher avec leur source. Appuyez sur la bonne date. Si aucune date n’est indiquée, **Ajouter l’anniversaire**, sous Champs, permet de l’ajouter. La routine Anniversaires utilise la même date que celle affichée sur la page. Un anniversaire est une information personnelle : il n’est jamais partagé avec votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri dans Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine leur contenu d’après les en-têtes et les données, et vous pouvez modifier chaque choix. Si votre modèle peut s’exécuter, il vérifie aussi les colonnes et indique brièvement ses doutes. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les affiche avant et après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites web réduits à leur domaine, dates et valeurs dans n’importe quel format (« €12k » devient 12000), plusieurs tags dans une cellule, étape écrite différemment et ligne en double. Décochez un type de correction ou une ligne pour la conserver telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est associée par son adresse e-mail (sinon par son nom et son organisation), une organisation par son site web ou son nom, et un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, permet de revenir sur le dernier import tant que ces fiches n’ont pas été modifiées depuis. Si une correction ultérieure risquait d’être écrasée, votre Machine vous explique pourquoi. Le fichier reste sur votre Machine.

## Propriétaire

Dans un Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez une personne de votre Fleet Travail. **Propriétaire**, dans Filtrer, n’affiche que vos fiches. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé l’élément, une organisation (Personnes) ou un état (Projets). Ce que vous y ajoutez vous appartient.

Les informations sur les clients sont partagées avec les Machines de vos collègues, avec leur propriétaire, leurs champs et leurs tags. Les informations de vos collègues s’affichent aussi sur votre Machine. Chaque conversation indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Lorsque plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou appuyez sur la liste **via** abrégée pour voir toutes les personnes qui l’ont partagé.
