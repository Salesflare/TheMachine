---
title: LeadDelta
area: connections
summary: E-mails, numéros de téléphone et fonctions de vos relations LinkedIn, ajoutés aux personnes que vous connaissez déjà. Lecture seule.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## Ce que LeadDelta lit

Vos relations LinkedIn telles que LeadDelta les conserve : nom, adresses e-mail, numéro de téléphone, fonction, entreprise et lieu. LeadDelta lit toute la liste environ une fois par jour.

LeadDelta ajoute ces informations aux personnes déjà présentes dans votre [Graph](graph.md), sans jamais en ajouter de nouvelles. Les relations sont rapprochées d’abord par adresse e-mail, ou par nom s’il n’y a qu’une seule personne portant ce nom dans votre Graph et qu’une seule relation correspondante. Une fois le rapprochement effectué, la personne reçoit la fonction, l’entreprise, le lieu, le numéro de téléphone et les adresses e-mail associés. Ainsi, un e-mail ultérieur de cette personne lui est attribué dès le premier message.

Quand la fonction ou l’entreprise d’une personne change, sa fiche l’indique une fois, dans le même champ que celui renseigné par les relations sur LinkedIn. LeadDelta n’importe aucun message et ne crée aucune tâche.

## Ce que LeadDelta peut faire

Rien dans LeadDelta. L’intégration ne fait que lire et ne modifie, ne balise ni ne supprime jamais de contact.

## Ce dont LeadDelta a besoin

Une clé API LeadDelta, disponible avec ses forfaits payants. LeadDelta ne propose pas de connexion pour les applications, seulement cette clé. Celle-ci pourrait aussi modifier vos données LeadDelta, c’est pourquoi The Machine ne demande jamais que l’accès à votre liste de contacts.

## Connecter LeadDelta

1. Dans LeadDelta : **Intégrations**, **Clé API**, **Générer une clé API**. Copiez-la.
2. Dans le tableau de bord : **Connexions**, **Clients**, LeadDelta. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, LeadDelta. Sur votre propre ordinateur, `assistant connect leaddelta` vous la demande aussi.
3. Collez la clé et cliquez sur **Connecter**.

La clé est vérifiée immédiatement. Si LeadDelta la refuse par la suite, LeadDelta vous demande une nouvelle clé dans **Connexions**.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez LeadDelta, cliquez sur **Détails**, puis sur **Déconnecter**. Les données déjà ajoutées restent.
- Sur une Machine hébergée, vous pouvez aussi cliquer sur **Retirer** à côté de LeadDelta sur la page de configuration.
- L’option **Supprimer définitivement** d’une personne supprime aussi les données que LeadDelta détenait sur elle, qui ne seront pas réimportées à la prochaine lecture.

## Révoquer la clé dans LeadDelta

Dans LeadDelta : **Intégrations**, **Clé API**, puis créez une nouvelle clé ou supprimez-la.
