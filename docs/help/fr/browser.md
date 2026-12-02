---
title: Historique de navigation
area: connections
summary: Les pages que vous consultez et vos recherches Google, via l’extension de navigateur de The Machine. À titre de contexte uniquement.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 213d6c607baab4f3
---
## Ce qu’elle lit

L’adresse et le titre de chaque page que vous consultez dans un navigateur avec l’extension de The Machine, l’heure de votre visite et les mots de vos recherches Google. Elle ne lit jamais le contenu des pages.

Elle ignore :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, sauf les termes de recherche Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, à un code ou à un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, ainsi que les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, et les adresses locales.
- Les pages de facturation, de facture, de paiement et de paiement final de tous les sites : seul le site est enregistré, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez, et tout ce qui se passe pendant une pause.

Ces filtres font de leur mieux, mais peuvent laisser passer des informations privées. Dans ce cas, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également enregistrées. Désactivez **Inclure les visites des autres appareils synchronisés par ce navigateur** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est enregistrée qu’une fois.

À la connexion, les 7 derniers jours sont importés, puis les nouvelles visites toutes les quelques minutes.

## Ce qu’elle en fait

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, Ask et Talk, et nulle part ailleurs. Elles ne créent jamais de tâche ni de récapitulatif, et aucun traitement en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous forme chiffrée, pendant un an. Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Votre Machine les utilise avec le fournisseur d’IA que vous avez choisi uniquement lorsque vous faites une recherche, utilisez Ask ou Talk. Elles ne sont jamais envoyées dans le Graph partagé de votre équipe, dans une Fleet Travail, ni à votre famille, à vos amis ou à une IA connectée. Elles ne figurent ni dans l’export des connaissances ni lors du transfert vers une autre Machine : connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est personnel. Si vous naviguez pour le travail, changez sa catégorie en « Professionnel » sur sa fiche.

## Ce qu’elle peut faire

Rien dans votre navigateur. Elle ne fait que lire votre historique.

## La connecter

1. Installez l’extension de navigateur de The Machine dans Chrome, Edge ou Firefox. Sa première page indique ce qu’elle lit. Elle ne lit rien avant votre accord, puis demande à votre navigateur l’accès à votre historique.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valide pendant 10 minutes et ne peut être utilisé qu’une fois.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur n’envoie les données qu’à une seule Machine. Pour changer de Machine, déconnectez d’abord l’extension.

Une Machine installée sur votre ordinateur a besoin d’une adresse `https`. L’extension vous demande l’autorisation d’accéder à cette adresse lors de la connexion.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** supprime une page de votre Machine. **Exclure le site** empêche l’envoi des visites de ce site à l’avenir. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées.

Quand vous supprimez des pages de l’historique de votre navigateur, elles sont également supprimées de votre Machine et ne réapparaissent jamais, même après une nouvelle connexion. Une visite ultérieure de la page, elle, sera enregistrée. Effacer tout l’historique l’efface aussi de votre Machine.

## Supprimer un navigateur

Dans le tableau de bord : ouvrez **Connexions**, puis Historique de navigation, et cliquez sur **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées restent.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous le signale et réessaie automatiquement. Déconnecter l’historique de navigation depuis sa fiche déconnecte tous les navigateurs. C’est également le cas si vous restaurez votre Machine à partir d’une sauvegarde : reconnectez chaque navigateur.
