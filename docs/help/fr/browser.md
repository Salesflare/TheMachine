---
title: Historique de navigation
area: connections
summary: Les pages consultées et vos recherches Google dans le navigateur de The Machine, via son extension. Ces données servent uniquement de contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e35eb132cafc2148
---
## Données lues

L’adresse et le titre de chaque page consultée dans un navigateur équipé de l’extension The Machine, l’heure de consultation et les termes de vos recherches Google. L’extension ne lit jamais le contenu des pages.

Elle exclut :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, sauf les termes de recherche Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, un code ou un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, ainsi que les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, et les adresses locales.
- Les pages de facturation, de facture, de paiement et de validation de commande de tous les sites : seul le site est enregistré, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez, et toutes les données collectées pendant une mise en pause.

Ces filtres font de leur mieux, mais peuvent laisser passer des données privées. Dans ce cas, excluez le site ou retirez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également importées. Désactivez **Inclure les visites synchronisées par ce navigateur depuis mes autres appareils** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est importée qu’une fois.

À la connexion, l’extension importe d’abord les 7 derniers jours, puis les nouvelles visites toutes les quelques minutes.

## Utilisation des données

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, Poser une question et Discuter, et nulle part ailleurs. Elles ne créent jamais de tâche ni de récapitulatif, et aucun traitement en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous scellés, pendant un an. Si votre Machine est hébergée, elles transitent par nos serveurs dans l’UE.

Votre Machine utilise ces données avec le fournisseur d’IA que vous avez choisi, uniquement lorsque vous lancez une recherche, posez une question ou discutez. Elles ne sont jamais envoyées au Graph partagé de votre équipe ni à un Fleet Travail, à votre famille ou à vos amis, ou à une IA connectée. Elles ne sont pas incluses dans l’export des connaissances ni lors d’un transfert vers une autre Machine : connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est personnel. Si vous naviguez pour le travail, passez-le en mode Travail sur sa fiche.

## Actions possibles

Aucune action dans votre navigateur. L’extension ne fait que lire votre historique.

## Connexion

1. Installez l’extension The Machine pour Chrome, Edge ou Firefox (en attendant sa mise en ligne dans la boutique, consultez la section « Avant sa mise en ligne » ci-dessous). Sa première page indique les données qu’elle lit. Elle ne lit rien avant que vous donniez votre accord. Elle demande ensuite l’accès à votre historique de navigation.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et sélectionnez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur n’envoie les données qu’à une seule Machine. Pour changer de Machine, déconnectez d’abord l’extension.

Une Machine installée sur votre ordinateur doit avoir une adresse `https`. L’extension demande l’accès à cette adresse au moment de la connexion.

## Avant sa mise en ligne

Tant que l’extension n’est pas disponible dans le Chrome Web Store, installez-la manuellement dans Chrome ou Edge :

1. Téléchargez `the-machine-browser-extension-<version>.zip` depuis la dernière version publiée sur [GitHub](https://github.com/Salesflare/TheMachine/releases), puis décompressez le fichier.
2. Ouvrez `chrome://extensions` (dans Edge, `edge://extensions`), puis activez le mode développeur.
3. Cliquez sur Charger l’extension non empaquetée, puis sélectionnez le dossier décompressé.

L’extension ne se met pas à jour automatiquement. Passez à la version de la boutique dès qu’elle sera disponible. Firefox n’installe que des extensions signées : l’extension y sera donc disponible uniquement dans la boutique.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** supprime une page de votre Machine. **Exclure le site** empêchera l’importation des visites suivantes. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées.

Quand vous supprimez l’historique de votre navigateur, les mêmes pages sont aussi supprimées de votre Machine, et ne reviennent jamais, même après une nouvelle connexion. Une nouvelle visite de la page sera importée. Si vous effacez tout l’historique, il sera aussi entièrement supprimé de votre Machine.

## Supprimer un navigateur

Dans le tableau de bord, ouvrez **Connexions**, puis Historique de navigation, et cliquez sur **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées restent sur votre Machine.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous l’indique et réessaie automatiquement. Déconnecter l’historique de navigation depuis sa fiche déconnecte tous les navigateurs. C’est aussi le cas si vous restaurez votre Machine à partir d’une sauvegarde : reconnectez chaque navigateur.
