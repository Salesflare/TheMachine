---
title: Détails de l’organisation
area: graph
summary: Secteur d’activité, taille, localisation et logo pour chaque organisation, recherchés à partir de son adresse web.
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## D’où viennent ces informations

- Sur une Machine hébergée, les informations sur les organisations sont recherchées pour vous, gratuitement.
- Sur votre propre ordinateur, cette fonction est désactivée jusqu’à ce que vous ajoutiez une clé pour un service de recherche, comme Apollo, People Data Labs ou Hunter. Consultez le [guide de configuration](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Seule l’adresse web d’une organisation est envoyée, jamais vos messages ni les personnes que vous connaissez dans cette organisation. Une Machine hébergée, ou une Machine sur The Machine Network, effectue jusqu’à 1 000 recherches par jour. Dans les autres cas, la limite est de 50. Chaque fiche est actualisée tous les 90 jours. Les sites partagés et les fournisseurs de messagerie, comme gmail.com, ne font jamais l’objet d’une recherche. Les personnes ont leur propre recherche : consultez [Fonction et photo](people.md#job-title-and-photo).

Si la recherche ne trouve pas de logo, The Machine utilise l’icône indiquée par le site web de l’organisation et l’enregistre sur votre Machine. Aucun service de logos ne sait avec qui vous échangez. Si l’icône et le logo sont disponibles, les petits espaces, comme la ligne d’une tâche, affichent l’icône carrée.

Quand la recherche les trouve, jusqu’à 5 spécialités de l’organisation s’affichent sous sa description. Vous pouvez aussi filtrer la liste des organisations par spécialité : **Filtrer**, puis **Spécialité**. Quand la recherche d’une personne fournit aussi les informations sur son entreprise, celles-ci complètent également la fiche de l’organisation, sans qu’une recherche distincte soit nécessaire. Les informations trouvées au cours des 90 derniers jours restent inchangées.

## Corriger une erreur

Sur la page de l’organisation :

- **Modifier** pour changer le nom, le secteur d’activité, la taille, la localisation, l’année de création, la description, le site web, LinkedIn, les notes et votre relation avec l’organisation. Vos modifications sont conservées. Videz un champ pour réutiliser la valeur trouvée.
- **Mauvaise entreprise, effacer les détails**, dans **Modifier**, si la mauvaise entreprise a été sélectionnée.
- **Rechercher à nouveau**, qui s’affiche une fois les détails effacés, permet de récupérer des informations à jour.
