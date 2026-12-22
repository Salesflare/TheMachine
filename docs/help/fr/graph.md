---
title: Graph
area: graph
summary: Les personnes, les organisations et les projets de vos messages, mis à jour automatiquement.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 80625f5749ca55d8
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme des affaires dans un CRM.

Vos propres modifications s’affichent immédiatement. Les nouvelles personnes, les nouveaux messages dans leur chronologie et les détails trouvés apparaissent dans les 30 minutes.

## Revenir à l’endroit où vous étiez

La page d’une personne comporte un seul lien de retour, sur ordinateur comme sur téléphone : **‹ Boîte de réception** si vous l’avez ouverte depuis une conversation de la boîte de réception, ou **‹ Personnes** pour revenir à la liste des personnes.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Retour de votre navigateur fait la même chose. Une organisation, un projet ou une promesse renvoie à l’onglet depuis lequel vous l’avez ouvert, par exemple **‹ Tâches** ou **‹ Agenda**, ou à sa liste si aucun onglet ne correspond.

## Recherche

Le champ de recherche dans Personnes, Organisations ou Projets parcourt tout votre Graph. Les résultats de la page s’affichent en premier, puis les autres sous **Ailleurs dans votre Graph**.

## Mis à jour aujourd’hui

Une discrète ligne en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, par exemple **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir qui et ce qui a changé. Un nom ouvre la page correspondante avec **Modifications récentes** ouvert. Un petit point marque chaque ligne et chaque tuile de tableau modifiée aujourd’hui. Seules les modifications faites par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres. Personnes : proximité, dernier contact, organisation, propriétaire, tag et **A un projet ouvert**. Organisations : secteur, spécialité, taille, pays, dernier contact, propriétaire, tag et **A un projet ouvert**. Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

Les filtres sélectionnés s’affichent au-dessus de la liste, avec **Effacer**. Dans Projets, la liste et le tableau partagent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de trier la liste. Personnes et Organisations peuvent être triées par proximité, date du dernier contact, du plus récent au plus ancien, ou par nom. Organisations peut aussi être triée par taille. Projets peut être trié par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert dans un tableur.

## Champs et tags

Sous Champs, dans une fiche de personne, d’organisation ou de projet, cliquez sur une valeur pour la modifier : **Enregistrer** ou Entrée pour la conserver, **Annuler** ou Échap pour quitter sans l’enregistrer, **Retirer** pour la supprimer.

**Gérer les champs** (**Ajouter un champ** si la liste est vide) permet d’ajouter ou de retirer des champs pour toutes les fiches de ce type. **Nouveau champ** permet d’ajouter un champ : texte, nombre, date ou choix dans une liste.

**+ Tag** permet d’ajouter un tag, comme VIP ou partenaire. **×** permet de le retirer. Les tags s’affichent dans les listes (sur téléphone, ceux d’une personne s’affichent sur sa page) et **Filtrer** permet de les retrouver.

## Anniversaire

L’anniversaire d’une personne s’affiche sous Coordonnées, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), une importation Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : le mois et le jour, et l’année si vous la connaissez (son âge s’affiche alors aussi).

La valeur que vous indiquez est prioritaire sur toutes les sources et est conservée. **Retirer** la supprime ; un contact ou une importation ne la rétablit pas.

Si aucun anniversaire n’est renseigné, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires lit le même anniversaire que celui affiché sur la page. Un anniversaire est personnel : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer un tableur

**Importer un CSV…**, sous le menu de tri dans Personnes, Organisations ou Projets, permet d’ajouter un tableur enregistré au format CSV.

1. Vérifiez les colonnes. Votre Machine devine à quoi elles correspondent à partir de leurs en-têtes et de leur contenu ; vous pouvez modifier ses choix. Lorsque votre modèle peut s’exécuter, il les vérifie aussi et indique brièvement les cas dont il n’est pas sûr. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les présente avant et après : espaces en trop, noms en majuscules, numéros de téléphone au format international, fautes de frappe dans les adresses e-mail (gmial.com), sites web réduits à leur nom de domaine, dates et valeurs dans n’importe quel format (« €12k » devient 12000), plusieurs tags dans une cellule, étape écrite différemment et doublons. Décochez un type ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche déjà présente dans votre Graph ou est ignorée, avec une explication. Une personne est rapprochée par son adresse e-mail (sinon par son nom et son organisation), une organisation par son site web ou son nom, un projet par son nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne change rien.

**Annuler** juste après l’importation, ou **Annuler le dernier import** sous le menu de tri, permet d’annuler la dernière importation tant que ces fiches n’ont pas été modifiées depuis. Si cela risque d’écraser une correction apportée plus tard, l’application en indique la raison. Le fichier reste sur votre Machine.

## Propriétaire

Dans un Fleet Travail, chaque personne, organisation et projet a un propriétaire : **Propriétaire**, sous Avec vous sur sa page. C’est vous, sauf si vous choisissez une personne de votre Fleet Travail. **Propriétaire** dans Filtrer n’affiche que vos fiches. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé la fiche, une organisation (Personnes) ou son état (Projets). Ce que vous ajoutez ici vous appartient.

Les échanges avec les clients sont partagés avec les Machines de vos collègues, avec leur propriétaire, leurs champs et leurs tags. Les leurs s’affichent aussi dans la vôtre. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Si plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou touchez la liste **via** abrégée pour voir toutes les personnes qui l’ont partagé.
