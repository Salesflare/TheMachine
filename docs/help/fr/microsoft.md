---
title: Microsoft Outlook et Calendar
area: connections
summary: E-mails et réunions Outlook, pour Microsoft 365 et Outlook.com. Aucun e-mail n’est envoyé sans votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## Ce qu’elle lit

- **Outlook** : tous vos e-mails, ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception a reçu un nouvel e-mail, sans en transmettre le contenu, puis le service d’hébergement demande à votre Machine de vérifier. Si cette fonctionnalité n’est pas configurée, votre Machine vérifie toutes les 5 minutes.

Les e-mails du dossier Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

Elle conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme source de connaissances, jamais comme tâche. Consultez [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Après confirmation de la réponse par Outlook, les messages de la conversation qui se trouvent dans la boîte de réception sont déplacés vers un dossier En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Ils y reviennent à l’issue de ce délai ou lorsque quelqu’un répond, et ne restent jamais de côté au-delà de la date limite.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification d’Outlook. Vous ne pouvez pas modifier la réponse pendant ce temps. Si Outlook ne peut pas la confirmer, la conversation reste en place et l’avertissement reste dans **Pour vous**. Vérifiez Outlook avant de réessayer l’envoi. Une fois la réponse traitée, appuyez sur **Marquer comme fait**.

Le calendrier n’est jamais modifié.

Une réaction emoji de Gmail peut apparaître dans son e-mail. La connexion Outlook ne peut pas envoyer de réactions par e-mail.

## Photos des collègues et des contacts

Microsoft est également invité à lire les profils de base des membres de votre organisation (nom, adresse e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour afficher les photos, les intitulés de poste et les entreprises des personnes déjà présentes dans votre Graph, dans la limite de 200 photos par jour. Les profils sans photo sont vérifiés à nouveau après 30 jours.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Sans cette approbation, Outlook se connecte quand même, mais sans ces photos. Un compte connecté avant cette étape reçoit une tâche : appuyez sur **Reconnecter**, ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues, sa tâche concerne donc uniquement les photos des contacts.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à votre administrateur Microsoft 365 (**Copier le lien**). Une fois l’approbation accordée, tous les membres de votre organisation peuvent se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis l’administrateur : approuver maintenant**.

Vous pouvez aussi le faire depuis le tableau de bord : ouvrez **Connexions**, puis **E-mail**, choisissez Outlook et appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **E-mail**, choisissez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et le calendrier sont connectés ensemble. Après l’étape Microsoft, vous revenez à **Connexions** dans votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect outlook`.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**.

## Désinstaller l’application dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion, vous devez donc aussi la supprimer ici :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
