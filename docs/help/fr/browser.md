---
title: Historique de navigation
area: connections
summary: Les pages que vous consultez et vos recherches Google, via l’extension de navigateur de The Machine. Ces données servent uniquement de contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e6667a69321ac2a6
---
## Ce qui est lu

L’adresse et le titre de chaque page consultée dans un navigateur avec l’extension de The Machine, la date de consultation et les mots de vos recherches Google. Le contenu des pages n’est jamais lu.

Les éléments suivants sont exclus :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, sauf les mots de vos recherches Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, un code ou un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, ainsi que les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, et les adresses locales.
- Les pages de facturation, de facture, de paiement et de commande de tous les sites : seul le site est enregistré, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez et tout ce qui est consulté pendant la mise en pause.

Ces filtres sont appliqués au mieux et peuvent laisser passer des éléments privés. Si cela arrive, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont aussi incluses. Désactivez **Inclure les visites synchronisées par ce navigateur depuis mes autres appareils** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est incluse qu’une fois.

Quand vous vous connectez, les 7 derniers jours sont d’abord importés, puis les nouvelles visites toutes les quelques minutes.

## Ce qu’elle en fait

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, Demander et Discuter, et nulle part ailleurs. Elles ne créent jamais de tâche ni de revue, et aucune tâche en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous scellés, jusqu’à ce que vous les supprimiez : choisissez **Retirer** dans l’extension ou supprimez-les de l’historique de votre navigateur (voir ci-dessous). Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Si une mise à jour change la façon dont votre Machine nettoie les adresses, vos navigateurs doivent se reconnecter et renvoient alors les données qu’ils ont encore (jusqu’à 90 jours). L’historique que votre navigateur ne conserve plus ne peut pas être récupéré.

Votre Machine ne les utilise avec le fournisseur d’IA de votre choix que lorsque vous lancez une recherche, Demander ou Discuter.

L’historique que vous partagez reste sur votre Machine. Quand votre Machine navigue pour une tâche, ce qu’elle lit sur les pages est envoyé à l’IA qui exécute cette tâche. Ces données ne sont jamais envoyées au Graph partagé de votre équipe, à un Fleet Travail, ni à votre famille ou vos amis. Elles ne sont pas incluses dans l’export Knowledge ni lors du transfert vers une autre Machine : connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est Personnel. Si vous naviguez pour le travail, passez-le sur Travail depuis sa fiche.

## Ce qu’elle peut faire

Rien dans votre navigateur. Elle ne fait que lire votre historique.

## La connecter

1. Ajoutez [The Machine: Browser history](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc s’y installent aussi. L’extension n’est pas encore disponible dans les modules complémentaires de Firefox. Sa première page indique ce qu’elle lit. Rien n’est lu avant votre accord, et ce n’est qu’ensuite qu’elle demande à votre navigateur l’accès à l’historique.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur n’envoie les données qu’à une seule Machine. Pour en changer, déconnectez d’abord le navigateur.

Une Machine installée sur votre ordinateur a besoin d’une adresse `https`. L’extension demande l’accès à cette adresse lors de la connexion.

Vous l’avez installée manuellement depuis un fichier ZIP avant sa mise en ligne dans la boutique ? Supprimez cette copie et installez celle de la boutique : seule cette version se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** en supprime une de votre Machine. **Exclure le site** empêche l’envoi des données de ce site à partir de maintenant. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées.

Quand vous supprimez l’historique de votre navigateur, les mêmes pages sont aussi supprimées de votre Machine et ne peuvent jamais être récupérées, même après une nouvelle connexion. Une visite ultérieure de la page sera bien importée. Si vous effacez tout l’historique, il est aussi entièrement supprimé de votre Machine.

## Supprimer un navigateur

Dans le tableau de bord, ouvrez **Connexions**, puis Historique de navigation, et choisissez **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées sont conservées.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous en informe et réessaie automatiquement. Déconnecter l’historique de navigation depuis sa fiche déconnecte tous les navigateurs. C’est aussi le cas si vous restaurez votre Machine à partir d’une sauvegarde : reconnectez chaque navigateur.
