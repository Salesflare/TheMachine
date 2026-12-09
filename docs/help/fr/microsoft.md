---
title: Microsoft Outlook et calendrier
area: connections
summary: Vos e-mails et réunions Outlook, pour Microsoft 365 et Outlook.com. Un e-mail n’est envoyé qu’après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## Ce que lit votre Machine

- **Outlook** : tous vos e-mails des 7 derniers jours au moment de la connexion, puis tous les nouveaux.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception contient de nouveaux messages, sans lui transmettre leur contenu. Le service d’hébergement demande alors à votre Machine de vérifier. Si cette option n’est pas configurée, votre Machine vérifie toutes les 5 minutes.

Les e-mails du dossier Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

## Ce qu’elle peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Après l’envoi d’une réponse, les messages du fil sont déplacés dans un dossier En attente dans Outlook pendant quelques jours (3, sauf indication contraire dans la tâche), puis reviennent dans la boîte de réception, ou plus tôt si quelqu’un répond. Ils ne restent jamais à l’écart après la date limite de la tâche. L’écran de vérification vous l’indique avant l’envoi.

Le calendrier n’est jamais modifié.

## Photos des collègues et des contacts

Microsoft est également invité à lire les profils de base des membres de votre organisation (nom, adresse e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour afficher les photos, les intitulés de poste et les entreprises des personnes déjà présentes dans votre Graph, jusqu’à 200 photos par jour. Les profils sans photo sont vérifiés à nouveau après 30 jours.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Sans son approbation, Outlook se connecte quand même, mais sans ces photos. Un compte connecté avant cette modification reçoit une tâche : appuyez sur **Reconnecter**, ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues. La tâche concerne donc uniquement les photos des contacts.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à l’administrateur Microsoft 365 (**Copier le lien**). Une fois la demande approuvée, tous les membres de votre organisation peuvent se connecter. Si vous êtes l’administrateur, appuyez sur **Approuver maintenant en tant qu’administrateur**.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, sélectionnez Outlook, puis appuyez sur **Se connecter avec Microsoft**. Le lien pour l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et le calendrier sont connectés ensemble. Après l’étape Microsoft, vous revenez à **Connexions** dans votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** ici, ou exécutez `assistant connect outlook`.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**.

## Désinstaller l’application sur Microsoft

Microsoft ne nous permet pas de révoquer une autorisation de connexion. Vous devez donc aussi supprimer l’application dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
