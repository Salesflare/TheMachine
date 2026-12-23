---
title: Organisations
area: graph
summary: Les entreprises mentionnées dans vos messages : leur fiche, leurs contacts et leurs projets, et comment les ajouter, les modifier ou les regrouper.
code: machine/graph/core.py, crm.py, enrichment.py, dashboard.html
order: 3
translated: d6dcb422a36d56b1
---
Les entreprises sont identifiées à partir des adresses et des noms dans vos messages. Leur secteur, leur taille, leur emplacement et leur logo sont recherchés. Consultez [Informations sur les organisations](organization-data.md).

## Fiche d’une organisation

Elle est organisée comme une fiche de contact : son logo, son nom et son activité, une ligne sur votre relation avec elle, puis **Contact** (son site web et LinkedIn), **Avec vous** (ce qu’elle représente pour vous), ses membres et sa **Chronologie**.

Ses **Projets** affichent d’abord ceux qui sont en cours, chacun avec son étape. **Documents** répertorie les documents dont ses membres sont propriétaires ou qu’ils ont été les derniers à modifier ([Documents](docs.md#on-people-and-projects)). Sa chronologie rassemble les messages de ses membres, les conversations Intercom provenant de son domaine et les changements apportés à ses projets. Consultez [Chronologie](people.md#timeline).

**Demander à Fleet qui la connaît** permet de trouver un point d’entrée dans votre Fleet.

## Ajouter une organisation

Cliquez sur **Nouvelle organisation** en haut de la page Organisations, ou sur **+** dans la barre supérieure sur un téléphone. Saisissez un nom et son site web. Si une organisation semblable existe déjà dans votre Graph, le formulaire l’affiche en premier pour que vous puissiez ouvrir sa fiche à la place. Cliquez sur **Ajouter** pour ouvrir la nouvelle fiche.

Vous pouvez supprimer une organisation que vous avez ajoutée depuis son menu **⋯**, tant qu’aucune personne ne lui est associée.

## Modifier une organisation

Cliquez sur **Modifier** en haut de la fiche pour changer ses informations et ce qu’elle représente pour vous. Pour modifier son logo, cliquez dessus : **Importer une photo**, choisissez-en une parmi celles trouvées pour l’organisation, ou cliquez sur **Retirer la photo**. Un nouveau logo s’affiche en entier dans le cercle de recadrage, sur fond blanc, pour s’adapter aux logos larges. Faites-le glisser et zoomez pour ajuster le cadrage, puis cliquez sur **Enregistrer**.

## Regrouper deux organisations

Le nombre d’organisations qui semblent être des doublons s’affiche en haut de la page Organisations. Cliquez sur **Vérifier** pour les examiner sous **Même organisation ?**, puis choisissez **Fusionner** ou **Pas la même**.

Pour les regrouper vous-même, ouvrez le menu **⋯**, puis cliquez sur **Même organisation que…** sur la fiche d’une organisation pour la rattacher à une autre, avec ses membres, ses projets et ses notes.

Cliquez sur **Ajouter un site web…** pour ajouter un autre site, par exemple son domaine .io à côté de son domaine .com. Les personnes dont l’adresse e-mail utilise ce domaine lui sont associées, et les informations de l’organisation sont recherchées pour chaque site web.

Les sites sont répertoriés sous **Sites web**, chacun avec l’option **Séparer** pour annuler le regroupement. Les modifications apportées ensuite à l’organisation regroupée sont conservées.

## E-mails de préchauffage

Les e-mails provenant d’outils de préchauffage sont mis à l’écart, sous « Masqués comme e-mails de préchauffage », avec **Annuler** pour chaque domaine.
