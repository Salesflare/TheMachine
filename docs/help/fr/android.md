---
title: Notifications Android
area: connections
summary: Les notifications de votre téléphone Android, via l’app OpenClaw. Elle se contente de les lire.
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## Ce qu’elle lit

Les notifications de votre téléphone Android, via l’app OpenClaw. Les codes à usage unique ne sont pas transmis, pas plus que les notifications de WhatsApp, Telegram, Signal et Discord.

## Ce qu’elle peut faire

Rien sur votre téléphone. Elle se contente de lire les notifications.

## La connecter

Sur une Machine hébergée :

1. Installez OpenClaw depuis Google Play sur votre téléphone.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, sélectionnez Notifications Android et appuyez sur **Afficher un code de configuration**.
3. Dans l’app OpenClaw, ajoutez une passerelle et scannez le code. De retour dans le tableau de bord, appuyez sur **Approuver**.
4. Autorisez l’accès aux notifications lorsque l’app vous le demande. Activez ensuite Transférer les événements de notification dans les paramètres de l’app pour recevoir les notifications au fur et à mesure, et pas seulement lors de la vérification toutes les 10 minutes.

Sur votre propre ordinateur, associez le téléphone dans l’app OpenClaw, puis exécutez `assistant connect android`.

## Téléphone non connecté

Ouvrez l’app OpenClaw sur le téléphone, puis réessayez.

Vous devez d’abord associer tout nouveau téléphone :

- Sur une Machine hébergée : appuyez sur **Afficher un code de configuration** et scannez-le dans l’app OpenClaw, comme indiqué dans la section La connecter.
- Sur votre propre ordinateur : exécutez `openclaw qr` dans un terminal, puis scannez le code dans l’app OpenClaw.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Android, **Détails**, puis **Déconnecter**.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de la connexion sur votre page de configuration.

## La supprimer du téléphone

Désactivez l’accès aux notifications de l’app OpenClaw dans les paramètres Android, ou dissociez le téléphone dans l’app OpenClaw.
