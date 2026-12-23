---
title: LeadDelta
area: connections
summary: E-mails, numéros de téléphone et intitulés de poste de vos relations LinkedIn, associés aux personnes que vous connaissez déjà. Lecture seule.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## Ce que LeadDelta lit

Vos relations LinkedIn telles que LeadDelta les conserve : nom, adresses e-mail, numéro de téléphone, intitulé de poste, entreprise et lieu. LeadDelta lit la liste entière environ une fois par jour.

LeadDelta ajoute ces informations aux personnes déjà présentes dans votre [Graph](graph.md), sans jamais en ajouter de nouvelles. La correspondance se fait d’abord par adresse e-mail, ou par nom si une seule personne de votre Graph et une seule relation ont ce nom. La personne correspondante reçoit l’intitulé de poste, l’entreprise, le lieu, le numéro de téléphone et les adresses e-mail de la relation. Ainsi, si vous recevez plus tard un e-mail de cette personne, elle sera identifiée dès le premier message.

Lorsque l’intitulé de poste ou l’entreprise d’une personne change, sa page l’indique une seule fois, avec la même ligne que celle écrite par les relations LinkedIn. Aucun message n’est importé et aucune tâche n’est créée.

## Ce que LeadDelta peut faire

Rien. LeadDelta se contente de lire et ne modifie, n’étiquette ni ne supprime jamais un contact.

## Ce dont LeadDelta a besoin

Une clé API LeadDelta, disponible avec ses abonnements payants. LeadDelta ne propose pas de connexion pour les applications, uniquement cette clé. Celle-ci pourrait aussi modifier vos données LeadDelta. The Machine ne demande donc que l’accès à votre liste de contacts.

## Connecter LeadDelta

1. Dans LeadDelta : **Intégrations**, **Clé API**, **Générer une clé API**. Copiez-la.
2. Dans le tableau de bord : **Connexions**, **Clients**, LeadDelta. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, LeadDelta. Sur votre ordinateur, `assistant connect leaddelta` vous la demande aussi.
3. Collez la clé et appuyez sur **Connecter**.

La clé est vérifiée immédiatement. Si LeadDelta la refuse par la suite, l’intégration LeadDelta dans **Connexions** vous demandera une nouvelle clé.

## Supprimer l’intégration

- Dans le tableau de bord : **Connexions**, ouvrez LeadDelta, **Détails**, puis **Déconnecter**. Les informations déjà ajoutées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LeadDelta sur la page de configuration.
- **Supprimer définitivement** une personne supprime aussi les informations que LeadDelta avait ajoutées à son sujet. Elles ne seront pas réimportées lors de la prochaine lecture.

## Révoquer la clé dans LeadDelta

Dans LeadDelta : **Intégrations**, **Clé API**, puis créez une nouvelle clé ou supprimez-la.
