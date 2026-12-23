---
title: Informations sur les organisations
area: graph
summary: Le secteur, la taille, l’emplacement et le logo de chaque organisation, recherchés à partir de son adresse web.
covers: enrichment
code: enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 5d8d83739f6bbe60
---
## D’où viennent ces informations

- Sur une Machine hébergée, les informations sur les organisations sont recherchées pour vous, gratuitement.
- Sur votre ordinateur, cette fonction est désactivée tant que vous n’ajoutez pas de clé pour un service de recherche, comme Apollo, People Data Labs ou Hunter. Consultez le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Seule l’adresse web d’une organisation est envoyée, jamais vos messages ni les personnes que vous connaissez dans cette organisation. Une Machine hébergée ou une Machine sur The Machine Network effectue jusqu’à 1 000 recherches par jour. Dans les autres cas, la limite est de 50. Chaque recherche est actualisée tous les 90 jours. Les sites web génériques et les fournisseurs de messagerie, comme gmail.com, ne sont jamais recherchés. Les personnes font l’objet de recherches distinctes : consultez [Fonction et photo](people.md#job-title-and-photo).

Sans logo fourni par la recherche, The Machine utilise l’icône indiquée par le site web de l’organisation et l’enregistre sur votre Machine. Aucun service de logos ne sait avec qui vous êtes en contact. Quand les deux sont disponibles, les petits éléments, comme la ligne d’une tâche, affichent l’icône carrée.

Quand la recherche fournit des spécialités, jusqu’à 5 s’affichent sous la description de l’organisation. Vous pouvez aussi filtrer la liste des organisations par spécialité : **Filtrer**, puis **Spécialité**. Quand une recherche sur une personne fournit aussi les informations sur son entreprise, celles-ci complètent les informations de l’organisation, qui n’a donc pas besoin d’être recherchée séparément. Les informations recherchées au cours des 90 derniers jours restent inchangées.

## Corriger une organisation erronée

Sur la page de l’organisation :

- **Modifier** pour changer le nom, le secteur, la taille, l’emplacement, l’année de création, la description, le site web, le profil LinkedIn, les notes et ce que l’organisation représente pour vous. Vos modifications sont conservées. Laissez un champ vide pour réutiliser la valeur trouvée.
- **Mauvaise entreprise, effacer les détails**, dans **Modifier**, si la recherche a trouvé la mauvaise entreprise.
- **Rechercher à nouveau**, disponible une fois les détails effacés, pour récupérer des informations à jour.
