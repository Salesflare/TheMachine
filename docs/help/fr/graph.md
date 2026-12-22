---
title: Le Graph
area: graph
summary: Les personnes, les organisations et les projets dans vos messages, toujours à jour.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: bb3d6a1e45eff3a8
---
Votre Machine crée une carte des personnes avec qui vous échangez et de ce qui se passe, à partir de vos messages, réunions et décisions. Rien à configurer, et tout reste sur votre Machine.

- [Personnes](people.md) : toutes les personnes avec qui vous êtes en contact, avec un résumé et une chronologie pour chacune.
- [Organisations](organizations.md) : les entreprises où elles travaillent, avec leurs personnes et leurs projets.
- [Projets](projects.md) : ce qui se passe, dans des tableaux avec des étapes, comme les transactions dans un CRM.

Vos propres modifications apparaissent immédiatement. Les nouvelles personnes, les nouveaux messages dans leurs chronologies et les détails trouvés apparaissent dans les 30 minutes.

## Revenir à l’endroit où vous étiez

La page d’une personne, d’une organisation, d’un projet ou d’une promesse comporte un seul lien de retour, sur ordinateur comme sur téléphone. Il vous ramène à l’onglet depuis lequel vous avez ouvert la page, comme **Boîte de réception**, **Tâches** ou **Agenda**, ou à sa liste, comme **‹ Personnes**.

**‹ Boîte de réception** vous ramène au même filtre, à la même conversation ouverte et au même endroit dans la liste. Le bouton Retour de votre navigateur fait la même chose.

## Recherche

Le champ de recherche dans Personnes, Organisations ou Projets explore tout votre Graph. Les résultats de la page s’affichent en premier, puis les autres sous **Ailleurs dans votre Graph**.

Vous pouvez aussi décrire ce que vous cherchez, dans vos propres mots : *fondateurs de logiciels en Belgique à qui je n’ai pas parlé depuis l’été*. Si aucun résultat ne porte ce nom, appuyez sur Entrée ou sur **Filtrer les personnes par « … »** pour que votre Machine configure les filtres. Ils apparaissent au-dessus de la liste comme les autres filtres, pour que vous puissiez voir ce qu’elle a compris.

Si certains critères ne peuvent pas être filtrés, ou si aucun résultat de votre Graph ne correspond, votre Machine vous l’indique en une ligne et applique le reste. Une nouvelle description remplace les filtres déjà définis. Dans **Équipe**, et sans modèle, le champ sert uniquement à rechercher.

Votre modèle reçoit votre phrase et les valeurs des filtres sélectionnés, comme vos secteurs, vos tags et vos tableaux. Il ne reçoit jamais les personnes, les organisations ou les projets de la liste.

## Mis à jour aujourd’hui

Une ligne discrète en haut de chaque liste indique ce que votre Machine a mis à jour aujourd’hui, comme **4 personnes mises à jour aujourd’hui**. Touchez-la pour voir qui et quoi a changé. Un nom ouvre la page correspondante avec **Modifications récentes** ouvertes. Un petit point marque chaque ligne et chaque tuile de tableau modifiée aujourd’hui. Seules les modifications apportées par votre Machine depuis minuit sont comptabilisées.

## Filtrer et trier

**Filtrer**, à côté des onglets, permet de réduire la liste. Chaque liste a ses propres filtres.

- Personnes : poste, ce que cette personne est pour vous, organisation, secteur, pays, ville, proximité, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Organisations : secteur, spécialité, ce qu’elles sont pour vous, taille, pays, ville, dernier contact, propriétaire, tag et **A un projet ouvert**.
- Projets : propriétaire, tableau, étape, tag, organisation, valeur, date de clôture prévue et **Sans réponse depuis plus de 10 jours**.

**Poste**, **Ce que cette personne est pour vous** et **Ville** acceptent plusieurs termes séparés par des virgules, comme *fondateur, PDG*. Le secteur d’une personne est celui de son organisation. Il en va de même pour son pays et sa ville quand ces informations ne sont pas connues pour la personne. **En contact depuis** et **Aucun contact depuis** acceptent une date.

Les filtres sélectionnés apparaissent au-dessus de la liste. Touchez-en un pour le modifier, **×** pour le retirer, ou **Effacer** pour tous les supprimer. Dans Projets, la liste et le tableau partagent le même filtre. Sur téléphone, les filtres s’ouvrent dans un panneau.

Le menu de tri permet de classer la liste. Les personnes et les organisations sont classées par proximité, par date de contact, de la plus récente à la plus ancienne, ou par nom. Les organisations peuvent aussi être classées par taille. Les projets sont classés par dernière activité, nom, étape, **Valeur** et **Date de clôture**. **Télécharger le CSV**, sous le menu de tri, enregistre l’onglet ouvert sous forme de feuille de calcul.

## Champs et tags

Dans la section Champs d’une personne, d’une organisation ou d’un projet, sélectionnez une valeur pour la modifier : **Enregistrer** ou Entrée pour la garder, **Annuler** ou Échap pour l’abandonner, **Retirer** pour la vider.

**Gérer les champs** (**Ajouter un champ** si la liste est vide) permet d’ajouter ou de retirer des champs pour toutes les fiches de ce type. **Nouveau champ** en ajoute un : texte, nombre, date ou choix dans une liste.

**+ Tag** ajoute un tag, comme VIP ou partenaire. **×** le retire. Les tags apparaissent dans les listes. Sur téléphone, ceux d’une personne apparaissent sur sa page. Vous pouvez les retrouver avec **Filtrer**.

## Anniversaire

L’anniversaire d’une personne apparaît sous Contact, avec sa source : son contact Google, un anniversaire dans Google Agenda (la routine Anniversaires l’enregistre pour un contact proche), un import Facebook, vos notes ou vous-même. **Modifier** permet de le définir ou de le corriger : indiquez le mois et le jour, et l’année si vous la connaissez. L’âge s’affiche alors aussi.

La valeur que vous indiquez vous-même prend le dessus sur toutes les autres sources et reste enregistrée. **Retirer** la supprime. Un contact ou un import ne la rétablira pas.

Si aucun anniversaire n’est indiqué, **Ajouter l’anniversaire** sous Champs permet de l’ajouter. La routine Anniversaires lit le même anniversaire que celui affiché sur la page. Un anniversaire est une donnée personnelle : il n’est jamais transmis à votre équipe, même sur une fiche partagée.

## Importer une feuille de calcul

**Importer un CSV…**, sous le menu de tri de Personnes, Organisations ou Projets, permet d’ajouter une feuille de calcul enregistrée au format CSV.

1. Vérifiez les colonnes. Votre Machine devine leur contenu à partir des en-têtes et des données, et vous pouvez modifier chaque correspondance. Quand votre modèle peut s’exécuter, il vérifie aussi les colonnes et indique brièvement les cas incertains. Il ne voit que les en-têtes, quelques valeurs par colonne et les cellules que les règles n’ont pas pu lire.
2. Vérifiez les corrections. **Vérifier** les affiche avant et après : espaces superflus, noms en majuscules, numéros de téléphone au format international, fautes dans les adresses e-mail (gmial.com), sites web réduits à leur domaine, dates et valeurs dans n’importe quel format (« 12 000 € » devient 12000), plusieurs tags dans une cellule, étape écrite différemment et ligne en double. Décochez un type de correction ou une ligne pour la laisser telle quelle.
3. Vérifiez l’aperçu. Chaque ligne est nouvelle, correspond à une fiche de votre Graph ou est ignorée, avec une explication. Une personne correspond par adresse e-mail (sinon par nom et organisation), une organisation par site web ou par nom, et un projet par nom.
4. **Importer** ajoute les nouvelles fiches et complète celles qui correspondent. Une cellule vide ne change rien.

**Annuler** juste après l’import, ou **Annuler le dernier import** sous le menu de tri, permet d’annuler le dernier import tant que les fiches concernées n’ont pas été modifiées depuis. Si cela risque d’écraser une correction plus récente, votre Machine vous explique pourquoi et n’annule pas l’import. Le fichier reste sur votre Machine.

## Propriétaire

Dans une Fleet Travail, chaque personne, organisation et projet a un propriétaire, indiqué sous Avec vous sur sa page. Il s’agit de vous, sauf si vous choisissez une personne de votre Fleet Travail. **Propriétaire** dans Filtrer affiche uniquement vos fiches. Chaque modification apparaît dans sa chronologie.

## Équipe

**Équipe**, à côté de À moi, affiche ce que vos collègues partagent, avec les mêmes onglets et le même menu de tri. **Filtrer** permet de réduire la liste selon la personne qui a partagé la fiche, une organisation (Personnes) ou un état (Projets). Ce que vous ajoutez ici vous appartient.

Le travail client est partagé avec les Machines de vos collègues, avec son propriétaire, ses champs et ses tags. Leurs informations apparaissent aussi sur votre Machine. Chaque fil indique **Équipe** ou **Vous seul**. Consultez [Graph d’équipe](team-graph.md).

Dans la **Chronologie** d’une fiche, **Équipe** ajoute les messages partagés à vos propres messages. Quand plusieurs Machines ont le même message, la chronologie et ses filtres ne le comptent qu’une fois. Survolez ou touchez une liste **via** abrégée pour voir toutes les personnes qui l’ont partagée.
