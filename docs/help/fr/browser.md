---
title: Historique de navigation
area: connections
summary: The Machine pour Chrome permet à votre Machine de naviguer dans Chrome et de partager les pages que vous consultez comme contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 94cd1becaf24d4f1
---
## Ce que l’extension lit

L’historique de navigation est facultatif. Activez **Partager l’historique de navigation** dans les paramètres de l’extension pour le partager. L’extension lit alors l’adresse et le titre de chaque page consultée, l’heure de la visite et les mots de vos recherches Google. Elle ne lit jamais le contenu des pages.

Elle exclut :

- Les fenêtres de navigation privée et incognito.
- Tout ce qui suit un `?` dans une adresse, sauf les termes de recherche Google et quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, à un code ou à un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque ou de paiement, ainsi que les adresses locales.
- Les pages de facturation, de facture, de paiement et de validation de commande de tous les sites : seul le site est transmis, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez et tout ce qui est consulté pendant la mise en pause.

Ces filtres sont appliqués au mieux : il est possible qu’ils laissent passer des informations privées. Dans ce cas, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, par exemple Chrome sur votre téléphone, sont également transmises. Désactivez **Inclure les visites de mes autres appareils synchronisées par ce navigateur** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs transmettent la même visite, elle n’est envoyée qu’une fois.

Lorsque vous activez cette option, les 7 derniers jours sont transmis en premier, puis les nouvelles visites toutes les quelques minutes. Si vous la désactivez, l’extension n’a plus accès à votre historique. Rien de ce qui a été consulté pendant cette période ne sera envoyé.

## Comment l’historique est utilisé

Les visites et recherches ne créent jamais de tâches et ne sont pas utilisées pour les vérifications.

Elles sont conservées sur votre Machine, sous forme chiffrée, jusqu’à ce que vous les supprimiez : avec **Retirer** dans l’extension ou en les supprimant de l’historique de votre navigateur (voir ci-dessous). Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Si une mise à jour change la façon dont votre Machine nettoie les adresses, vos navigateurs doivent se reconnecter et chacun renvoie les données qu’il conserve encore, jusqu’à 90 jours. Les données que votre navigateur ne conserve plus ne peuvent pas être récupérées.

Votre Machine utilise l’historique partagé avec le fournisseur d’IA de votre choix pour la recherche, Ask et Talk. Après acceptation du nouvel avis de confidentialité dans l’extension, elle peut aussi utiliser l’historique pertinent pour préparer des tâches en arrière-plan. Si vous passez l’avis, le partage continue.

La préparation avec l’historique est activée par défaut après votre accord et le partage. Pour la désactiver, ouvrez Historique de navigation dans **Connexions**, puis désactivez **L’utiliser pour préparer les tâches**. Le changement s’applique dès la prochaine tentative, même pour les tâches en attente ou relancées.

Seules les pages et recherches pertinentes des 30 derniers jours, dans le même espace, aident à préparer la tâche. Elles restent hors des revues et des brouillons. Les pages retirées et l’historique supprimé sont écartés dès la prochaine tentative.

L’historique partagé ne rejoint ni le Graph partagé de votre équipe, ni un Fleet Travail, ni vos proches. Il est exclu de l’exportation des connaissances. Quand votre Machine navigue pour une tâche, elle envoie ce qu’elle lit à l’IA qui l’exécute.

Lors d’un transfert, les visites et recherches enregistrées et les associations des navigateurs restent sur l’ancienne Machine. Vos conversations et transcriptions sont transférées et peuvent contenir des traces de navigation. Connectez l’extension à la nouvelle Machine.

L’historique de navigation est de type Personnel. Si vous naviguez pour le travail, changez son type sur sa carte pour Travail.

## Ce que l’extension peut faire

Votre Machine peut naviguer dans Chrome pour une tâche, avec votre session ouverte. Consultez la section **Navigation avec votre Machine** ci-dessous. L’historique de navigation lui-même ne fait que lire.

## Connecter l’extension

1. Ajoutez [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc peuvent aussi l’installer depuis le Store. Elle n’est pas encore disponible dans les modules complémentaires de Firefox. Sa première page explique son fonctionnement. Rien ne démarre avant votre accord.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.
4. Pour partager également votre historique, activez **Partager l’historique de navigation** dans les paramètres de l’extension. Votre navigateur vous demande alors l’autorisation d’accéder à votre historique.

Vous partagiez déjà votre historique avant que l’extension ne s’appelle The Machine for Chrome ? La mise à jour vous demande une fois d’accepter sa nouvelle autorisation pour la navigation. Tant que vous ne l’acceptez pas dans la page des extensions de Chrome, Chrome désactive l’extension. Rien n’est perdu : une fois réactivée, elle envoie les visites effectuées pendant cette période.

Pour autoriser aussi votre Machine à naviguer dans Chrome, appuyez sur **Vérifier** dans le bouton de l’extension, puis acceptez. Si vous l’aviez connectée uniquement pour votre historique, saisissez un nouveau code depuis **Connexions** dans les paramètres de l’extension. La navigation utilise sa propre clé : celle de votre historique ne peut pas l’activer.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur n’envoie les données qu’à une seule Machine. Pour en changer, déconnectez d’abord la Machine actuelle.

Une Machine installée sur votre ordinateur doit avoir une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse lors de la connexion.

Vous l’avez installée manuellement depuis un fichier zip avant qu’elle soit disponible dans le Store ? Supprimez cette copie et installez celle du Store : seule cette dernière se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** en supprime une de votre Machine. **Exclure le site** arrête le partage du site et de ses sous-domaines et supprime toutes leurs visites et recherches déjà partagées, même celles qui ne figurent plus dans la liste.

**Mettre en pause** arrête la lecture jusqu’à la reprise. Les visites pendant la pause ne sont pas envoyées. Si votre Machine ne gère pas encore une suppression, l’extension la garde jusqu’à sa mise à jour.

Lorsque vous supprimez une page de l’historique de votre navigateur, elle est également supprimée de votre Machine et ne revient jamais, même après une nouvelle connexion. Une visite ultérieure de cette page sera transmise. L’effacement de tout l’historique la supprime aussi de votre Machine. L’effacement d’une période ne la supprime pas complètement de votre Machine : Chrome ne signale que les pages qui n’ont plus aucune visite. Utilisez **Supprimer l’historique partagé** après cet effacement.

Cela fonctionne lorsque **Partager l’historique de navigation** est activé : les données supprimées pendant qu’il est désactivé ne sont pas transmises à votre Machine. Supprimez-les directement depuis celle-ci : ouvrez **Connexions**, puis Historique de navigation, et sélectionnez **Supprimer l’historique partagé**. Toutes les données partagées jusque-là par vos navigateurs seront supprimées et ne reviendront pas. Les visites suivantes seront toujours transmises.

## Navigation avec votre Machine

Lorsque votre Machine a besoin d’un site pour une tâche, elle peut utiliser Chrome avec votre session ouverte :

- Votre Machine peut lire les pages des onglets qu’elle ouvre et y effectuer des actions.
- Elle ouvre ses propres onglets dans une fenêtre et un groupe d’onglets nommés **Votre Machine utilise Chrome**. Elle utilise uniquement ces onglets, jamais les vôtres. Faites glisser un onglet hors du groupe pour le reprendre.
- Si Chrome ne peut pas préparer l’un de ces onglets pour une navigation sécurisée, il se ferme.
- Les pages qu’elle ouvre ne sont pas partagées dans votre historique. Lorsque le partage de l’historique est activé, elles sont également retirées de l’historique de Chrome, sauf si vous les avez consultées vous-même.
- Le contenu affiché dans ses onglets, comme le texte des pages, les titres, les messages et les captures d’écran, est envoyé à votre Machine pour la tâche, puis au fournisseur d’IA configuré pour cette tâche, même si le partage de l’historique est désactivé. Les adresses Web des données du navigateur sont raccourcies. Il peut s’agir de tout ce que vos comptes affichent, comme des messages ou des informations sur votre santé ou vos finances.
- Dans ses onglets, les sites conservent les autorisations que vous leur avez déjà accordées dans Chrome, par exemple l’ouverture de fichiers, l’accès à votre caméra ou à votre position. Votre Machine ne peut pas utiliser les cookies de Chrome, sélectionner elle-même des fichiers sur votre ordinateur ni modifier les paramètres de Chrome. Ses règles d’autorisation sont les mêmes que dans son propre navigateur.
- Votre Machine n’ouvre jamais de pages sur votre ordinateur ni sur votre réseau domestique.
- Une requête vers un nom public peut tout de même atteindre un appareil de votre réseau avant que Chrome ne vérifie son adresse. Les données enregistrées par un site et les tâches d’arrière-plan de Chrome peuvent toujours être lues ou utilisées. Les onglets de votre Machine n’ouvrent pas de connexions WebSockets ni WebTransport.
- L’accès aux sites de l’extension doit être réglé sur **Sur tous les sites** dans Chrome. Si vous le limitez, la navigation s’arrête immédiatement et ses onglets se ferment jusqu’à ce que vous rétablissiez le réglage.
- Elle ne peut ni lire ni modifier votre presse-papiers, même sur un site auquel vous avez accordé l’accès.
- Pendant qu’elle utilise un onglet, Chrome affiche une barre indiquant que The Machine for Chrome a commencé à déboguer ce navigateur. C’est normal. Fermez la barre pour arrêter votre Machine.
- Le badge de l’extension indique ON. **Arrêter** dans son bouton met immédiatement fin à la navigation : ses onglets se ferment et la tâche continue dans le navigateur de votre Machine. **L’autoriser à naviguer ici** la réactive. Déconnecter l’extension et retirer l’autorisation ferme aussi ses onglets. Lorsque Chrome redémarre l’extension, ses onglets se ferment et la tâche continue dans une nouvelle fenêtre.
- Sa fenêtre ne contient que ses propres onglets. Tout autre onglet ouvert dans cette fenêtre se ferme immédiatement. Faites glisser un onglet hors de la fenêtre pour le conserver : votre Machine ne l’utilisera plus.
- **Naviguer avec** dans l’extension ou sur la carte : **Préférer cet ordinateur** utilise Chrome dès qu’il est ouvert. **Préférer ma Machine** utilise le navigateur de votre Machine et Chrome uniquement lorsque vous le demandez. Si Google refuse la connexion de votre Machine, la fenêtre de connexion vous propose d’essayer dans Chrome. Pendant qu’elle utilise Chrome pour cette tâche, tout chat qui navigue en même temps l’utilise également.
- Les étapes d’une tâche indiquent quand elle passe d’un navigateur à l’autre.

Cette fonctionnalité est disponible dans Chrome, Edge, Brave et Arc, mais pas dans Firefox.

## Supprimer un navigateur

Dans le tableau de bord : ouvrez **Connexions**, puis Historique de navigation, et sélectionnez **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà transmises restent disponibles.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous l’indique et réessaie automatiquement. Déconnecter l’historique de navigation depuis sa carte met fin à la connexion de tous les navigateurs. C’est aussi le cas lorsque vous restaurez votre Machine depuis une sauvegarde : reconnectez chaque navigateur.
