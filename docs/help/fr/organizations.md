---
title: Organisations
area: graph
summary: Les entreprises mentionnées dans vos messages : leur page, leurs contacts et leurs projets, ainsi que la façon de les ajouter, de les modifier ou de les fusionner.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: e5677147ceb7cacb
---
Les entreprises repérées à partir des adresses et des noms dans vos messages. Leur secteur, leur taille, leur emplacement et leur logo sont recherchés automatiquement : consultez [Détails de l’organisation](organization-data.md).

## Page d’une organisation

Elle est conçue comme celle d’une personne : son logo, son nom et son activité, une phrase sur vos relations, puis **Contact** (son site web et son profil LinkedIn), **Avec vous** (ce qu’elle représente pour vous), les personnes qui y travaillent et sa **Chronologie**.

La liste **Projets** affiche d’abord les projets en cours, avec leur étape. **Documents** répertorie les documents appartenant aux personnes de l’organisation ou modifiés en dernier par celles-ci ([Docs](docs.md#on-people-and-projects)). Sa chronologie comprend les messages de ces personnes, les conversations Intercom provenant de son domaine et les changements concernant ses projets. Consultez [Chronologie](people.md#timeline).

**Demander au Fleet qui la connaît** vous aide à trouver un contact dans votre Fleet.

## Ajouter une organisation

Utilisez **Nouvelle organisation** en haut de la page Organisations, ou **+** dans la barre supérieure sur un téléphone. Indiquez un nom et son site web. Si une organisation similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour vous permettre de l’ouvrir à la place. **Ajouter** ouvre la nouvelle page.

Vous pouvez supprimer une organisation que vous avez ajoutée depuis son menu **⋯**, tant qu’aucune personne n’y est rattachée.

## Modifier une organisation

**Modifier** en haut de la page permet de changer ses informations et ce qu’elle représente pour vous. Pour modifier son logo, cliquez dessus : **Importer une photo**, choisissez une image trouvée pour l’organisation ou **Retirer la photo**. Le nouveau logo s’affiche en entier dans le cercle de recadrage, sur fond blanc, pour qu’un logo large puisse s’adapter. Faites-le glisser et zoomez pour ajuster le cadrage, puis **Enregistrer**.

## Fusionner deux organisations

Les organisations qui semblent être des doublons sont indiquées en haut de la page Organisations. **Vérifier** les affiche sous **Même organisation ?** : choisissez **Fusionner** ou **Pas la même**.

Pour fusionner vous-même deux organisations, sélectionnez **⋯**, puis **Même organisation que…** sur la page de l’une d’elles. Elle sera rattachée à l’autre, avec ses personnes, ses projets et ses notes.

**Ajouter un site web…** permet d’ajouter un autre de ses sites web, par exemple son adresse en .io à côté de celle en .com. Les personnes ayant une adresse sur ce domaine y sont rattachées, et les informations de l’organisation sont recherchées pour chaque site web.

Les sites sont répertoriés sous **Sites web**, chacun avec l’option **Séparer** pour annuler l’association. Les modifications apportées ensuite à l’organisation fusionnée sont conservées.

## E-mails de préchauffage

Les e-mails provenant d’outils de préchauffage sont masqués sous « Masqué comme e-mail de préchauffage », avec l’option **Annuler** pour chaque domaine.
