---
title: Historique de navigation
area: connections
summary: Les pages que vous consultez et vos recherches Google, via l’extension de navigateur de The Machine. À titre de contexte uniquement.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 8b0e59b2c86bae17
---
## Ce qui est lu

L’adresse et le titre de chaque page consultée dans un navigateur avec l’extension de The Machine, l’heure de la visite et les mots de vos recherches Google. Le contenu des pages n’est jamais lu.

Les éléments suivants sont exclus :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, sauf les mots de vos recherches Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, à un code ou à un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, ainsi que les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, et les adresses locales.
- Les pages de facturation, de facture, de paiement et de validation de commande de tous les sites : seul le site est enregistré, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez et toutes les pages consultées pendant la mise en pause.

Ces filtres font de leur mieux, mais certains éléments privés peuvent leur échapper. Dans ce cas, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également enregistrées. Désactivez **Inclure les visites de mes autres appareils synchronisées par ce navigateur** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est enregistrée qu’une fois.

À la connexion, les 7 derniers jours sont d’abord importés, puis les nouvelles visites sont ajoutées toutes les quelques minutes.

## Ce qui en est fait

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, dans les fonctions Poser une question et Discuter, et nulle part ailleurs. Elles ne créent jamais de tâche ni de récapitulatif, et aucune tâche en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous forme chiffrée, jusqu’à ce que vous les supprimiez : avec **Retirer** dans l’extension, ou en les supprimant de l’historique de votre navigateur (voir ci-dessous). Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Votre Machine ne les utilise avec le fournisseur d’IA de votre choix que lorsque vous effectuez une recherche, posez une question ou discutez. Elles ne sont jamais envoyées dans le Graph partagé de votre équipe ou dans un Fleet Travail, à votre famille ou à vos amis, ni à une IA connectée. Elles ne figurent pas dans l’export Knowledge ni lors d’un transfert vers une autre Machine : connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est personnel. Si vous naviguez pour le travail, passez-le en mode Travail sur sa fiche.

## Ce que l’extension peut faire

Rien dans votre navigateur. Elle ne fait que lire votre historique.

## Connecter l’extension

1. Installez l’extension de navigateur de The Machine dans Chrome, Edge ou Firefox (tant qu’elle n’est pas disponible dans la boutique, consultez « Avant sa mise en ligne dans la boutique » ci-dessous). La première page indique ce qu’elle lit. Rien n’est lu avant votre accord. Ce n’est qu’ensuite qu’elle demande à votre navigateur l’accès à l’historique.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur envoie les données à une seule Machine. Pour changer de Machine, déconnectez d’abord l’extension.

Une Machine installée sur votre ordinateur nécessite une adresse `https`. L’extension demande l’accès à cette adresse au moment de la connexion.

## Avant sa mise en ligne dans la boutique

Tant que l’extension n’est pas dans le Chrome Web Store, installez-la manuellement dans Chrome ou Edge :

1. Téléchargez `the-machine-browser-extension-<version>.zip` depuis la dernière version publiée sur [GitHub](https://github.com/Salesflare/TheMachine/releases), puis décompressez le fichier.
2. Ouvrez `chrome://extensions` (dans Edge, `edge://extensions`), puis activez **Mode développeur**.
3. Cliquez sur **Charger l’extension non empaquetée** et sélectionnez le dossier décompressé.

L’extension ne se met pas à jour automatiquement. Passez à la version de la boutique dès sa mise en ligne. Firefox n’installe que des extensions signées : l’extension y sera donc disponible uniquement dans la boutique.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** supprime une page de votre Machine. **Exclure le site** empêche l’envoi des pages de ce site à l’avenir. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées.

Quand vous supprimez l’historique de votre navigateur, les mêmes pages sont également supprimées de votre Machine et ne réapparaissent jamais, même après une nouvelle connexion. Une visite ultérieure de la page est bien enregistrée. La suppression de tout l’historique l’efface également de votre Machine.

## Supprimer un navigateur

Dans le tableau de bord : ouvrez **Connexions**, puis Historique de navigation, et cliquez sur **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées restent sur votre Machine.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous en informe et réessaie automatiquement. Déconnecter l’historique de navigation depuis sa fiche déconnecte tous les navigateurs. C’est également le cas si vous restaurez votre Machine à partir d’une sauvegarde : reconnectez chaque navigateur.
