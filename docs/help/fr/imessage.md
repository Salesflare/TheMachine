---
title: iMessage
area: connections
summary: Vos conversations iMessage et SMS de Messages sur votre Mac. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## Ce qu’elle lit

Vos conversations et groupes dans Messages sur votre Mac, qu’il s’agisse d’iMessage ou de SMS. Messages les conserve sur le Mac, où elle les lit en lecture seule. Elle commence par la semaine précédant la connexion, puis lit les nouveaux messages à mesure qu’ils arrivent.

Chaque conversation est identifiée par un nom : le nom du groupe ou celui de ses membres, le nom d’une personne enregistré dans vos Contacts, ou son numéro ou son adresse. Les groupes et les conversations privées sont indiqués comme tels.

Dans la [Boîte de réception](inbox.md), des coches à côté de l’heure indiquent si un message que vous avez envoyé a été remis et lu.

Les photos, messages vocaux et fichiers sont indiqués par leur type (« A envoyé une photo »), sans que leur contenu soit affiché. Aucun fichier ne quitte votre Mac. Les Tapbacks apparaissent sur le message concerné. Les codes à usage unique ne sont jamais récupérés. Aucun message n’est marqué comme lu.

## Ce qu’elle peut envoyer

Envoyer un texte dans une conversation existante, via Messages sur votre Mac. Chaque message attend votre accord, avec le même délai d’annulation que pour vos autres chats. Elle ne lance jamais de nouvelle conversation et ne peut pas envoyer de Tapbacks.

La première fois, macOS vous demande si The Machine peut contrôler Messages. Sélectionnez **OK**.

iMessage est classé dans Personnel jusqu’à ce que vous le passiez dans Travail sur sa fiche. Une conversation professionnelle reste classée dans Travail une fois que votre Machine a déterminé de quoi elle parle.

## Connecter iMessage

Dans **Connexions**, sélectionnez **+ Ajouter**, puis **iMessage (Mac)**.

### L’app de bureau

Pour une Machine hébergée ou exécutée sur Linux ou Windows.

1. Installez [l’app de bureau The Machine](desktop-app.md) sur votre Mac et connectez-vous à votre Machine.
2. Ouvrez ses **Paramètres** et activez **iMessage**.
3. Accordez-lui l’accès complet au disque, comme indiqué.

L’app lit les nouveaux messages toutes les 30 secondes tant que votre Mac est allumé. L’app de bureau du Mac App Store ne peut pas lire Messages. Utilisez celle du site Web.

### Une Machine sur ce Mac

Si votre Machine s’exécute directement sur votre Mac, **+ Ajouter** affiche **Ce Mac**. Accordez l’accès complet au disque au programme utilisé par votre Machine, puis sélectionnez **Configurer**. Vous pouvez aussi exécuter `assistant connect imessage` dans un terminal.

## Accès complet au disque

macOS protège Messages avec l’accès complet au disque. Ouvrez Réglages Système, **Confidentialité et sécurité**, **Accès complet au disque**, puis activez The Machine (ou le programme utilisé par votre Machine). Retournez ensuite dans l’app ou sélectionnez de nouveau **Configurer**.

## Remplace votre propre connecteur

Si vous avez créé votre propre connecteur iMessage, celui-ci le remplace. Les données importées par votre connecteur restent disponibles et aucun message n’est importé deux fois : ce connecteur commence par le message le plus récent.

## Votre Mac n’est pas connecté

Lorsque votre Mac est en veille ou éteint, ou que l’app est fermée, la fiche indique **Votre Mac n’est pas connecté**. Rien n’est perdu : quand le Mac est de nouveau disponible, l’app lit les messages reçus entre-temps. Une réponse que vous approuvez pendant l’absence du Mac n’est pas envoyée. Renvoyez-la quand le Mac est de nouveau disponible.

## Supprimer la connexion

**Connexions**, ouvrez iMessage, **Détails**, puis **Déconnecter**. Désactivez ensuite **iMessage** dans les **Paramètres** de l’app de bureau.
