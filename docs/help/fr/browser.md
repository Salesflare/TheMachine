---
title: Historique de navigation
area: connections
summary: Les pages que vous consultez et vos recherches Google, via l’extension de navigateur de The Machine. Du contexte, rien de plus.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: fd2806f76ccce09e
---
## Ce qu’elle lit

L’adresse et le titre de chaque page consultée dans un navigateur équipé de l’extension de The Machine, la date de votre visite et les termes de vos recherches Google. Elle ne lit jamais le contenu des pages.

Elle ignore :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, sauf les termes de vos recherches Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, un code ou un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, les pages de connexion, de réinitialisation de mot de passe, d’invitation, de banque et de paiement, ainsi que les adresses locales.
- Les pages de facturation, de facture, de paiement et de commande de tous les sites : seul le site est enregistré, sans titre.
- Les titres qui contiennent un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez et tout ce qui se passe pendant la mise en pause.

Ces filtres font de leur mieux, mais ils peuvent laisser passer des éléments privés. Dans ce cas, excluez le site ou retirez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont aussi importées. Désactivez **Inclure les visites de mes autres appareils synchronisées par ce navigateur** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est importée qu’une fois.

Lors de la connexion, les visites des 7 derniers jours sont importées en premier, puis les nouvelles visites toutes les quelques minutes.

## Ce qu’elle en fait

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, quand vous posez une question ou discutez, et nulle part ailleurs. Elles ne créent jamais de tâche ni de bilan, et aucun processus en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous scellé, jusqu’à ce que vous les supprimiez : avec **Retirer** dans l’extension ou en les supprimant de l’historique de votre navigateur (voir ci-dessous). Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Votre Machine n’utilise ces données avec le fournisseur d’IA que vous avez choisi que lorsque vous faites une recherche, posez une question ou discutez. Elles ne sont jamais envoyées au Graph partagé de votre équipe, à une Fleet Travail, à votre famille ou à vos amis, ni à une IA connectée. Elles ne sont pas incluses dans l’exportation des connaissances ni lors d’un transfert vers une autre Machine. Connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est personnel. Si vous naviguez pour le travail, passez-le en mode Travail sur sa fiche.

## Ce qu’elle peut faire

Rien dans votre navigateur. Elle ne fait que lire votre historique.

## La connecter

1. Ajoutez [The Machine : Historique de navigation](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc permettent aussi de l’installer depuis le Chrome Web Store. Elle n’est pas encore disponible dans Firefox Add-ons. Sa première page indique ce qu’elle lit. Rien n’est lu avant votre accord. Ce n’est qu’ensuite qu’elle demande à votre navigateur l’accès à votre historique.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur n’envoie les données qu’à une seule Machine. Pour en changer, déconnectez d’abord l’extension.

Une Machine installée sur votre ordinateur a besoin d’une adresse `https`. L’extension vous demande l’autorisation d’accéder à cette adresse lors de la connexion.

Vous l’avez installée manuellement depuis un fichier zip avant sa mise en ligne sur le store ? Supprimez cette version et installez celle du store : seule cette version se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** en supprime une de votre Machine. **Exclure le site** empêchera désormais l’envoi des données de ce site. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées.

Lorsque vous supprimez des pages de l’historique de votre navigateur, elles sont aussi supprimées de votre Machine et ne reviennent jamais, même après une nouvelle connexion. Une visite ultérieure de la page, elle, sera importée. Si vous effacez tout l’historique, tout est aussi supprimé de votre Machine.

## Supprimer un navigateur

Dans le tableau de bord : ouvrez **Connexions**, puis Historique de navigation, et sélectionnez **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées restent sur votre Machine.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous l’indique et réessaie automatiquement. Déconnecter l’historique de navigation depuis sa fiche déconnecte tous les navigateurs. C’est aussi le cas lorsque vous restaurez votre Machine à partir d’une sauvegarde : reconnectez chaque navigateur.
