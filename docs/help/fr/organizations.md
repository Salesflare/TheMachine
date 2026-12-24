---
title: Organisations
area: graph
summary: Les entreprises mentionnées dans vos messages : leur page, leurs contacts et leurs projets, et comment les ajouter, les modifier ou les fusionner.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: 7ee170ec5f4e1e4e
---
Les entreprises repérées à partir des adresses et des noms dans vos messages. Leur secteur, leur taille, leur emplacement et leur logo sont recherchés automatiquement. Voir [Détails de l’organisation](organization-data.md).

## Page d’une organisation

Elle est conçue comme celle d’une personne : son logo, son nom et son activité, une ligne sur vos échanges, puis **Contact** (son site web et LinkedIn), **Avec vous** (ce qu’elle représente pour vous), les personnes qui y travaillent et sa **Chronologie**.

Ses **Projets** ouverts apparaissent en premier, avec leur étape. **Documents** répertorie les fichiers et les liens échangés avec ses membres, ainsi que les documents et les notes à son sujet ou au sujet de ses membres ([Documents](docs.md#on-people-and-projects)). Sa chronologie comprend les messages de ses membres, les conversations Intercom provenant de son domaine et les changements apportés à ses projets. Voir [Chronologie](people.md#timeline).

**Demander à Fleet qui la connaît** permet de trouver un point d’entrée dans votre Fleet.

## Ajouter une organisation

Choisissez **Nouvelle organisation** en haut de la page Organisations, ou **+** dans la barre supérieure sur un téléphone. Saisissez un nom et son site web. Si une organisation similaire figure déjà dans votre Graph, le formulaire l’affiche en premier pour vous permettre de l’ouvrir à la place. **Ajouter** ouvre la nouvelle page.

Vous pouvez supprimer une organisation que vous avez ajoutée depuis son menu **⋯**, tant qu’elle ne contient personne.

## Modifier une organisation

**Modifier**, en haut de la page, permet de changer ses informations et ce qu’elle représente pour vous. Pour changer son logo, cliquez dessus, puis choisissez **Importer une photo**, sélectionnez une image trouvée pour cette organisation ou choisissez **Retirer la photo**. Le nouveau logo s’affiche en entier dans le cercle de recadrage, sur fond blanc, pour qu’une image large puisse tenir. Faites glisser l’image et zoomez pour ajuster le cadrage, puis choisissez **Enregistrer**.

## Fusionner deux organisations

Les organisations qui semblent être des doublons sont signalées en haut de la page Organisations. **Vérifier** les affiche sous **Même organisation ?** : choisissez **Fusionner** ou **Pas la même**.

Pour le faire vous-même, choisissez **⋯**, puis **Même organisation que…** sur la page d’une organisation pour la rattacher à une autre, avec ses membres, ses projets et ses notes.

**Ajouter un site web…** permet d’ajouter un autre de ses sites web, par exemple son adresse en .io à côté de celle en .com. Les personnes dont l’adresse e-mail utilise ce domaine y sont rattachées, et les informations de l’organisation sont recherchées pour chaque site web.

Ces sites apparaissent sous **Sites web**, chacun avec l’option **Séparer** pour annuler son rattachement. Les modifications apportées ensuite à l’organisation fusionnée sont conservées.

## E-mails de préchauffage

Les e-mails des outils de préchauffage sont masqués sous « Masqué comme préchauffage », avec l’option **Annuler** pour chaque domaine.
