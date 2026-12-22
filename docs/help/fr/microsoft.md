---
title: Microsoft Outlook et Outlook Calendar
area: connections
summary: E-mails et réunions Outlook pour Microsoft 365 et Outlook.com. Les e-mails ne sont envoyés qu’après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 86c8f4ffa737780e
---
## Ce qu’elle lit

- **Outlook** : tous vos e-mails, ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception a reçu de nouveaux e-mails, sans lui transmettre leur contenu. Le service d’hébergement demande alors à votre Machine de vérifier. Si ce système n’est pas configuré, votre Machine vérifie toutes les 5 minutes.

Les e-mails dans Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

Elle conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme connaissances, jamais comme tâches. Consultez [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut envoyer et modifier

- Un e-mail créé à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte mail, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Les fichiers sont joints, jusqu’à un total de 18 Mo. Si l’un d’eux ne peut pas être ajouté, rien n’est envoyé.
- Une fois la réponse confirmée par Outlook, les messages de la conversation qui se trouvent dans la boîte de réception sont déplacés vers un dossier En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Ils y restent jusqu’à la fin de ce délai ou jusqu’à ce que quelqu’un réponde, et ne restent jamais en attente après la date limite.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification d’Outlook. Vous ne pouvez pas modifier la réponse pendant ce temps. Si Outlook ne peut pas la confirmer, la conversation reste à sa place et l’avertissement reste dans **Pour vous**. Vérifiez Outlook avant de réessayer. Une fois la réponse traitée, appuyez sur **Marquer comme fait**.

L’agenda n’est jamais modifié.

Une réaction emoji Gmail peut s’afficher dans son e-mail. La connexion Outlook ne peut pas envoyer de réactions par e-mail.

## Photos des collègues et contacts

Microsoft est également invité à lire les profils de base des personnes de votre organisation (nom, e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour afficher les photos, les intitulés de poste et les entreprises des personnes déjà présentes dans votre Graph, dans la limite de 200 photos par jour. Si une personne n’a pas de photo, une nouvelle vérification a lieu après 30 jours.

L’administrateur de votre organisation devra peut-être approuver les photos des collègues. Sans cette approbation, Outlook se connecte quand même, mais sans ces photos. Un compte connecté avant cette étape reçoit une tâche : appuyez sur **Reconnecter**, ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues, sa tâche concerne donc uniquement les photos des contacts.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande une approbation de l’administrateur, envoyez le lien à votre administrateur Microsoft 365 (**Copier le lien**). Une fois l’approbation accordée, tout le monde dans votre organisation peut se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis administrateur : approuver maintenant**.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, sélectionnez Outlook, puis appuyez sur **Se connecter avec Microsoft**. Le lien pour l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et l’agenda sont connectés ensemble. Après l’étape Microsoft, vous revenez à **Connexions** dans votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect outlook`.

## Si votre organisation bloque la connexion

Le message **Bloqué par votre organisation** dans Connexions signifie que les règles Microsoft de votre entreprise empêchent The Machine de se connecter. Réessayer ne changera rien. Demandez à votre administrateur d’autoriser la connexion. Votre Machine réessaie toutes les 15 minutes et récupère les e-mails manquants automatiquement.

Pour l’administrateur, dans Microsoft Entra :

1. Ouvrez les journaux de connexion de la personne et consultez les connexions non interactives pour l’application **The Machine**.
2. La connexion échouée indique le nom de la stratégie d’accès conditionnel qui l’a bloquée. Autorisez l’application ou la personne dans cette stratégie.
3. Aucune stratégie n’est indiquée ? Vérifiez dans Applications d’entreprise que The Machine est activée et que la personne est autorisée à l’utiliser.

The Machine lit vos e-mails depuis son propre ordinateur ou serveur, pas depuis votre ordinateur professionnel. Une stratégie qui exige un appareil d’entreprise ou une connexion au réseau de votre bureau l’en empêche.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte, sur votre page de configuration. **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**.

## Supprimer l’accès dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion. Supprimez-la aussi dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
