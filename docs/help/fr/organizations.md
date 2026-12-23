---
title: Organisations
area: graph
summary: Les entreprises mentionnées dans vos messages : leur page, leurs contacts et leurs projets, et comment les ajouter, les modifier ou les fusionner.
code: machine/graph/core.py, machine/people/crm.py, enrichment.py, dashboard.html
order: 3
translated: b23c57b79ec5ff76
---
Les entreprises sont repérées à partir des adresses et des noms dans vos messages. Leur secteur, leur taille, leur lieu et leur logo sont recherchés automatiquement : consultez [Informations sur les organisations](organization-data.md).

## Page d’une organisation

Elle est construite comme celle d’une personne : son logo, son nom et son activité, une ligne sur vos échanges, puis **Contact** (son site web et LinkedIn), **Avec vous** (ce qu’elle représente pour vous), les personnes qui y travaillent et sa **Chronologie**.

Ses **Projets** affichent d’abord ceux qui sont en cours, chacun avec son étape. **Documents** répertorie les documents appartenant à ses collaborateurs ou modifiés en dernier par eux ([Documents](docs.md#on-people-and-projects)). Sa chronologie rassemble les messages de ses collaborateurs, les conversations Intercom venant de son domaine et les changements concernant ses projets. Consultez [Chronologie](people.md#timeline).

**Demander à Fleet qui la connaît** permet de trouver un contact dans votre Fleet.

## Ajouter une organisation

**Nouvelle organisation** en haut de la page Organisations, ou **+** dans la barre supérieure sur un téléphone. Saisissez son nom et son site web. Si une organisation similaire existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa page à la place. **Ajouter** ouvre la nouvelle page.

Vous pouvez supprimer une organisation que vous avez ajoutée depuis son menu **⋯**, à condition que personne n’en fasse partie.

## Modifier une organisation

**Modifier** en haut de la page permet de changer ses informations et ce qu’elle représente pour vous. Pour changer son logo, cliquez dessus : **Importer une photo**, choisissez une image trouvée pour cette organisation ou **Retirer la photo**. Le nouveau logo s’ouvre en entier sur fond blanc, dans le cercle de recadrage, pour qu’une image large puisse y tenir. Faites-le glisser et zoomez pour l’ajuster, puis **Enregistrer**.

## Fusionner deux organisations

Les organisations qui semblent être des doublons sont comptabilisées en haut de la page Organisations. **Vérifier** les affiche sous **Même organisation ?** : **Fusionner** ou **Pas la même**.

Pour les fusionner vous-même, choisissez **⋯**, puis **Même organisation que…** sur la page d’une organisation. Elle sera rattachée à une autre, avec ses collaborateurs, ses projets et ses notes.

**Ajouter un site web…** permet d’ajouter un autre de ses sites, par exemple son adresse en .io à côté de celle en .com. Les personnes dont l’adresse e-mail utilise ce domaine lui sont rattachées, et les informations de l’organisation sont recherchées pour chaque site web.

Ils sont répertoriés sous **Sites web**, chacun avec l’option **Séparer** pour annuler le rattachement. Les modifications apportées ensuite à l’organisation fusionnée sont conservées.

## E-mails de warm-up

Les e-mails des outils de warm-up sont mis à l’écart sous « Masqué comme e-mail de warm-up », avec l’option **Annuler** pour chaque domaine.
