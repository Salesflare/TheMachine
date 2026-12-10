---
title: Historique de navigation
area: connections
summary: The Machine pour Chrome permet à votre Machine de naviguer dans Chrome et de partager les pages que vous consultez comme contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 12ab71386ae6aa78
---
## Ce que l’extension lit

L’historique de navigation est facultatif. Activez **Partager l’historique de navigation** dans les paramètres de l’extension pour le partager. L’extension lit alors l’adresse et le titre de chaque page consultée, le moment de la visite et les mots de vos recherches Google. Elle ne lit jamais le contenu des pages.

Elle exclut :

- Les fenêtres de navigation privée et incognito.
- Tout ce qui suit un `?` dans une adresse, à l’exception des mots recherchés sur Google et de quelques identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, un code ou un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque et de paiement, ainsi que les adresses locales.
- Les pages de facturation, de facture, de paiement et de validation de commande de tous les sites : seul le site est ajouté, sans titre.
- Les titres qui contiennent un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez, ainsi que tout ce qui se passe pendant une pause.

Ces filtres font de leur mieux, mais peuvent laisser passer des informations privées. Dans ce cas, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également ajoutées. Désactivez **Inclure les visites synchronisées depuis mes autres appareils** dans les paramètres de l’extension pour n’envoyer que celles de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est ajoutée qu’une fois.

À l’activation, les 7 derniers jours sont d’abord envoyés, puis les nouvelles visites toutes les quelques minutes. Si vous désactivez l’option, l’extension n’a plus accès à votre historique. Les visites effectuées pendant cette période ne sont jamais envoyées.

## Ce qu’elle en fait

Les visites et les recherches servent de contexte : elles apparaissent dans la recherche, Ask et Talk, et nulle part ailleurs. Elles ne créent jamais de tâche ni de vérification, et aucun processus en arrière-plan ne les lit.

Elles sont conservées sur votre Machine, sous forme chiffrée, jusqu’à ce que vous les supprimiez : avec **Retirer** dans l’extension, ou en les supprimant de l’historique de votre navigateur (voir ci-dessous). Sur une Machine hébergée, elles transitent par nos serveurs dans l’UE.

Si une mise à jour change la façon dont votre Machine nettoie les adresses, vos navigateurs doivent se reconnecter. Chacun renvoie alors les données qu’il possède encore, jusqu’à 90 jours. Les données que votre navigateur ne conserve plus ne peuvent pas être récupérées.

Votre Machine utilise ces données avec le fournisseur d’IA que vous avez choisi uniquement lorsque vous effectuez une recherche, utilisez Ask ou Talk.

L’historique que vous partagez reste sur votre Machine. Quand votre Machine navigue pour effectuer une tâche, le contenu qu’elle lit sur les pages est envoyé à l’IA qui exécute cette tâche. Ces données ne sont jamais envoyées au Graph partagé de votre équipe, à une Fleet Travail, à votre famille ni à vos amis. Elles ne sont pas incluses dans l’export Knowledge ni lors d’un transfert vers une autre Machine. Connectez plutôt l’extension à la nouvelle Machine.

L’historique de navigation est Personnel. Si vous naviguez pour le travail, passez-le en mode Travail sur sa fiche.

## Ce qu’elle peut faire

Votre Machine peut naviguer dans Chrome pour effectuer une tâche, en étant connectée à vos comptes. Consultez **Navigation avec votre Machine** ci-dessous. L’historique de navigation, lui, ne fait que lire.

## Connecter l’extension

1. Installez [The Machine pour Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc peuvent aussi l’installer depuis cette boutique. Elle n’est pas encore disponible dans les modules complémentaires de Firefox. La première page explique son fonctionnement. Rien ne démarre avant que vous donniez votre accord.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.
4. Pour partager aussi votre historique, activez **Partager l’historique de navigation** dans les paramètres de l’extension. Votre navigateur vous demandera alors l’autorisation d’accéder à votre historique.

Vous avez partagé votre historique avant que l’extension s’appelle The Machine pour Chrome ? La mise à jour vous demande une fois d’accepter sa nouvelle autorisation de navigation. Tant que vous ne l’avez pas acceptée dans la page des extensions de Chrome, Chrome désactive l’extension. Rien n’est perdu : une fois réactivée, elle envoie les visites effectuées pendant cette période.

Pour permettre aussi à votre Machine de naviguer ici, appuyez sur **Vérifier** dans le bouton de l’extension et donnez votre accord. Si vous l’aviez connectée uniquement pour partager votre historique, saisissez un nouveau code depuis **Connexions**, dans les paramètres de l’extension. La navigation utilise sa propre clé. La clé de votre historique ne peut pas l’activer.

Avant la connexion, l’extension vous indique à quelle Machine votre historique sera envoyé. Un navigateur ne peut envoyer les données qu’à une seule Machine. Pour changer de Machine, déconnectez d’abord la première.

Une Machine installée sur votre ordinateur doit utiliser une adresse `https`. L’extension demande l’autorisation d’accéder à cette adresse lors de la connexion.

Vous l’avez installée manuellement depuis un fichier zip avant sa mise en ligne sur la boutique ? Supprimez cette copie et installez celle de la boutique : seule cette version se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** supprime une page de votre Machine. **Exclure le site** empêche l’envoi des pages de ce site à l’avenir. **Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées. Si votre Machine est trop ancienne pour supprimer des pages, les paramètres indiquent « Votre Machine doit être mise à jour ». Les pages seront supprimées une fois la mise à jour installée.

Quand vous supprimez une page de l’historique de votre navigateur, elle est aussi supprimée de votre Machine et ne revient jamais, même après une nouvelle connexion. Une nouvelle visite de cette page est toutefois ajoutée. Si vous effacez tout l’historique, il est également effacé de votre Machine. L’effacement d’une période ne supprime pas complètement les données de votre Machine : Chrome ne signale que les pages qui n’ont plus aucune visite. Après avoir effacé une période, utilisez **Supprimer l’historique partagé**.

Cela fonctionne lorsque **Partager l’historique de navigation** est activé. L’historique supprimé pendant que cette option est désactivée n’est pas transmis à votre Machine. Supprimez-le directement sur celle-ci : ouvrez **Connexions**, puis Historique de navigation, et sélectionnez **Supprimer l’historique partagé**. Toutes les données partagées jusque-là par vos navigateurs sont supprimées définitivement. Les visites suivantes sont toujours ajoutées.

## Navigation avec votre Machine

Quand votre Machine a besoin d’un site Web pour effectuer une tâche, elle peut utiliser Chrome en étant connectée à vos comptes :

- Votre Machine peut lire les pages des onglets qu’elle ouvre et agir sur celles-ci.
- Elle ouvre ses propres onglets, dans une fenêtre et un groupe d’onglets nommés **Votre Machine utilise Chrome**. Elle n’utilise que ces onglets, jamais les vôtres. Faites glisser un onglet hors du groupe pour le reprendre.
- Le contenu affiché dans ses onglets, comme le texte des pages, les titres, les messages et les captures d’écran, est envoyé à votre Machine pour la tâche, puis au fournisseur d’IA configuré pour cette tâche, même si le partage de l’historique est désactivé. Les adresses Web contenues dans les données du navigateur sont raccourcies. Il peut s’agir de toute information visible dans vos comptes, comme des messages ou des données médicales ou financières.
- Dans ses onglets, les sites conservent les autorisations que vous leur avez déjà accordées dans Chrome, par exemple l’accès aux fichiers qu’un site peut ouvrir, à votre caméra ou à votre position. Votre Machine ne peut pas utiliser le stockage de cookies de Chrome, choisir elle-même des fichiers sur votre ordinateur ni modifier les paramètres de Chrome. Ses règles d’autorisation sont les mêmes que dans son propre navigateur.
- Elle ne peut pas ouvrir les pages de cet ordinateur ni celles de votre réseau, comme celles de votre routeur ou de votre imprimante. Activez **Sites privés** dans les paramètres de l’extension pour l’y autoriser. Elle peut tout de même accéder aux appareils de votre réseau par leur nom public. Les données enregistrées par les sites et les processus en arrière-plan de Chrome peuvent aussi être lus ou utilisés. Lorsque l’option Sites privés est désactivée, ses onglets n’ouvrent aucune connexion WebSocket.
- L’accès aux sites de l’extension doit être réglé sur **Sur tous les sites** dans Chrome. Si vous le limitez, la navigation s’arrête immédiatement et les onglets se ferment jusqu’à ce que vous rétablissiez ce réglage.
- Elle ne peut ni lire ni modifier votre presse-papiers, même sur un site auquel vous avez donné l’autorisation.
- Lorsqu’elle utilise un onglet, Chrome affiche un bandeau indiquant que The Machine pour Chrome a commencé à déboguer ce navigateur. C’est normal. Fermez le bandeau pour arrêter votre Machine.
- Le badge de l’extension indique ON. **Arrêter** dans son bouton met fin à la navigation immédiatement : ses onglets se ferment et la tâche continue dans le navigateur de votre Machine. **La laisser naviguer ici** lui permet de reprendre. Déconnecter ou révoquer l’autorisation ferme également ses onglets. Au redémarrage de Chrome, les onglets se ferment et la tâche continue dans une nouvelle fenêtre.
- Sa fenêtre ne contient que ses propres onglets. Tout autre onglet qui s’y trouve est fermé immédiatement. Faites glisser un onglet hors de la fenêtre pour le garder : votre Machine ne l’utilisera plus.
- **Naviguer avec** dans l’extension ou sur la fiche : **Préférer cet ordinateur** utilise Chrome chaque fois qu’il est ouvert. **Préférer ma Machine** utilise le navigateur de votre Machine et ne passe à Chrome que si vous le lui demandez. Si Google refuse la connexion de votre Machine, la fenêtre de connexion vous propose d’essayer dans Chrome. Pendant que votre Machine emprunte Chrome pour cette tâche, tout chat qui navigue en même temps utilise aussi Chrome.
- Les étapes d’une tâche indiquent quand elle passe d’un navigateur à l’autre.

Cette fonctionnalité est disponible dans Chrome, Edge, Brave et Arc, mais pas dans Firefox.

## Supprimer un navigateur

Dans le tableau de bord, ouvrez **Connexions**, puis Historique de navigation, et sélectionnez **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà envoyées restent sur votre Machine.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous l’indique et réessaie automatiquement. Déconnecter Historique de navigation de sa fiche déconnecte tous les navigateurs. La restauration de votre Machine depuis une sauvegarde fait de même : reconnectez chaque navigateur.
