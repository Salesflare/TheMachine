---
title: Fireflies
area: connections
summary: Résumés et transcriptions des réunions enregistrées par Fireflies. Lecture seule.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## Ce que Fireflies lit

Les résumés et les transcriptions des réunions auxquelles vous avez participé au cours des 7 derniers jours au moment de la connexion, puis des nouvelles réunions au fur et à mesure. Une réunion que Fireflies est encore en train de résumer est importée une fois le résumé terminé.

Chaque réunion est ajoutée à l’événement correspondant dans votre Agenda : celui que Fireflies a nommé, sinon celui qui contient le même lien Zoom ou Google Meet, sinon celui qui a lieu à la même heure. La vue d’ensemble, les actions à mener et les mots-clés de Fireflies sont ajoutés dans Notes, et la transcription avec les noms des intervenants dans Transcript, avec la mention **From Fireflies**. Le contenu que vous avez ajouté vous-même est conservé.

Après la réunion, The Machine y repère les promesses, les décisions et les éléments qui restent à faire, comme « Je vais envoyer la présentation », et ne crée des tâches que pour les prochaines étapes clairement définies. Les personnes présentes sont associées à votre [Graph](graph.md) à partir de leur adresse e-mail.

## Ce qu’elle peut faire

Rien dans Fireflies. Elle se contente de lire et ne modifie, ne partage ni ne supprime jamais de réunion.

## Ce qu’elle demande

Votre clé API Fireflies. Elle lit les réunions que vous pouvez voir dans Fireflies, mais seules celles auxquelles vous avez participé sont importées. L’offre gratuite de Fireflies autorise 500 requêtes API par jour, ce qui suffit : The Machine vérifie toutes les 15 minutes et lit chaque réunion une seule fois.

## Connecter Fireflies

1. Dans Fireflies : **Intégrations**, **Fireflies API**. Copiez votre clé API.
2. Dans le tableau de bord : **Connexions**, **Réunions**, Fireflies. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Autres sources**, Fireflies. Sur votre propre ordinateur, `assistant connect fireflies` vous la demande aussi.
3. Collez la clé, choisissez **Travail** ou **Perso**, puis appuyez sur **Connecter**.

La clé est vérifiée immédiatement et la connexion prend le nom de votre adresse Fireflies. Si Fireflies refuse la clé par la suite, Fireflies dans **Connexions** vous en demande une nouvelle. Si Fireflies est occupé ou indisponible pendant un moment, la connexion réessaie automatiquement.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Fireflies, puis **Détails** et **Déconnecter**. Le contenu déjà importé est conservé.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Fireflies sur la page de configuration.
