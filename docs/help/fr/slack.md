---
title: Slack
area: connections
summary: Lisez les conversations Slack auxquelles vous participez et envoyez des messages en votre nom depuis la Boîte de réception.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 4d64ab169f79744d
---
## Ce que The Machine lit

Les conversations dont vous faites partie : les canaux, les canaux privés, les messages directs et les messages de groupe. Quand vous connectez Slack, The Machine lit les 7 derniers jours, puis tous les nouveaux messages. Elle ne rejoint jamais un canal et n’ouvre jamais une conversation d’elle-même. Un canal peu actif est lu environ une fois par jour. Si une tâche a besoin des messages les plus récents, The Machine les lit tout de suite.

Les messages plus anciens, datant d’environ un an, sont importés plus tard dans l’[historique](history.md), petit à petit.

Slack n’indique pas quand un ancien message reçoit une nouvelle réponse. The Machine continue de suivre les fils qu’elle connaît pendant 30 jours et repère les premières réponses aux messages de la semaine écoulée. Une réponse ultérieure n’apparaît que si elle a également été envoyée dans le canal.

Un message transféré est importé avec le nom de la personne qui l’a écrit, une publication d’application avec son contenu et un fichier partagé avec son nom. Le fichier lui-même n’est pas lu.

Les personnes apparaissent sous leur nom et les applications sous le leur, jamais sous un identifiant Slack. Si le compte Slack d’une personne a été supprimé, elle apparaît comme un ancien utilisateur Slack.

## Ce que The Machine peut envoyer

Depuis la [Boîte de réception](people.md#reply-from-the-timeline) ou une tâche, ouvrez une conversation Slack et saisissez votre message dans le champ en bas. Celui-ci indique si vous écrivez dans un fil (**Répondre dans le fil**) ou à tout le monde (**Message** et le nom de la personne ou du canal).

Les réponses dans un fil s’affichent sous le message auquel elles répondent, reliées par une ligne. Dans un canal, vous voyez leur nombre, par exemple **3 réponses**. Sélectionnez ce nombre pour les lire. Un ancien message qui reçoit une nouvelle réponse apparaît à l’endroit où cette réponse est arrivée. Une réponse également envoyée dans le canal n’apparaît qu’une fois, avec le fil auquel elle répond.

Quand vous ouvrez une réponse dans un fil, votre réponse est publiée dans ce fil. Depuis une tâche, une réponse dans un canal ou un message direct de groupe commence toujours dans le fil du message concerné. Sélectionnez **×** pour écrire plutôt dans la conversation.

Pour répondre à un autre message dans son fil, survolez-le et choisissez **Répondre dans le fil** ou, sur un téléphone, touchez le message. Le message auquel vous répondez est encadré et votre texte est conservé.

Rien n’est envoyé avant que vous appuyiez sur **Envoyer**. Dans un canal ou un message direct de groupe, Entrée ajoute une nouvelle ligne. Saisir `@name` ne déclenche pas de notification pour la personne. Saisir `@channel`, `@here` ou `@everyone` affiche un avertissement avant l’envoi. Si votre connexion ne peut pas publier ou si vous ne faites plus partie de la conversation, celle-ci est en lecture seule.

Une tâche peut tout de même rédiger un message direct à une personne. Une réponse au message Slack à l’origine de la tâche est ajoutée au fil de ce message. Le brouillon indique **Dans le fil** et attend votre approbation.

Les réactions Slack s’affichent sur les messages sous forme d’émojis. Avec une connexion à Slack, vous pouvez ajouter ou retirer vos propres réactions depuis le tableau de bord. Elles ne sont envoyées que lorsque vous appuyez dessus. Une connexion établie avant l’ajout des réactions ne comporte pas de bouton pour réagir. Sa fiche Slack affiche **Reconnecter pour ajouter des réactions**. Reconnectez-vous quand vous le souhaitez. Une connexion Slack via une clé API Maton ne peut pas envoyer de réactions.

Les émojis propres à votre espace de travail, comme `:party-blob:`, s’affichent sous forme d’images dans Chat, la Boîte de réception et les messages que vous ouvrez, y compris dans les réactions. Connectez Slack pour les importer aussi. Dans les recherches et le texte copié, leur nom s’affiche toujours.

Si vous aviez déjà connecté Slack, le premier message contenant l’un de ces émojis que vous ouvrez vous demande **Afficher les émojis propres à votre espace de travail ?** Appuyez sur **Autoriser**, puis autorisez l’accès dans Slack : vous revenez au message, où les émojis s’affichent sous forme d’images. La question ne s’affiche qu’une fois. Après avoir choisi **Non**, l’option **Autoriser les émojis** reste disponible sous Slack dans **Connexions**. Sans cette autorisation, vous voyez les noms des émojis et tout le reste fonctionne comme avant.

## The Machine dans Slack

Là où cette fonctionnalité est disponible pour votre équipe, mentionnez The Machine ou écrivez-lui dans Slack, et votre Machine répond. **Connexions**, **Chat**, **The Machine dans Slack** indique les espaces de travail où elle est présente. Le propriétaire ou un administrateur d’une Fleet Travail peut sélectionner **Ajouter à Slack**, puis **Autoriser** sur la page Slack. La fonctionnalité est proposée à certaines équipes à titre d’essai.

Si la ligne indique qu’elle ne peut pas encore lire les fichiers, sélectionnez **Autoriser l’accès aux fichiers**. Si elle indique qu’elle ne peut pas encore voir les réactions, sélectionnez **Autoriser les réactions**. Tout le reste fonctionne sans ces autorisations.

Posez-lui les mêmes questions que vous poseriez à Claude ou ChatGPT avec The Machine connectée : quelles tâches vous attendent, ce qui est prévu aujourd’hui, ce qu’une personne a écrit, ou demandez-lui de mettre une tâche en attente, de la renommer ou de la terminer. Elle utilise les mêmes outils que ces services, sur votre Machine. Toute action qui écrit ou envoie quelque chose devient une tâche, et rien n’est envoyé sans votre accord. Un bonjour, un merci ou **help** reçoit une réponse immédiate.

Dans vos messages directs avec elle, elle peut réagir à ce que vous écrivez au lieu de répondre, par exemple avec un cœur quand vous la remerciez. Cette fonctionnalité est proposée à certaines personnes à titre d’essai. Si votre équipe l’autorise, elle voit aussi les réactions que vous ajoutez à ses messages, donc un 👍 peut faire office de réponse. Elle ignore toutes les autres réactions. Voir [Réagir avec un émoji](main-chat.md#react-with-an-emoji).

Exemples et détails sur ses réponses dans un canal : [Demander à The Machine dans Slack et Telegram](ask-in-chat.md).

## Ce que The Machine conserve

Les messages qu’elle lit restent sur votre Machine tant que vous ne les supprimez pas ou ne supprimez pas la Machine. Un message de la semaine écoulée supprimé dans Slack est également supprimé ici, généralement dans la journée. Le service d’hébergement ne conserve aucune copie de vos messages ni vos identifiants de connexion Slack, et aucun modèle d’IA n’est entraîné à partir de vos données Slack. L’IA utilisée par The Machine peut se tromper. Rien n’est donc envoyé sans votre accord.

Lorsqu’un message arrive, Slack indique au service d’hébergement quelle conversation contient de nouveaux messages. Celui-ci transmet uniquement cette information à votre Machine et ne stocke rien.

## Connecter Slack

1. Ouvrez **Connexions**, puis **Chat**, **Slack** et **Se connecter avec Slack**, puis autorisez l’accès dans Slack. Si vous utilisez votre propre ordinateur, associez-le d’abord à votre compte sur themachine.computer.
2. Les nouveaux messages et les messages directs sont importés en premier : une conversation contenant un nouveau message est lue ensuite, généralement en quelques minutes. Slack limite les applications à environ une conversation lue par minute. Les messages plus anciens sont donc importés sur plusieurs heures.

Une connexion Maton existante continue de fonctionner. Ouvrez-la dans **Connexions**, puis **Chat**, et appuyez sur **Se connecter avec Slack**. Connectez-vous avec le même compte Slack dans le même espace de travail pour conserver votre historique et vos paramètres.

## Supprimer la connexion

- Dans le tableau de bord : ouvrez **Connexions**, puis Slack, **Détails** et **Déconnecter**. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de Slack sur votre page de configuration.

## Désinstaller l’application dans Slack

Si vous êtes connecté avec Slack, ouvrez la page de gestion des applications de votre espace de travail dans Slack et supprimez The Machine. Elle cesse immédiatement de lire les conversations et vous demande de vous reconnecter. Les données déjà importées sont conservées. Si vous utilisez Maton, supprimez la connexion Slack dans Maton et la clé API Maton que vous lui avez fournie. Un administrateur Slack peut également supprimer l’une ou l’autre application de l’espace de travail depuis la page de gestion des applications.
