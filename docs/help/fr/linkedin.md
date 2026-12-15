---
title: LinkedIn
area: connections
summary: Vos messages LinkedIn, lus dans le navigateur connecté de votre Machine. Elle ne répond qu’après votre approbation.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: e5172dc8dbd27851
---
## Ce que l’application lit

Vos messages LinkedIn. Elle les lit de temps à autre, pendant vos heures d’éveil, dans le navigateur de votre Machine, où vous êtes connecté. Elle ne marque aucun message comme lu. Les conversations archivées et les demandes de message sont également incluses, mais pas les spams.

Dans la [Boîte de réception](inbox.md), **Vu** indique le dernier message que LinkedIn signale comme lu. The Machine utilise uniquement les confirmations que LinkedIn lui transmet lors de la synchronisation habituelle. Si LinkedIn ne transmet aucune confirmation, aucun indicateur **Vu** ne s’affiche.

## Titres et entreprises

Elle met aussi à jour les titres et les entreprises de vos connexions LinkedIn déjà présentes dans votre Graph, à partir de votre liste de Connexions. Elle ne consulte pas leurs profils et n’ajoute personne. Quand le titre ou l’entreprise d’une personne change, son fil d’activité l’indique, par exemple : « Responsable commercial chez Acme, auparavant responsable des ventes chez Acme ».

Le titre vient de son titre de profil, par exemple « Responsable commercial chez Acme » ou « VP Sales and Strategy », jamais d’un slogan. Elle retrouve la personne grâce au lien de son profil, ou à son nom et à son entreprise. Si aucune entreprise n’est disponible pour comparer, le nom complet suffit à condition qu’une seule personne de votre Graph le porte. Sa page indique aussi depuis quand vous êtes en relation.

La lecture est très lente : une page à la fois, à quelques minutes d’intervalle, quelques dizaines de pages par jour, uniquement pendant la journée. Pour environ 3 000 connexions, comptez quatre jours. Si LinkedIn s’y oppose, elle s’arrête jusqu’au lendemain.

## Ce qu’elle peut envoyer

Une réponse dans la [Boîte de réception](inbox.md), ou un message que vous approuvez dans une tâche. La réponse est envoyée quand vous appuyez sur **Envoyer**, depuis la Boîte de réception comme depuis une tâche. Les réponses sont envoyées dans l’ordre, avec le navigateur connecté de votre Machine. Pendant que votre Machine lit les anciens messages, les réponses peuvent réutiliser un onglet en arrière-plan. Si LinkedIn ne confirme pas l’envoi d’une réponse, votre Machine vérifie qu’elle a bien été envoyée sans la renvoyer.

Quand un brouillon est adressé à un profil, l’aperçu d’envoi contient un lien vers l’identifiant public du destinataire, ou affiche **Profil LinkedIn** si son identifiant est inconnu.

Le message de bienvenue LinkedIn ci-dessous suit son propre calendrier une fois ses textes approuvés.

LinkedIn ne propose aucun moyen officiel de faire cela. La lecture et l’envoi occasionnel d’un message que vous avez approuvé présentent très peu de risques. En revanche, l’envoi massif ou automatisé peut entraîner le blocage d’un compte.

Les réactions apparaissent sur les messages concernés. Utilisez LinkedIn pour réagir à un message. Cette connexion ne peut pas envoyer de réactions.

## Message de bienvenue LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Elle souhaite la bienvenue aux personnes ajoutées par l’une de vos connexions, comme une étape d’inscription dans Zapier : une demande de connexion avec une note, puis un message 2 heures après son acceptation et un autre 3 jours plus tard.

1. Sur la carte LinkedIn dans **Connexions**, ouvrez **Message de bienvenue LinkedIn**, puis appuyez sur **Configurer**.
2. Rédigez la note et les deux messages. Ajoutez `first_name` entre accolades dans l’un des trois champs pour insérer le prénom de la personne. Le compteur de la note estime sa longueur avec un prénom long.
3. Définissez la limite quotidienne d’invitations. Sous **Ajoute des personnes**, choisissez la clé qui ajoute des personnes. Si vous n’avez pas de clé Read & edit, suivez les indications sous **Ajouter une clé**, dans **Paramètres**, **Applis**.
4. Appuyez sur **Approuver et activer**.

Ensuite, elle envoie ces messages automatiquement pendant vos heures de travail. Elle ignore les personnes avec qui vous êtes déjà en relation ou à qui vous avez déjà envoyé une invitation. Elle s’arrête si une personne vous écrit ou si son profil porte un autre nom. Chaque invitation et chaque message s’affichent dans Activité.

Toute modification d’un texte met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau. Careful la met également en pause, tout comme une déconnexion de votre Machine par LinkedIn ou une demande de vérification de sécurité. **Message de bienvenue LinkedIn** sur la carte indique alors que votre intervention est nécessaire et pourquoi. Vous pouvez aussi la **Mettre en pause** ou l’**Arrêter**.

La clé lance l’opération pour une personne à l’aide de l’outil `start_linkedin_welcome`, en lui transmettant `name` et `linkedin_url`.

## Séquences LinkedIn

Cette fonctionnalité n’est pas encore disponible sur toutes les Machines. Lorsqu’elle l’est, le message de bienvenue LinkedIn ci-dessus devient l’une de vos séquences, avec ses textes, ses personnes et son approbation inchangés. Une séquence envoie automatiquement à chaque personne que vous ajoutez les étapes que vous avez approuvées, dans les limites définies.

Sur la carte LinkedIn dans **Connexions**, ouvrez **Séquences LinkedIn**. Lorsqu’elle est fermée, elle indique le nombre de séquences actives ou en pause et la date du prochain envoi. Elle s’ouvre automatiquement lorsqu’une séquence nécessite votre intervention. Sinon, elle reste dans l’état où vous l’avez laissée.

Appuyez sur **Nouvelle séquence** et choisissez l’un des trois modèles :

- **Envoyer un message aux connexions existantes (2 messages)** : un message, puis un deuxième plus tard.
- **Se connecter ou envoyer un message, remercier après acceptation** : un message si vous êtes déjà en relation ; sinon, une demande de connexion avec une note, puis un remerciement dans l’heure suivant son acceptation.
- **Bienvenue aux nouveaux inscrits** : le message de bienvenue LinkedIn.

Chaque étape consiste en une invitation, une demande de connexion avec une note facultative ou un message. Elle peut s’adresser à tout le monde, uniquement aux personnes avec qui vous êtes en relation ou uniquement à celles avec qui vous ne l’êtes pas. Elle peut être envoyée immédiatement, quelques minutes, heures ou jours après l’étape précédente, ou après l’acceptation de l’invitation. Vous pouvez ajouter, retirer et réorganiser les étapes.

Ajoutez `first_name`, `name`, `company` ou `personal_line` entre accolades pour les remplacer par leur valeur. Si une valeur est inconnue pour une personne, celle-ci est ignorée et la raison s’affiche dans la liste.

Appuyez sur **Approuver et activer**. La séquence est d’abord enregistrée. Si un problème empêche son activation, la fenêtre indique ce qu’il faut corriger, au niveau du champ concerné, et vos textes restent enregistrés. Un espace réservé doit être entouré d’accolades : `first_name` sans accolades serait envoyé tel quel, il n’est donc pas accepté. Si vous fermez la fenêtre alors que des modifications ne sont pas enregistrées, une confirmation vous est demandée.

Toute modification d’un texte ou d’une étape met la séquence en pause jusqu’à ce que vous l’approuviez à nouveau.

Une limite supérieure à celle de votre compte n’est pas acceptée. Augmentez-la d’abord avec **Limites** sur la carte LinkedIn.

Sous **Personnes**, appuyez sur **Ajouter des personnes** et collez des liens de profils LinkedIn, un par ligne, ou **Importer un fichier CSV** contenant un lien, un nom et une entreprise par ligne. Vous pouvez en ajouter jusqu’à 500 à la fois. La liste indique l’étape et l’état de chaque personne. **Arrêter** met fin à la séquence d’une personne. **Retirer** la supprime de la liste.

La séquence d’une personne s’arrête si elle vous écrit, si vous lui avez déjà envoyé une invitation, si son profil est introuvable ou si vous appuyez sur **Arrêter**.

### Une phrase personnalisée

Ajoutez `personal_line` entre accolades dans une note d’invitation ou un message pour écrire un texte différent à chaque personne. Sous la note, la fenêtre indique le nombre de caractères disponibles.

La personne qui ajoute le contact rédige le texte : vous, dans un fichier CSV avec l’en-tête `link,name,company,personal_line`, ou une clé, avec chaque personne. Vous approuvez une seule fois les textes qui l’entourent. Le texte personnalisé est envoyé tel quel, sans approbation distincte.

**Personnes** affiche les messages de chaque personne tels qu’ils seront envoyés, avec son texte personnalisé en gras : d’abord la personne dont le texte est nécessaire, puis celle qui vient ensuite. Plus bas, appuyez sur **Afficher les messages**. **Modifier la ligne** permet de modifier le texte jusqu’à son envoi, sans interrompre la séquence. **Arrêter** met fin à la séquence pour cette personne. Si une personne n’a pas de texte, elle est ignorée. Appuyez sur **Rédiger une ligne** pour l’ajouter et poursuivre la séquence. Activité indique ce qui a été envoyé.

Un texte personnalisé doit tenir sur une seule ligne, contenir du texte brut et compter au maximum 300 caractères, sans espace réservé ni lien. Dans une note d’invitation, il doit respecter la limite de 200 caractères de LinkedIn, espaces compris. Cette limite est vérifiée lorsque vous l’ajoutez.

### Limites et heures d’envoi

Les **Limites** de la liste des séquences s’appliquent à l’ensemble de votre compte LinkedIn, toutes séquences confondues. Les réponses envoyées depuis la Boîte de réception sont également comptabilisées :

- Demandes de connexion : 20 par jour, 5 par heure
- Messages : 50 par jour, 10 par heure

Chaque séquence a aussi sa propre limite quotidienne et horaire pour les nouvelles personnes, qui ne peut jamais dépasser celle du compte.

Une séquence envoie les messages pendant ses heures d’envoi, vos heures de travail sauf si vous en choisissez d’autres. Les envois sont répartis régulièrement sur ces horaires pour éviter les envois groupés. Même une étape configurée pour être envoyée immédiatement attend le début de cette plage horaire. En dehors de ces heures, l’état d’une personne indique « Envoi à 09:00 ». Si une limite est atteinte, l’état indique « En attente de la limite horaire » ou « En attente de la limite quotidienne ». Aucun envoi n’est perdu. Chaque séquence indique la date prévue du prochain envoi.

### Ajouter des personnes avec votre clé API

Zapier, Make ou votre propre script peuvent ajouter des personnes avec une clé Read & edit. Créez-en une dans **Paramètres**, **Applis**, cochez-la sous **Ajouter des personnes** avec votre clé API dans la séquence, puis approuvez à nouveau. Envoyez ensuite une requête pour chaque personne :

- `POST` vers l’adresse `/mcp` de votre Machine, avec l’en-tête `Authorization: Bearer`, votre clé et `Content-Type: application/json`.
- Le corps : `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` et `personal_line` sont facultatifs. Omettez `personal_line` si les textes ne l’utilisent pas. Sinon, toute personne sans valeur correspondante est ignorée et la réponse vous l’indique.
- Ajouter deux fois la même personne ne change rien, pas même son texte personnalisé.
- Une clé peut ajouter jusqu’à 500 personnes par jour. Les personnes déjà dans la séquence ne sont pas comptabilisées. Au-delà de cette limite, la réponse indique quand l’ajout sera de nouveau possible.

`list_linkedin_sequences` renvoie les noms de vos séquences, et `needs_personal_line` renvoie des informations sur l’une d’elles si ses textes l’utilisent. Une IA connectée dans Ask peut utiliser les mêmes deux outils.

## Connecter LinkedIn

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat**, et choisissez LinkedIn.
2. Choisissez **Travail** (avec son entreprise) ou **Perso**, puis appuyez sur **Connecter**.
3. Appuyez sur **Se connecter à LinkedIn** et connectez-vous dans le navigateur de votre Machine. La connexion s’établit automatiquement une fois connecté.

Sur une Machine hébergée, vous pouvez aussi utiliser votre page de configuration sur app.themachine.computer/setup : accédez à **Autres sources**, ouvrez LinkedIn, connectez-vous quand la page vous le demande, puis appuyez sur **Connecter**. Sur votre propre ordinateur, `assistant connect linkedin` fait la même chose dans un terminal.

Un deuxième compte LinkedIn dispose de son propre navigateur. Si LinkedIn déconnecte votre Machine, consultez [Déconnexion d’un site](signed-out.md).

## Si LinkedIn demande un code

LinkedIn envoie souvent un code par e-mail lors de la première connexion de votre Machine. Saisissez-le dans la fenêtre de connexion, sous **Code**, puis appuyez sur **Se connecter**. La page reste affichée pendant la saisie.

Si LinkedIn revient au début ou si rien ne se passe pendant deux minutes, attendez une minute, puis appuyez sur **Réessayer**. Si LinkedIn affiche un contrôle anti-robot, effectuez-le dans le navigateur de votre Machine.

## Supprimer LinkedIn

- Dans le tableau de bord : ouvrez **Connexions**, puis LinkedIn, **Détails** et **Déconnecter**. La lecture s’arrête, mais les informations déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté de LinkedIn sur votre page de configuration.

## Déconnecter votre Machine de LinkedIn

Dans LinkedIn, ouvrez Paramètres, Connexion et sécurité, Où vous êtes connecté, puis déconnectez la session du navigateur de votre Machine.
