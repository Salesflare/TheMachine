---
title: Installer l’app et activer les notifications
area: getting-started
summary: Installez The Machine sur votre téléphone ou votre ordinateur pour recevoir une notification pour chaque tâche. Telegram est facultatif.
covers: phone-app
code: manifest.webmanifest, sw.js, dashboard.html
order: 3
translated: 0d3f06ae64fccf77
---
Installez The Machine comme une app sur votre téléphone ou votre ordinateur pour recevoir une notification pour chaque tâche, résultat et rappel, pendant vos [heures de travail](work-hours.md). Choisissez ce qu’elle vous envoie dans [Notifications](notifications.md).

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, comporte une ligne pour chaque option : **Télécharger l’app mobile** (voir [L’application mobile](mobile-app.md)), **Télécharger l’app de bureau** (voir [L’application de bureau](desktop-app.md)), **Activer les notifications** et **Installer sur cet ordinateur**. Seules les options qui ne sont pas encore disponibles sur l’appareil s’affichent. Touchez × sur une ligne pour la fermer. Les mêmes options se trouvent dans **Paramètres**, **Général**, **Cet appareil**.

**Installer sur cet ordinateur** s’affiche uniquement sur un ordinateur sans l’app de bureau, comme un Chromebook.

Dans l’app mobile, le message **Recevez une alerte quand quelque chose requiert votre attention.** s’affiche lorsque les notifications sont désactivées. **Activer** demande l’autorisation au téléphone ou ouvre ses paramètres. **×** masque le message pendant 7 jours.

L’app mobile ne demande jamais l’autorisation au téléphone d’elle-même. Une fois vos premières tâches disponibles, une courte note **Ne manquez plus ce qui requiert votre attention** propose **Activer** et **Pas maintenant**. Après avoir choisi **Pas maintenant**, elle réapparaît après 1 jour, puis 3 jours, puis une semaine, jusqu’à 5 fois. Si le téléphone a déjà refusé l’autorisation, l’app propose uniquement **Ouvrir les paramètres**.

## Sur un ordinateur (Chrome ou Edge)

1. Ouvrez votre tableau de bord, puis cliquez sur **Installer l’app** dans **Paramètres**, **Général**, **Cet appareil**, ou sur **Installer** dans la tâche correspondante sur un Chromebook.
2. The Machine s’ouvre dans sa propre fenêtre. Épinglez-la à la barre des tâches ou au Dock.
3. Cliquez sur **Activer** dans la ligne correspondante et autorisez les notifications. Une notification de test s’affiche immédiatement.

## Sur un Mac (Safari)

1. Dans la barre de menus de Safari, choisissez Fichier, puis Ajouter au Dock.
2. Ouvrez The Machine depuis le Dock et cliquez sur **Activer**.

## Dans Firefox

Firefox ne permet pas de l’installer comme une app. Les notifications fonctionnent dans l’onglet : cliquez sur **Activer** dans la ligne correspondante, ou sur la cloche à côté de **Notifications** dans les paramètres.

## Sur un iPhone ou un iPad

1. Ouvrez votre tableau de bord dans Safari. iOS 16.4 ou une version ultérieure est nécessaire.
2. Touchez Partager, puis Sur l’écran d’accueil.
3. Ouvrez The Machine depuis l’écran d’accueil et touchez **Activer**.

Les notifications fonctionnent uniquement depuis l’app sur l’écran d’accueil, pas dans un onglet Safari.

## Sur Android

1. Ouvrez votre tableau de bord dans Chrome, ouvrez le menu et touchez **Installer l’app**.
2. Ouvrez-la depuis l’écran d’accueil et touchez **Activer**.

## Vérifier ou modifier les paramètres

Dans **Paramètres**, **Général**, **Cet appareil**, la cloche à côté de **Notifications** active ou désactive les notifications sur cet appareil uniquement. **Envoyer un test** envoie une notification sur cet appareil.

Les notifications sont bloquées ? Sur un ordinateur, cliquez sur l’icône à gauche de l’adresse et autorisez les notifications. Sur un iPhone, ouvrez l’app Réglages, puis Notifications, puis The Machine.

## Ouverture rapide

L’app affiche immédiatement vos dernières tâches, puis les met à jour. Cette copie reste sur l’appareil, chiffrée, pendant 7 jours maximum, et est supprimée lorsque vous vous déconnectez.

## Hors ligne et Wi-Fi instable

Dans un avion ou un train, le tableau de bord continue de fonctionner. Une barre en haut indique **Hors ligne** et la date de dernière mise à jour des informations affichées. Vos tâches, leurs chats, l’Agenda et les listes Graph s’ouvrent depuis l’appareil.

- **Mettre en attente**, **Pas nécessaire**, **Marquer comme fait**, **Rouvrir** et les messages de chat envoyés à The Machine restent en attente sur l’appareil, avec l’option **Annuler**. Ils sont envoyés automatiquement dès que vous êtes de nouveau en ligne.
- Les messages destinés à d’autres personnes ne sont jamais mis en attente : renvoyez-les une fois de retour en ligne.
- Le texte saisi dans un chat reste sur l’appareil jusqu’à son envoi, même après avoir rechargé la page.
- L’app réessaie automatiquement. **Essayer maintenant** relance la tentative immédiatement.
- Votre Machine personnelle est accessible via Tailscale, et un téléphone peut désactiver Tailscale en arrière-plan. Si votre Machine n’est pas accessible de cette façon, la barre indique **Tailscale est peut-être désactivé sur cet appareil**. Sur un téléphone, **Ouvrir Tailscale** ouvre l’app (ou sa page dans la boutique) pour vous permettre de la réactiver.
- Une Machine très sollicitée peut mettre un certain temps à répondre. L’app indique alors **Votre Machine tarde à répondre** et conserve les informations affichées. Cela ne signifie pas que vous êtes hors ligne.

## Autres appareils

Connectez-vous de la même façon sur chaque appareil. Sur une Machine hébergée, une clé d’accès par appareil accélère la connexion : dans **Paramètres** › **Compte**, appuyez sur **Gérer** à côté de Connexion. Vous pouvez aussi y renommer ou supprimer une clé d’accès, vous déconnecter de l’app sur un appareil et supprimer un téléphone qui reçoit des notifications.

Pour utiliser les notifications de votre téléphone Android comme source, consultez [Notifications Android](android.md).
