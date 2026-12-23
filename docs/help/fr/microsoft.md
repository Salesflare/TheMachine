---
title: Microsoft Outlook et Agenda
area: connections
summary: E-mails et réunions Outlook, pour Microsoft 365 et Outlook.com. Un e-mail est envoyé uniquement après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## Ce qu’elle lit

- **Outlook** : tous vos e-mails, ceux des 7 derniers jours au moment de la connexion, puis tous les nouveaux.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft signale au service d’hébergement que votre boîte de réception contient de nouveaux e-mails, sans leur transmettre aucun contenu. Le service d’hébergement demande alors à votre Machine de vérifier. Si cette configuration n’est pas en place, votre Machine vérifie toutes les 5 minutes.

Les e-mails du dossier Autres et les newsletters sont d’abord parcourus rapidement : expéditeur, objet et quelques mots. Si l’un d’eux est important, il est lu en entier et peut devenir une tâche.

Le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails est aussi conservé comme information, jamais comme tâche. Consultez [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut envoyer et modifier

- Un e-mail à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse propre à la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Les fichiers sont joints, jusqu’à 18 Mo au total. Si l’un d’eux ne peut pas être ajouté, rien n’est envoyé.
- Une fois la réponse confirmée par Outlook, les messages de la conversation dans la Boîte de réception sont déplacés vers le dossier En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Ils y restent jusqu’à la fin de ce délai ou jusqu’à ce que quelqu’un réponde, et ne restent jamais en attente après la date limite.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification d’Outlook. Vous ne pouvez pas modifier la réponse à ce moment-là. Si Outlook ne peut pas la confirmer, la conversation ne bouge pas et l’avertissement reste dans **Pour vous**. Vérifiez Outlook avant de réessayer. Une fois la réponse traitée, appuyez sur **Marquer comme fait**.

L’agenda n’est jamais modifié.

Une réaction emoji Gmail peut s’afficher sur un e-mail. La connexion Outlook ne permet pas d’envoyer de réactions aux e-mails.

## Photos des collègues et des contacts

Microsoft est également invité à lire les profils de base des membres de votre organisation (nom, adresse e-mail et photo), ainsi que vos contacts Outlook. Votre Machine s’en sert uniquement pour afficher les photos, les intitulés de poste et les entreprises des personnes déjà dans votre Graph, avec une limite de 200 photos par jour. Si une personne n’a pas de photo, une nouvelle vérification est faite après 30 jours.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Sans cette approbation, Outlook se connecte quand même, mais sans ces photos. Si le compte a été connecté avant cette demande, une tâche apparaît : appuyez sur **Reconnecter** ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues. La tâche concerne donc uniquement les photos des contacts.

## Connecter le compte

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft** et connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à votre administrateur Microsoft 365 (**Copier le lien**). Une fois l’approbation donnée, tout le monde dans votre organisation peut se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis admin : approuver maintenant**.

Vous pouvez aussi passer par le tableau de bord : **Connexions**, **E-mail**, sélectionnez Outlook, puis appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et l’agenda sont connectés ensemble. Après l’étape Microsoft, vous revenez dans **Connexions** sur votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** ici, ou exécutez `assistant connect outlook`.

## Si votre organisation bloque la connexion

Le message **Bloqué par votre organisation** dans Connexions signifie que les règles Microsoft de votre entreprise empêchent The Machine d’y accéder. Réessayer de se connecter ne changera rien. Demandez à votre administrateur d’autoriser l’accès. Votre Machine réessaie toutes les 15 minutes et récupère automatiquement les e-mails manquants.

Pour l’administrateur, dans Microsoft Entra :

1. Ouvrez les journaux de connexion de la personne et recherchez l’application **The Machine** dans les connexions non interactives.
2. La connexion échouée indique la stratégie d’accès conditionnel qui l’a bloquée. Autorisez l’application ou la personne dans cette stratégie.
3. Aucune stratégie n’est indiquée ? Vérifiez dans Applications d’entreprise que The Machine est activée et que la personne est autorisée à l’utiliser.

The Machine lit vos e-mails depuis son propre ordinateur ou serveur, et non depuis votre ordinateur professionnel. Une stratégie qui exige un appareil de l’entreprise ou une connexion au réseau du bureau bloque l’accès.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. Le bouton **Déconnecter ↗** dans Connexions vous y mène.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**.

## Supprimer l’accès dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion. Supprimez aussi l’accès dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
