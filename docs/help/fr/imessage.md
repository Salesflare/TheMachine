---
title: iMessage
area: connections
summary: Vos chats iMessage et SMS de l’app Messages sur votre Mac. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 052aa10ada899f8e
---
## Ce que l’intégration lit

Vos chats et groupes dans Messages sur votre Mac, qu’il s’agisse d’iMessage ou de SMS. Messages les conserve sur le Mac, où l’intégration les lit sans pouvoir les modifier. Elle commence par lire les messages de la semaine précédant la connexion, puis les nouveaux messages à mesure qu’ils arrivent.

Chaque conversation est identifiée par son nom : celui du groupe ou de ses membres, celui de la personne dans Contacts, ou, à défaut, son numéro ou son adresse. Les groupes et les chats privés sont indiqués comme tels.

Dans la [Boîte de réception](inbox.md), les coches à côté de l’heure indiquent quand un message que vous avez envoyé a été distribué et lu.

Les photos, messages vocaux et fichiers sont indiqués par leur type (« A envoyé une photo »), sans que leur contenu soit affiché. Aucun fichier ne quitte votre Mac. Les réactions Tapback apparaissent sur le message concerné. Les codes à usage unique ne sont jamais importés. Aucun message n’est marqué comme lu.

## Ce qu’elle peut envoyer

Elle peut envoyer un texte dans une conversation existante, depuis Messages sur votre Mac. Chaque message attend votre approbation, avec le même délai d’annulation que pour vos autres chats. L’intégration ne démarre jamais de nouvelle conversation et ne peut pas envoyer de réactions Tapback.

La première fois, macOS vous demande si The Machine peut contrôler Messages. Sélectionnez **OK**.

iMessage est classé Perso jusqu’à ce que vous le changiez en Travail sur sa carte. Un chat qui parle de travail est quand même classé dans Travail si votre Machine a déterminé qu’il s’agissait de travail.

## Connecter iMessage

Dans **Connexions**, ouvrez **Chat**, puis sélectionnez **iMessage (Mac)**.

### L’app de bureau

Pour une Machine hébergée ou qui fonctionne sous Linux ou Windows.

1. Installez [l’app de bureau The Machine](desktop-app.md) sur votre Mac et connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres** et activez **iMessage**.
3. Accordez-lui l’accès complet au disque, comme indiqué.

L’app lit les nouveaux messages toutes les 30 secondes lorsque votre Mac est allumé. L’app de bureau du Mac App Store ne peut pas lire Messages. Utilisez celle du site web.

### Une Machine sur ce Mac

Si votre Machine fonctionne sur votre Mac, **iMessage (Mac)** y affiche **Ce Mac**. Accordez l’accès complet au disque au programme qui exécute votre Machine, puis sélectionnez **Configurer**. Vous pouvez aussi exécuter `assistant connect imessage` dans un terminal.

## Accès complet au disque

macOS protège Messages avec l’accès complet au disque. Ouvrez Réglages Système, **Confidentialité et sécurité**, **Accès complet au disque**, puis activez The Machine (ou le programme utilisé par votre Machine). Revenez ensuite dans l’app ou sélectionnez de nouveau **Configurer**.

## Remplace votre propre connecteur

Si vous avez créé votre propre connecteur iMessage, celui-ci le remplace. Les données importées par votre connecteur restent en place et aucun doublon n’est créé : le nouveau connecteur commence par le message le plus récent.

## Votre Mac n’est pas connecté

Lorsque votre Mac est en veille, éteint ou que l’app est fermée, la carte affiche **Votre Mac n’est pas connecté**. Rien n’est perdu : dès que le Mac est de nouveau disponible, l’app lit les messages reçus entre-temps. Une réponse que vous approuvez pendant l’absence du Mac n’est pas envoyée. Renvoyez-la lorsque le Mac est de nouveau disponible.

## Supprimer la connexion

Dans **Connexions**, ouvrez iMessage, sélectionnez **Détails**, puis **Déconnecter**. Désactivez ensuite **iMessage** dans les **Paramètres** de l’app de bureau.
