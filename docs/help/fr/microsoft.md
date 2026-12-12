---
title: Microsoft Outlook et Outlook Calendar
area: connections
summary: E-mails et réunions Outlook pour Microsoft 365 et Outlook.com. Un e-mail n’est envoyé qu’après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## Ce que lit votre Machine

- **Outlook** : tous vos e-mails, ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception contient de nouveaux e-mails, sans en transmettre le contenu. Le service d’hébergement demande ensuite à votre Machine de vérifier. Si ce système n’est pas configuré, votre Machine vérifie toutes les 5 minutes.

Les e-mails du dossier Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

## Ce qu’elle peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Une fois la réponse confirmée par Outlook, les messages de la conversation dans la boîte de réception sont déplacés dans un dossier En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Ils y restent jusqu’à ce délai ou jusqu’à ce que quelqu’un réponde, et ne restent jamais en attente au-delà de l’échéance.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification d’Outlook. Vous ne pouvez pas modifier la réponse pendant ce temps. Si Outlook ne peut pas la confirmer, la conversation reste à sa place et l’avertissement reste dans **Pour vous**. Vérifiez dans Outlook avant de réessayer. Une fois la réponse traitée, appuyez sur **Marquer comme fait**.

L’agenda n’est jamais modifié.

Une réaction emoji Gmail peut apparaître sur son e-mail. La connexion Outlook ne peut pas envoyer de réactions aux e-mails.

## Photos de collègues et de contacts

Microsoft est également invité à lire les profils de base des personnes de votre organisation (nom, e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour afficher des photos, des fonctions et des entreprises associées aux personnes déjà présentes dans votre Graph, dans la limite de 200 photos par jour. Si une personne n’a pas de photo, son profil est vérifié à nouveau après 30 jours.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Sans cette approbation, Outlook se connecte quand même, mais sans ces photos. Pour un compte connecté avant cette mise à jour, une tâche apparaît : appuyez sur **Reconnecter**, ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues. La tâche concerne donc uniquement les photos des contacts.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à votre administrateur Microsoft 365 (**Copier le lien**). Une fois l’approbation donnée, toute votre organisation peut se connecter. Si vous êtes administrateur, appuyez sur **Je suis l’administrateur : approuver maintenant**.

Vous pouvez aussi passer par le tableau de bord : ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et l’agenda sont connectés ensemble. Après l’étape Microsoft, vous revenez à **Connexions** dans votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** ici, ou exécutez `assistant connect outlook`.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**.

## Supprimer l’accès dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion. Supprimez-la également dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
