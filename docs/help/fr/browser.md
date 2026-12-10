---
title: Historique de navigation
area: connections
summary: The Machine for Chrome permet à votre Machine de naviguer dans votre Chrome et de partager les pages que vous consultez comme contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: c80495f13e023e09
---
## Ce qu’elle lit

L’historique de navigation est facultatif. Activez **Partager l’historique de navigation** dans les paramètres de l’extension pour le partager. L’extension lit alors l’adresse et le titre de chaque page que vous consultez, le moment où vous l’avez consultée et les mots de vos recherches Google. Elle ne lit jamais le contenu des pages.

Elle exclut :

- Les fenêtres de navigation privée et incognito.
- Tout ce qui suit un `?` dans une adresse, sauf les mots de vos recherches Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, à un code ou à un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, ainsi que les adresses locales.
- Les pages de facturation, de facture, de paiement et de validation de commande de tous les sites : seul le site est ajouté, sans titre.
- Les titres qui contiennent un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez, ainsi que tout ce qui se passe pendant une pause.

Ces filtres font de leur mieux, mais ils peuvent laisser passer des informations privées. Dans ce cas, excluez le site ou retirez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également ajoutées. Désactivez **Inclure les visites synchronisées depuis mes autres appareils** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Une visite envoyée par deux de vos navigateurs n’est ajoutée qu’une fois.

Lorsque vous activez cette option, les 7 derniers jours sont importés en premier, puis les nouvelles visites sont ajoutées toutes les quelques minutes. Si vous la désactivez, l’extension renonce à accéder à votre historique. Les visites effectuées pendant cette période ne sont jamais envoyées.

## Ce qu’elle en fait

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, dans Ask et dans Talk, et nulle part ailleurs. Elles ne créent jamais de tâche ou de vérification, et aucune tâche en arrière-plan ne les lit.

Elles sont conservées chiffrées sur votre Machine jusqu’à ce que vous les retiriez : avec **Retirer** dans l’extension ou en les supprimant de l’historique de votre navigateur (voir ci-dessous). Si votre Machine est hébergée, elles transitent par nos serveurs dans l’UE.

Si une mise à jour change la façon dont votre Machine nettoie les adresses, vos navigateurs doivent se reconnecter et renvoyer les visites qu’ils ont encore (jusqu’à 90 jours). Les visites que votre navigateur ne conserve plus ne peuvent pas être récupérées.

Votre Machine n’utilise ces données avec le fournisseur d’IA de votre choix que lorsque vous faites une recherche, utilisez Ask ou Talk.

L’historique que vous partagez reste sur votre Machine. Quand votre Machine navigue pour une tâche, le contenu qu’elle lit sur les pages est envoyé à l’IA qui exécute cette tâche. Ces données ne sont jamais envoyées au Graph partagé de votre équipe, à une Fleet Travail, ni à votre famille ou à vos amis. Elles ne sont pas incluses dans l’export de connaissances ni lors du transfert vers une autre Machine. Connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est de type Personnel. Si vous naviguez pour le travail, passez-le en mode Travail sur sa fiche.

## Ce qu’elle peut faire

Votre Machine peut naviguer dans votre Chrome pour une tâche, en étant connectée à votre compte. Consultez la section **Navigation pour votre Machine** ci-dessous. L’historique de navigation, lui, ne fait que lire.

## Connecter l’extension

1. Ajoutez [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc permettent aussi de l’installer depuis cette boutique. Elle n’est pas encore disponible dans Firefox Add-ons. Sa première page explique son fonctionnement. Rien ne démarre avant que vous acceptiez.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut servir qu’une fois.
4. Pour partager aussi votre historique, activez **Partager l’historique de navigation** dans les paramètres de l’extension. Votre navigateur vous demande alors l’autorisation d’accéder à votre historique.

Vous partagiez déjà votre historique avant que l’extension s’appelle The Machine for Chrome ? La mise à jour vous demande une fois d’accepter sa nouvelle autorisation de navigation. Tant que vous ne l’acceptez pas dans la page des extensions de Chrome, Chrome désactive l’extension. Rien n’est perdu : dès qu’elle est réactivée, elle envoie les visites effectuées pendant qu’elle était désactivée.

Pour permettre aussi à votre Machine de naviguer dans Chrome, appuyez sur **Vérifier** dans le bouton de l’extension et donnez votre accord. Vous l’aviez déjà connectée uniquement pour l’historique ? Saisissez alors un nouveau code provenant de **Connexions** dans les paramètres de l’extension. La navigation utilise sa propre clé. Celle de votre historique ne peut pas l’activer.

Avant la connexion, l’extension vous indique à quelle Machine votre historique sera envoyé. Un navigateur envoie les données à une seule Machine. Pour en changer, déconnectez d’abord la première.

Une Machine installée sur votre ordinateur a besoin d’une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse au moment de la connexion.

Vous l’avez chargée manuellement depuis un fichier zip avant sa mise en ligne dans la boutique ? Supprimez cette copie et installez celle de la boutique : seule cette dernière se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** supprime une page de votre Machine. **Exclure le site** empêche l’envoi des visites de ce site à partir de maintenant. **Mettre en pause** interrompt la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées. Si votre Machine est trop ancienne pour accepter les suppressions, les paramètres affichent « Votre Machine doit être mise à jour ». Les suppressions seront envoyées dès qu’elle sera à jour.

Quand vous supprimez une page de l’historique de votre navigateur, elle est aussi supprimée de votre Machine et n’y revient jamais, même après une nouvelle connexion. Une visite ultérieure de cette page sera ajoutée. Effacer tout l’historique le supprime aussi de votre Machine. Effacer une période ne supprime pas tout de votre Machine : Chrome ne signale que les pages qui n’ont plus aucune visite. Utilisez ensuite **Supprimer l’historique partagé**.

Cela fonctionne lorsque **Partager l’historique de navigation** est activé. Les pages supprimées pendant que cette option est désactivée ne sont pas retirées de votre Machine. Supprimez-les directement depuis celle-ci : **Connexions**, ouvrez Historique de navigation, puis **Supprimer l’historique partagé**. Toutes les visites partagées jusque-là par vos navigateurs sont supprimées et ne reviennent pas. Les visites ultérieures sont toujours ajoutées.

## Navigation pour votre Machine

Quand votre Machine a besoin d’un site web pour une tâche, elle peut utiliser votre Chrome, en étant connectée à votre compte :

- Votre Machine peut lire les pages des onglets qu’elle ouvre et y effectuer des actions.
- Elle ouvre ses propres onglets, dans une fenêtre et un groupe d’onglets nommés **Votre Machine utilise Chrome**. Elle utilise uniquement ces onglets, jamais les vôtres. Faites glisser un onglet hors du groupe pour le récupérer.
- Les pages qu’elle ouvre ne sont pas partagées dans votre historique. Si le partage de l’historique est activé, elles sont aussi supprimées de l’historique de Chrome, sauf si vous les avez consultées vous-même.
- Ce qu’elle voit dans ses onglets, comme le texte des pages, les titres, les messages et les captures d’écran, est envoyé à votre Machine pour la tâche, puis au fournisseur d’IA configuré pour cette tâche, même si le partage de l’historique est désactivé. Les adresses web contenues dans les données du navigateur sont raccourcies. Ces données peuvent inclure tout ce que vos comptes affichent, comme des messages ou des informations sur votre santé ou vos finances.
- Dans ses onglets, les sites conservent les autorisations que vous leur avez déjà accordées dans Chrome, par exemple l’accès aux fichiers, à votre caméra ou à votre position. Votre Machine ne peut pas utiliser le stockage de cookies de Chrome, choisir des fichiers sur votre ordinateur ni modifier les paramètres de Chrome. Les mêmes règles d’approbation que dans son propre navigateur s’appliquent.
- Elle ne peut pas ouvrir les pages de cet ordinateur ou de votre réseau local, comme celles de votre routeur ou d’une imprimante. Activez **Sites privés** dans les paramètres de l’extension pour l’y autoriser. Elle peut toutefois accéder aux appareils de votre réseau à l’aide de noms publics. Les données enregistrées par un site et ses processus en arrière-plan dans Chrome peuvent aussi être lues ou utilisées. Lorsque Sites privés est désactivé, ses onglets n’ouvrent aucune connexion WebSocket.
- L’accès de l’extension aux sites doit être réglé sur **Sur tous les sites** dans Chrome. Si vous le limitez, la navigation s’interrompt aussitôt et ses onglets se ferment jusqu’à ce que vous rétablissiez l’accès.
- Elle ne peut ni lire ni modifier votre presse-papiers, même sur un site auquel vous avez accordé l’accès.
- Pendant qu’elle utilise un onglet, Chrome affiche une barre indiquant que The Machine for Chrome a commencé à déboguer ce navigateur. C’est normal. Fermez la barre pour arrêter votre Machine.
- Le badge de l’extension indique ON. **Arrêter** dans son bouton met immédiatement fin à la navigation : ses onglets se ferment et la tâche continue dans le navigateur de votre Machine. **L’autoriser à naviguer ici** la réactive. Déconnecter ou retirer l’autorisation ferme aussi ses onglets. Lorsque Chrome redémarre l’extension, ses onglets se ferment et la tâche continue dans une nouvelle fenêtre.
- Sa fenêtre ne contient que ses propres onglets. Tout autre onglet qui s’y trouve se ferme aussitôt. Faites glisser un onglet hors de cette fenêtre pour le garder : votre Machine ne l’utilisera plus.
- **Naviguer avec** dans l’extension ou sur la fiche : **Préférer cet ordinateur** utilise votre Chrome dès qu’il est ouvert. **Préférer ma Machine** utilise le navigateur de votre Machine et ne fait appel à Chrome que si vous le demandez. Si Google refuse la connexion de votre Machine, la boîte de dialogue de connexion vous propose d’essayer dans Chrome. Tant qu’elle utilise Chrome pour cette tâche, tout chat qui navigue en même temps utilise aussi votre Chrome.
- Les étapes d’une tâche indiquent quand elle passe d’un navigateur à l’autre.

Cette fonctionnalité est disponible dans Chrome, Edge, Brave et Arc, mais pas dans Firefox.

## Supprimer un navigateur

Dans le tableau de bord : ouvrez **Connexions**, puis Historique de navigation, et cliquez sur **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées restent sur votre Machine.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est injoignable, l’extension vous l’indique et réessaie automatiquement. Déconnecter l’historique de navigation sur sa fiche met fin à la connexion de tous les navigateurs. Restaurer votre Machine à partir d’une sauvegarde fait de même : reconnectez chaque navigateur.
