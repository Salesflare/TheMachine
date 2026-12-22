---
title: Microsoft Outlook et Agenda
area: connections
summary: E-mails et réunions Outlook, pour Microsoft 365 et Outlook.com. Les e-mails ne sont envoyés qu’après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: e2801111e1a33fd1
---
## Ce que la connexion lit

- **Outlook** : tous vos e-mails, ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception a reçu de nouveaux e-mails, sans leur transmettre aucun contenu. Le service d’hébergement demande alors à votre Machine de vérifier. Si cette configuration n’est pas en place, votre Machine vérifie toutes les 5 minutes.

Les e-mails dans Autres et les newsletters font d’abord l’objet d’un rapide examen : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

Le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails est aussi conservé comme information, jamais comme tâche. Voir [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce que la connexion peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Les fichiers sont joints, jusqu’à 18 Mo au total. Si l’un d’eux ne peut pas être ajouté, rien n’est envoyé.
- Une fois la réponse confirmée par Outlook, les messages de la conversation dans la boîte de réception sont déplacés dans un dossier En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Ils réapparaissent à la fin de cette période ou lorsqu’une personne répond, et ne restent jamais en attente au-delà de l’échéance.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification d’Outlook. Vous ne pouvez pas modifier la réponse pendant ce temps. Si Outlook ne peut pas la confirmer, la conversation ne bouge pas et l’avertissement reste dans **Pour vous**. Vérifiez dans Outlook avant de renvoyer la réponse. Une fois celle-ci traitée, appuyez sur **Marquer comme fait**.

Le calendrier n’est jamais modifié.

Une réaction emoji Gmail peut apparaître sur son e-mail. La connexion Outlook ne peut pas envoyer de réactions aux e-mails.

## Photos des collègues et des contacts

Microsoft est également invité à lire les profils de base des membres de votre organisation (nom, adresse e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour afficher les photos, les intitulés de poste et les entreprises des personnes déjà présentes dans votre Graph, dans la limite de 200 photos par jour. Si une personne n’a pas de photo, une nouvelle vérification a lieu après 30 jours.

L’administrateur de votre organisation devra peut-être autoriser l’accès aux photos des collègues. Sans cette autorisation, Outlook se connecte quand même, mais sans ces photos. Si un compte a été connecté avant cette modification, une seule tâche s’affiche : appuyez sur **Reconnecter** ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues. La tâche concerne donc uniquement les photos des contacts.

## Connecter Outlook

Sur une Machine hébergée :

1. Ouvrez votre page de configuration sur app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à l’administrateur Microsoft 365 (**Copier le lien**). Une fois la demande approuvée, tout le monde dans votre organisation peut se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis administrateur : approuver maintenant**.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, choisissez Outlook, puis appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, choisissez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et le calendrier sont connectés ensemble. Après l’étape Microsoft, vous revenez à la section **Connexions** du tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect outlook`.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre propre ordinateur : **Connexions**, ouvrez le compte, puis **Détails** et **Déconnecter**.

## Supprimer l’accès dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion. Vous devez donc aussi supprimer l’autorisation dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
