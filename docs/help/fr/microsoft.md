---
title: Microsoft Outlook et calendrier
area: connections
summary: E-mails et réunions Outlook, pour Microsoft 365 et Outlook.com. Un e-mail n’est envoyé qu’après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 8db2a21219893604
---
## Ce que l’assistante lit

- **Outlook** : tous vos e-mails, ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft informe le service d’hébergement que votre boîte de réception a reçu de nouveaux e-mails, sans leur transmettre leur contenu. Le service d’hébergement demande alors à votre Machine de vérifier. Si cette configuration n’est pas en place, votre Machine vérifie toutes les 5 minutes.

Les e-mails dans Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

## Ce qu’elle peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse propre à la boîte, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Après l’envoi d’une réponse, les messages de la conversation sont déplacés dans un dossier En attente dans Outlook pendant quelques jours (3, sauf indication contraire dans la tâche), puis reviennent dans la boîte de réception. Ils peuvent aussi y revenir plus tôt si quelqu’un répond. Ils ne restent jamais dans ce dossier au-delà de la date limite de la tâche. L’écran de vérification vous en informe avant l’envoi.

L’agenda n’est jamais modifié.

Une réaction emoji Gmail peut apparaître sur son e-mail. La connexion Outlook ne peut pas envoyer de réactions aux e-mails.

## Photos des collègues et des contacts

Microsoft est également invité à lire les profils de base des personnes de votre organisation (nom, e-mail et photo), ainsi que vos contacts Outlook. Votre Machine utilise ces informations uniquement pour afficher les photos, les intitulés de poste et les entreprises des personnes déjà présentes dans votre Graph, dans la limite de 200 photos par jour. Si une personne n’a pas de photo, une nouvelle vérification est effectuée après 30 jours.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Sans cette approbation, Outlook se connecte quand même, mais sans ces photos. Pour un compte déjà connecté, une tâche apparaît : appuyez sur **Reconnecter** ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues. La tâche concerne donc uniquement les photos des contacts.

## Connecter Outlook

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à votre administrateur Microsoft 365 (**Copier le lien**). Une fois l’approbation donnée, toutes les personnes de votre organisation peuvent se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis l’administrateur : approuver maintenant**.

Vous pouvez aussi accéder au tableau de bord : appuyez sur **Connexions**, puis sur **E-mail**, choisissez Outlook et appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, choisissez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et l’agenda se connectent ensemble. Après l’étape Microsoft, vous revenez dans **Connexions** sur votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect outlook`.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. Le bouton **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre ordinateur : ouvrez **Connexions**, sélectionnez le compte, appuyez sur **Détails**, puis sur **Déconnecter**.

## Désinstaller l’application sur Microsoft

Microsoft ne permet pas de révoquer une connexion. Supprimez donc aussi l’application dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
