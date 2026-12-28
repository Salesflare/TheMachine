---
title: Historique de navigation
area: connections
summary: The Machine pour Chrome permet à votre Machine de naviguer dans Chrome et de partager les pages consultées comme contexte.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 75277f64ce968e87
---
## Ce que l’extension lit

L’historique de navigation est facultatif. Activez **Partager l’historique de navigation** dans les paramètres de l’extension pour le partager. L’extension lit alors l’adresse et le titre de chaque page consultée, la date de consultation et les mots de vos recherches Google. Elle ne lit jamais le contenu des pages.

Elle ignore :

- Les fenêtres de navigation privée.
- Tout ce qui suit un `?` dans une adresse, sauf les mots de vos recherches Google et certains identifiants, comme celui d’une vidéo YouTube.
- Les parties d’une adresse qui ressemblent à une clé, un code ou un long identifiant aléatoire, ainsi que tout ce qui les suit.
- Les adresses contenant un nom d’utilisateur ou un mot de passe, les pages de connexion, de mot de passe, d’invitation, de réinitialisation, de banque ou de paiement, ainsi que les adresses locales.
- Les pages de facturation, de facture, de paiement et de finalisation de commande de tous les sites. Seul le nom du site est enregistré, sans titre.
- Les titres contenant un code à usage unique.
- Les pages de votre Machine.
- Les sites que vous excluez et toute activité pendant une pause.

Ces filtres sont appliqués au mieux et peuvent laisser passer des informations privées. Si cela arrive, excluez le site ou supprimez la page.

Les visites synchronisées par votre navigateur depuis vos autres appareils, comme Chrome sur votre téléphone, sont également incluses. Désactivez **Inclure les visites de mes autres appareils synchronisées par ce navigateur** dans les paramètres de l’extension pour n’envoyer que les visites de ce navigateur. Si deux de vos navigateurs envoient la même visite, elle n’est enregistrée qu’une fois.

Lorsque vous activez cette fonction, les 7 derniers jours sont d’abord importés, puis les nouvelles visites toutes les quelques minutes. Si vous la désactivez, l’extension cesse d’accéder à votre historique. Rien de ce qui s’est passé pendant la désactivation n’est jamais envoyé.

## Ce qu’elle en fait

Les visites et les recherches ne créent jamais de tâches et ne sont jamais incluses dans les vérifications.

Elles sont conservées de façon chiffrée sur votre Machine jusqu’à ce que vous les supprimiez : avec **Retirer** dans l’extension ou en les supprimant de l’historique de votre navigateur (voir ci-dessous). Si votre Machine est hébergée, elles transitent par nos serveurs dans l’UE.

Si une mise à jour modifie la façon dont votre Machine nettoie les adresses, vos navigateurs doivent se reconnecter et renvoyer tout ce qu’ils ont encore (jusqu’à 90 jours). Les éléments que votre navigateur ne conserve plus ne peuvent pas être récupérés.

Votre Machine utilise l’historique partagé avec le fournisseur d’IA que vous avez choisi lorsque vous faites une recherche, posez une question ou parlez. Après avoir accepté la nouvelle notice de confidentialité dans l’extension de votre navigateur, elle peut aussi utiliser l’historique correspondant pour préparer des tâches en arrière-plan. Si vous ignorez la notice, le partage continue.

La préparation à partir de l’historique est activée par défaut une fois que vous avez accepté et partagé votre historique. Pour la désactiver, ouvrez Historique de navigation dans **Connexions**, puis désactivez **L’utiliser pour préparer les tâches**. Le changement s’applique à la prochaine tentative, y compris pour les tâches déjà en attente ou en cours de nouvelle tentative.

Seules les pages et les recherches correspondantes des 30 derniers jours, dans l’espace associé à la tâche, peuvent contribuer à sa préparation. Elles ne sont pas incluses dans les vérifications ni dans les brouillons. La suppression d’une page ou de l’historique partagé la retirera de la prochaine tentative.

L’historique partagé n’est pas inclus dans le Graph partagé de votre équipe, les Fleets Travail ni le partage avec votre famille et vos amis. Il n’est pas non plus inclus dans l’exportation des connaissances. Lorsque votre Machine navigue pour une tâche, le contenu des pages qu’elle lit est transmis à l’IA qui exécute cette tâche.

Si vous passez à une nouvelle Machine, les visites, les recherches et les associations de navigateurs enregistrées restent sur l’ancienne. Vos conversations et vos transcriptions vous suivent et peuvent contenir des traces de votre navigation précédente. Connectez l’extension à votre nouvelle Machine.

L’historique de navigation est Perso. Si vous naviguez pour le travail, passez-le en Travail sur sa carte.

## Ce qu’elle peut faire

Votre Machine peut naviguer dans Chrome pour une tâche, en étant connectée à vos comptes. Consultez **Navigation pour votre Machine** ci-dessous. L’historique de navigation, lui, ne fait que lire.

## La connecter

1. Ajoutez [The Machine pour Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) depuis le Chrome Web Store. Edge, Brave et Arc permettent aussi de l’installer depuis cette boutique. Elle n’est pas encore disponible dans les modules complémentaires de Firefox. Sa première page explique son fonctionnement. Rien ne démarre avant que vous donniez votre accord.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Autres**, et choisissez Historique de navigation. L’adresse de votre Machine et un code s’affichent.
3. Dans l’extension, saisissez l’adresse et le code. Le code est valable 10 minutes et ne peut être utilisé qu’une fois.
4. Pour partager aussi votre historique, activez **Partager l’historique de navigation** dans les paramètres de l’extension. Votre navigateur vous demandera alors l’autorisation d’accéder à votre historique.

Vous partagiez déjà votre historique avant que l’extension s’appelle The Machine pour Chrome ? La mise à jour vous demande une fois d’accepter sa nouvelle autorisation de navigation. Tant que vous ne l’acceptez pas dans la page des extensions de Chrome, Chrome désactive l’extension. Rien n’est perdu : une fois réactivée, elle envoie les visites effectuées pendant sa désactivation.

Pour permettre aussi à votre Machine de naviguer ici, appuyez sur **Vérifier** dans le bouton de l’extension et donnez votre accord. Vous l’aviez déjà connectée uniquement pour votre historique ? Saisissez alors un nouveau code dans les paramètres de l’extension, depuis **Connexions**. La navigation utilise sa propre clé. Celle de votre historique ne peut pas l’activer.

Avant la connexion, l’extension indique à quelle Machine votre historique sera envoyé. Un navigateur n’envoie les données qu’à une seule Machine. Pour changer de Machine, déconnectez d’abord le navigateur.

Une Machine installée sur votre ordinateur doit utiliser une adresse `https`. Lorsque vous la connectez, l’extension demande l’autorisation d’accéder à cette adresse.

Vous l’avez installée manuellement depuis un fichier zip avant qu’elle soit disponible dans la boutique ? Supprimez cette copie et installez celle de la boutique. Seule la version de la boutique se met à jour automatiquement. Associez-la ensuite de nouveau.

## Dans l’extension

Le bouton de l’extension affiche les dernières pages envoyées. **Retirer** en supprime une de votre Machine. **Exclure le site** arrête le partage depuis ce site et ses sous-domaines, et supprime toutes les visites et recherches déjà partagées, même celles qui ne figurent plus dans la liste.

**Mettre en pause** arrête la lecture jusqu’à ce que vous la réactiviez. Les visites effectuées pendant la pause ne sont jamais envoyées. Tant qu’elle est connectée, l’extension conserve les suppressions qui nécessitent une mise à jour de la Machine.

Si vous vous déconnectez ou retirez l’autorisation avant qu’une ancienne Machine ait pu supprimer un site exclu, le navigateur se déconnecte quand même. L’extension vous indique si des données antérieures peuvent encore s’y trouver. Pour les supprimer, ouvrez Historique de navigation dans **Connexions**, puis choisissez **Supprimer l’historique partagé**. Cette action supprime tout l’historique partagé.

Lorsque vous supprimez une page de l’historique de votre navigateur, elle est aussi supprimée de votre Machine et ne revient jamais, même si vous vous reconnectez. Une visite ultérieure de cette page sera bien importée. Si vous effacez tout l’historique, il est également effacé de votre Machine. L’effacement d’une période donnée ne supprime pas complètement les données de votre Machine : Chrome ne signale que les pages qui n’ont plus aucune visite. Utilisez **Supprimer l’historique partagé** après cette opération.

Cela fonctionne lorsque **Partager l’historique de navigation** est activé. L’historique que vous supprimez pendant la désactivation n’est pas transmis à votre Machine. Supprimez-le directement de votre Machine : ouvrez Historique de navigation dans **Connexions**, puis choisissez **Supprimer l’historique partagé**. Tout l’historique partagé jusque-là est supprimé et ne revient pas. Les visites ultérieures sont toujours importées.

## Navigation pour votre Machine

Lorsque votre Machine a besoin d’un site Web pour une tâche, elle peut utiliser Chrome, connectée à vos comptes :

- Votre Machine peut lire les pages des onglets qu’elle ouvre et agir sur ces pages.
- Elle ouvre ses propres onglets dans une fenêtre et un groupe d’onglets nommés **Votre Machine utilise Chrome**. Elle n’utilise que ces onglets, jamais les autres. Faites glisser un onglet hors du groupe pour le reprendre.
- Si Chrome ne peut pas préparer l’un de ces onglets pour une navigation sécurisée, il se ferme.
- Les pages qu’elle ouvre ne sont pas partagées dans votre historique. Lorsque le partage de l’historique est activé, elles sont aussi supprimées de l’historique de Chrome, sauf si vous les avez également consultées vous-même.
- Ce qu’elle voit dans ses onglets, comme le texte des pages, les titres, les messages et les captures d’écran, est envoyé à votre Machine pour la tâche, puis au fournisseur d’IA configuré pour cette tâche, même si le partage de l’historique est désactivé. Les adresses Web des données du navigateur sont raccourcies. Il peut s’agir de tout ce que vos comptes affichent, comme des messages ou des informations de santé ou financières.
- Dans ses onglets, les sites conservent les autorisations que vous leur avez déjà accordées dans Chrome, par exemple l’accès aux fichiers qu’un site peut ouvrir, à votre caméra ou à votre position. Elle ne peut pas utiliser le magasin de cookies de Chrome, choisir elle-même des fichiers sur votre ordinateur ni modifier les paramètres de Chrome. Ses règles d’autorisation sont les mêmes que dans son propre navigateur.
- Votre Machine n’ouvre jamais de pages sur votre ordinateur ni sur votre réseau domestique.
- Une demande adressée à un nom public peut tout de même atteindre un appareil de votre réseau avant que Chrome ne vérifie l’adresse. Les données enregistrées par un site et ses tâches en arrière-plan dans Chrome peuvent toujours être lues ou utilisées. Les onglets de votre Machine n’ouvrent pas de connexions WebSockets ou WebTransport.
- L’accès aux sites de l’extension doit être réglé sur **Sur tous les sites** dans Chrome. Si vous le limitez, la navigation s’arrête immédiatement et ses onglets se ferment jusqu’à ce que vous rétablissiez ce réglage.
- Elle ne peut pas lire ni modifier votre presse-papiers, même sur un site auquel vous avez accordé l’accès.
- Lorsqu’elle utilise un onglet, Chrome affiche une barre indiquant que The Machine pour Chrome a commencé à déboguer ce navigateur. C’est normal. Fermez la barre pour arrêter votre Machine.
- Le badge de l’extension indique ON. **Arrêter** dans son bouton arrête la navigation immédiatement : ses onglets se ferment et la tâche se poursuit dans le navigateur de votre Machine. **Autoriser la navigation ici** la réactive. La déconnexion et le retrait de l’autorisation ferment également ses onglets. Lorsque Chrome redémarre l’extension, ses onglets se ferment et la tâche continue dans une nouvelle fenêtre.
- Sa fenêtre ne contient que ses propres onglets. Tout autre onglet qui s’y trouve se ferme immédiatement. Faites glisser un onglet hors de la fenêtre pour le garder. Votre Machine ne l’utilisera plus.
- **Naviguer avec** dans l’extension ou sur la carte : **Préférer cet ordinateur** utilise Chrome dès qu’il est ouvert. **Préférer ma Machine** utilise le navigateur de votre Machine et ne passe par Chrome que si vous le demandez. Si Google refuse la connexion de votre Machine, la fenêtre de connexion vous propose d’essayer dans Chrome. Pendant que Chrome est utilisé pour cette tâche, tout chat qui navigue en même temps l’utilise aussi.
- Les étapes d’une tâche indiquent quand elle passe d’un navigateur à l’autre.

Cette fonction marche dans Chrome, Edge, Brave et Arc, mais pas dans Firefox.

## Supprimer un navigateur

Dans le tableau de bord, ouvrez **Connexions**, puis Historique de navigation, et choisissez **Retirer** à côté du navigateur. L’envoi s’arrête immédiatement. Les données déjà importées restent.

Dans l’extension, **Déconnecter** fait la même chose depuis le navigateur. Si votre Machine est inaccessible, l’extension vous l’indique et réessaie automatiquement. La déconnexion d’Historique de navigation depuis sa carte déconnecte tous les navigateurs. La restauration de votre Machine à partir d’une sauvegarde les déconnecte aussi. Reconnectez chaque navigateur.
