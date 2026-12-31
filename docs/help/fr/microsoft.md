---
title: Microsoft Outlook et Calendar
area: connections
summary: E-mails et réunions Outlook pour Microsoft 365 et Outlook.com. Un e-mail est envoyé uniquement après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## Ce qu’elle lit

- **Outlook** : tous vos e-mails. Les 7 derniers jours lors de la connexion, puis tous les nouveaux e-mails.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception contient de nouveaux e-mails, sans en transmettre le contenu. Le service d’hébergement demande alors à votre Machine de vérifier. Si cette option n’est pas configurée, votre Machine vérifie toutes les 5 minutes.

Les e-mails du dossier Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Quand l’un d’eux est important, il est lu en entier et peut devenir une tâche.

Elle conserve également le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme connaissances, jamais comme tâches. Consultez [Les fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Les fichiers sont joints, jusqu’à un total de 18 Mo. Si l’un d’eux ne peut pas être ajouté, rien n’est envoyé.
- Après confirmation de la réponse par Outlook, les messages de la conversation qui se trouvent dans la boîte de réception sont déplacés vers un dossier En attente pour quelques jours (3, sauf indication contraire dans la tâche). Ils reviennent ensuite ou dès que quelqu’un répond, et ne restent jamais en attente au-delà de la date limite.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification par Outlook. Vous ne pouvez pas modifier la réponse pendant ce temps. Si Outlook ne peut pas la confirmer, la conversation reste à sa place et l’avertissement reste dans **Pour vous**. Vérifiez dans Outlook avant de réessayer. Une fois la réponse traitée, appuyez sur **Marquer comme fait**.

L’agenda n’est jamais modifié.

Une réaction emoji Gmail peut s’afficher sur son e-mail. La connexion Outlook ne peut pas envoyer de réactions par e-mail.

## Photos des collègues et des contacts

La connexion demande aussi à Microsoft l’autorisation de lire les profils de base des personnes de votre organisation (nom, e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour afficher les photos, les postes et les entreprises des personnes déjà présentes dans votre Graph, avec une limite de 200 photos par jour. Une personne sans photo est vérifiée à nouveau après 30 jours.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Si ce n’est pas le cas, Outlook se connecte quand même, mais sans ces photos. Si un compte a été connecté avant cette modification, une tâche apparaît : appuyez sur **Reconnecter**, ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues. La tâche vous demande donc uniquement les photos de vos contacts.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à votre administrateur Microsoft 365 (**Copier le lien**). Une fois l’approbation accordée, chaque personne de votre organisation peut se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis l’administrateur : approuver maintenant**.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Outlook, puis appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, choisissez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et l’agenda sont connectés ensemble. Après l’étape Microsoft, vous revenez à **Connexions** dans votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect outlook`.

## Si votre organisation bloque la connexion

La mention **Bloqué par votre organisation** dans Connexions signifie que les règles Microsoft de votre entreprise empêchent The Machine de se connecter. Réessayer ne changera rien. Demandez à votre administrateur d’autoriser l’accès. Votre Machine réessaie toutes les 15 minutes et rattrape son retard automatiquement.

Pour l’administrateur, dans Microsoft Entra :

1. Ouvrez les journaux de connexion de la personne et consultez les connexions non interactives pour l’application **The Machine**.
2. La connexion échouée indique la stratégie d’accès conditionnel qui l’a bloquée. Autorisez l’application ou la personne dans cette stratégie.
3. Aucune stratégie n’est indiquée ? Vérifiez dans Applications d’entreprise que The Machine est activée et que la personne est autorisée à l’utiliser.

The Machine lit vos e-mails depuis son propre ordinateur ou serveur, pas depuis votre ordinateur professionnel. Une stratégie qui exige un appareil d’entreprise ou une connexion au réseau du bureau bloque l’accès.

## Déconnecter le compte

- Sur une Machine hébergée : ouvrez le compte dans **Connexions**, puis **Détails** et **Déconnecter**. Cela supprime les e-mails et l’agenda Outlook de ce compte.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**.

## Supprimer l’accès dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion. Vous devez donc aussi supprimer l’accès dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
