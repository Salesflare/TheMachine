---
title: Fireflies
area: connections
summary: Résumés et transcriptions des réunions enregistrées par Fireflies. La connexion est en lecture seule.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## Ce que la connexion lit

Les résumés et les transcriptions des réunions auxquelles vous avez participé, datant des 7 derniers jours au moment de la connexion, puis les nouveaux au fur et à mesure. Une réunion que Fireflies est encore en train de résumer est importée une fois le résumé terminé.

Chaque élément est ajouté à la réunion correspondante dans votre Agenda : celle que Fireflies nomme, sinon celle qui contient le même lien Zoom ou Google Meet, sinon celle qui a lieu à la même heure. Le récapitulatif, les tâches et les mots-clés de Fireflies sont ajoutés dans Notes, la transcription et les noms des personnes qui parlent dans Transcription, sous **De Fireflies**. Ce que vous avez ajouté vous-même est conservé.

Après la réunion, The Machine les lit pour repérer les promesses, les décisions et les engagements encore en suspens, par exemple « Je vous enverrai la présentation », et crée des tâches uniquement pour les prochaines étapes clairement définies. Les personnes présentes à la réunion sont associées à votre [Graph](graph.md) grâce à leur adresse e-mail.

## Ce que la connexion peut faire

Rien dans Fireflies. La connexion est en lecture seule et ne modifie, ne partage ni ne supprime jamais de réunion.

## Ce qu’il faut pour la connexion

Votre clé API Fireflies. La connexion lit les réunions que vous pouvez consulter dans Fireflies, mais importe uniquement celles auxquelles vous avez participé. L’offre gratuite de Fireflies autorise 500 requêtes API par jour, ce qui suffit : The Machine vérifie toutes les 15 minutes et lit chaque réunion une seule fois.

## Connecter Fireflies

1. Dans Fireflies : **Intégrations**, **API Fireflies**. Copiez votre clé API.
2. Dans le tableau de bord : **Connexions**, **Réunions**, Fireflies. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Fireflies. Sur votre propre ordinateur, `assistant connect fireflies` vous la demande aussi.
3. Collez la clé, choisissez **Travail** ou **Perso**, puis appuyez sur **Connecter**.

La clé est vérifiée immédiatement et la connexion prend le nom de votre adresse Fireflies. Si Fireflies refuse la clé par la suite, Fireflies vous demandera d’en saisir une nouvelle dans **Connexions**. Si Fireflies est occupé ou hors ligne pendant un moment, la connexion réessaie automatiquement.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Fireflies, puis **Détails** et **Déconnecter**. Les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Fireflies sur la page de configuration.
