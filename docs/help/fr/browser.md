---
title: Historique de navigation
area: connections
summary: The Machine pour Chrome permet à votre Machine de naviguer dans Chrome et d’utiliser les pages que vous consultez comme contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 825b342f6bd1f8d1
---
## Ce qui est lu

L’historique de navigation est facultatif. Activez **Partager l’historique de navigation** dans les paramètres de l’extension pour le partager. L’extension lit alors l’adresse et le titre de chaque page consultée, la date de consultation et les mots de vos recherches Google. Elle ne lit jamais le contenu des pages.

Les éléments suivants sont exclus :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, à l’exception des mots de vos recherches Google et de certains identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, à un code ou à un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, ainsi que les adresses locales.
- Les pages de facturation, de facture, de paiement et de validation de commande de tous les sites : seul le site est enregistré, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites exclus et tout ce qui est consulté pendant la mise en pause.

Ces filtres sont appliqués au mieux : il est possible qu’un élément privé ne soit pas détecté. Dans ce cas, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également incluses. Désactivez **Inclure les visites de mes autres appareils synchronisées par ce navigateur** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est enregistrée qu’une fois.

Lorsque vous activez cette option, les 7 derniers jours sont d’abord envoyés, puis les nouvelles visites toutes les quelques minutes. Lorsque vous la désactivez, l’extension n’a plus accès à votre historique. Aucune visite effectuée pendant cette période n’est envoyée.

## Utilisation de l’historique

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, dans les échanges avec l’assistante et dans les discussions, et nulle part ailleurs. Elles ne créent jamais de tâche ni de vérification, et aucun processus en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous forme chiffrée, jusqu’à ce que vous les supprimiez : sélectionnez **Retirer** dans l’extension ou supprimez-les de l’historique de votre navigateur (voir ci-dessous). Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Si une mise à jour modifie la façon dont votre Machine nettoie les adresses, vos navigateurs devront se reconnecter. Chacun renverra alors les éléments qu’il a encore, jusqu’à 90 jours. Les éléments que votre navigateur ne conserve plus ne peuvent pas être récupérés.

Votre Machine transmet ces éléments au fournisseur d’IA que vous avez choisi uniquement lorsque vous effectuez une recherche ou échangez avec l’assistante.

L’historique que vous partagez reste sur votre Machine. Lorsque votre Machine navigue pour effectuer une tâche, le contenu des pages qu’elle lit est transmis à l’IA qui exécute cette tâche. Ces éléments ne sont jamais envoyés au Graph partagé de votre équipe, à un Fleet Travail, ni à votre famille ou à vos amis. Ils ne sont pas inclus dans l’exportation de la Base de connaissances ni lors d’un transfert vers une autre Machine. Connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est de type Personnel. Si vous naviguez pour le travail, changez son type en Travail sur sa fiche.

## Ce que l’extension peut faire

Votre Machine peut naviguer dans Chrome pour effectuer une tâche en utilisant votre session. Consultez la section **Navigation avec votre Machine** ci-dessous. L’historique de navigation, en lui-même, ne fait que lire.

## Connexion

1. Installez [The Machine pour Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc permettent aussi de l’installer depuis cette boutique. Elle n’est pas encore disponible dans les modules complémentaires de Firefox. La première page explique son fonctionnement. Rien ne démarre avant votre accord.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et sélectionnez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.
4. Pour partager également votre historique, activez **Partager l’historique de navigation** dans les paramètres de l’extension. Votre navigateur vous demandera alors l’autorisation d’accéder à votre historique.

Vous partagiez déjà votre historique avant que l’extension s’appelle The Machine pour Chrome ? La mise à jour vous demande une fois d’accepter sa nouvelle autorisation de navigation. Tant que vous ne l’avez pas acceptée dans la page des extensions de Chrome, celui-ci désactive l’extension. Rien n’est perdu : dès qu’elle est réactivée, elle envoie les visites effectuées pendant cette période.

Pour permettre aussi à votre Machine de naviguer dans Chrome, sélectionnez **Vérifier** dans le bouton de l’extension et donnez votre accord. Si vous l’aviez déjà connectée uniquement pour l’historique, saisissez un nouveau code, disponible dans les paramètres de l’extension sous **Connexions**. La navigation a sa propre clé : celle de l’historique ne peut pas l’activer.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur ne peut envoyer des données qu’à une seule Machine. Pour en changer, déconnectez-le d’abord.

Une Machine installée sur votre ordinateur doit utiliser une adresse `https`. Lorsque vous la connectez, l’extension demande l’autorisation d’accéder à cette adresse.

Vous l’avez installée manuellement depuis un fichier ZIP avant qu’elle soit disponible dans la boutique ? Supprimez cette copie et installez celle de la boutique : seule cette dernière se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** en supprime une de votre Machine. **Exclure le site** empêche l’envoi des prochaines visites de ce site. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées. Si votre Machine est trop ancienne pour supprimer des éléments, les paramètres indiquent « Votre Machine doit être mise à jour ». Les suppressions seront effectuées après sa mise à jour.

Lorsque vous supprimez une page de l’historique de votre navigateur, elle est également supprimée de votre Machine et ne peut pas être récupérée, même après une nouvelle connexion. Une nouvelle visite de cette page sera toutefois envoyée. La suppression de tout l’historique l’efface également de votre Machine. La suppression d’une période donnée ne se répercute pas complètement sur votre Machine : Chrome ne signale que les pages qui n’ont plus aucune visite. Après une telle suppression, utilisez **Supprimer l’historique partagé**.

Cela fonctionne lorsque **Partager l’historique de navigation** est activé. Les suppressions effectuées pendant qu’il est désactivé ne sont pas transmises à votre Machine. Supprimez alors l’historique directement sur celle-ci : ouvrez **Connexions**, sélectionnez Historique de navigation, puis **Supprimer l’historique partagé**. Toutes les visites partagées jusque-là sont supprimées et ne peuvent pas être récupérées. Les visites suivantes sont toujours envoyées.

## Navigation avec votre Machine

Lorsque votre Machine a besoin d’un site pour effectuer une tâche, elle peut utiliser Chrome avec votre session :

- Votre Machine peut lire le contenu des pages ouvertes dans ses onglets et interagir avec elles.
- Elle ouvre ses propres onglets dans une fenêtre et un groupe d’onglets intitulés **Votre Machine utilise Chrome**. Elle n’utilise que ces onglets, jamais les vôtres. Si vous faites glisser un onglet hors du groupe, vous pouvez de nouveau l’utiliser.
- Les pages qu’elle ouvre ne sont pas partagées dans votre historique. Lorsque le partage de l’historique est activé, elles sont également supprimées de l’historique de Chrome, sauf si vous les avez aussi consultées vous-même.
- Le contenu affiché dans ses onglets, comme le texte des pages, les titres, les messages et les captures d’écran, est envoyé à votre Machine pour la tâche, puis au fournisseur d’IA configuré pour cette tâche, même si le partage de l’historique est désactivé. Les adresses Web contenues dans les données du navigateur sont raccourcies. Ces données peuvent inclure tout ce que vos comptes affichent, comme des messages, des informations de santé ou des données financières.
- Dans ses onglets, les sites conservent les autorisations que vous leur avez déjà accordées dans Chrome, par exemple l’ouverture de fichiers, l’accès à votre caméra ou à votre position. Votre Machine ne peut pas utiliser le stockage des cookies de Chrome, sélectionner elle-même des fichiers sur votre ordinateur ni modifier les paramètres de Chrome. Les règles d’autorisation sont les mêmes que dans son propre navigateur.
- Votre Machine n’ouvre jamais de pages sur votre ordinateur ni sur votre réseau domestique.
- Une requête adressée à un nom public peut quand même atteindre un appareil de votre réseau avant que Chrome ne vérifie l’adresse. Les données enregistrées par un site et les processus d’arrière-plan de Chrome peuvent toujours être lus ou utilisés. Les onglets de votre Machine n’ouvrent pas de connexions WebSocket ni WebTransport.
- L’accès de l’extension aux sites doit être réglé sur **Sur tous les sites** dans Chrome. Si vous le limitez, la navigation s’arrête immédiatement et les onglets se ferment jusqu’à ce que vous rétablissiez ce réglage.
- Elle ne peut ni lire ni modifier le contenu de votre presse-papiers, même sur un site auquel vous avez accordé l’accès.
- Pendant son utilisation d’un onglet, Chrome affiche une barre indiquant que The Machine pour Chrome a commencé à déboguer ce navigateur. C’est normal. Si vous fermez cette barre, votre Machine s’arrête.
- Le badge de l’extension indique « ON ». **Arrêter** dans son bouton met fin à la navigation immédiatement : ses onglets se ferment et la tâche continue dans le navigateur de votre Machine. **L’autoriser à naviguer ici** lui en donne de nouveau la permission. **Déconnecter** et Révoquer ferment également ses onglets. Lorsque Chrome redémarre l’extension, ses onglets se ferment et la tâche continue dans une nouvelle fenêtre.
- La fenêtre ne contient que ses propres onglets. Tout autre onglet qui s’y trouve est immédiatement fermé. Faites glisser un onglet hors de la fenêtre pour le conserver : votre Machine ne l’utilisera plus.
- **Naviguer avec** dans l’extension ou sur la fiche : **Préférer cet ordinateur** utilise Chrome dès qu’il est ouvert. **Préférer ma Machine** utilise le navigateur de votre Machine et Chrome uniquement si vous le lui demandez. Si Google refuse la connexion de votre Machine, la fenêtre de connexion vous propose de réessayer dans Chrome. Pendant que votre Machine utilise Chrome pour cette tâche, toute discussion qui navigue en même temps utilise aussi Chrome.
- Les étapes d’une tâche indiquent quand elle passe d’un navigateur à l’autre.

Cette fonctionnalité est disponible dans Chrome, Edge, Brave et Arc, mais pas dans Firefox.

## Supprimer un navigateur

Dans le tableau de bord, ouvrez **Connexions**, sélectionnez Historique de navigation, puis **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà reçues restent sur votre Machine.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous le signale et réessaie automatiquement. Déconnecter l’historique de navigation sur sa fiche met fin à la connexion de tous les navigateurs. C’est également le cas si vous restaurez votre Machine à partir d’une sauvegarde : reconnectez chaque navigateur.
