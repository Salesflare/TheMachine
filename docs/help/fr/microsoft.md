---
title: Microsoft Outlook et Agenda
area: connections
summary: E-mails et réunions Outlook, pour Microsoft 365 et Outlook.com. Les e-mails ne sont envoyés qu’après votre approbation.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 4c7e37514a2e0251
---
## Ce qu’elle lit

- **Outlook** : tous vos e-mails des 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails.
- **Outlook Calendar** : vos réunions, en lecture seule.

Les nouveaux e-mails arrivent généralement en moins d’une minute : Microsoft indique au service d’hébergement que votre boîte de réception contient de nouveaux e-mails, sans leur transmettre leur contenu. Le service d’hébergement indique ensuite à votre Machine de vérifier. Si cette configuration n’est pas en place, votre Machine vérifie toutes les 5 minutes.

Les e-mails du dossier Autres et les newsletters font d’abord l’objet d’un examen rapide : expéditeur, objet et quelques mots. Si un e-mail est important, elle le lit en entier et peut en faire une tâche.

Elle conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme informations de référence, jamais comme tâches. Consultez [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut envoyer et modifier

- Un e-mail créé à partir d’une tâche, uniquement après votre approbation. Il est envoyé depuis l’adresse de la boîte aux lettres, et non depuis un alias.
- Une réponse est ajoutée à la conversation Outlook de l’e-mail auquel elle répond.
- Les fichiers sont joints, dans la limite de 18 Mo au total. Si l’un d’eux ne peut pas être ajouté, rien n’est envoyé.
- Une fois la réponse confirmée par Outlook, les messages de la conversation présents dans la boîte de réception sont déplacés dans un dossier En attente pendant quelques jours (3, sauf indication contraire dans la tâche). Ils y restent jusqu’à la fin de cette période ou jusqu’à ce que quelqu’un réponde, et ne sont jamais masqués au-delà de la date limite.
- La tâche reste dans **Pour vous** et affiche **Envoi…** pendant la vérification d’Outlook. Vous ne pouvez pas modifier la réponse pendant ce temps. Si Outlook ne peut pas la confirmer, la conversation reste à sa place et l’avertissement reste dans **Pour vous**. Vérifiez Outlook avant de réessayer. Une fois la réponse traitée, appuyez sur **Marquer comme fait**.

L’agenda n’est jamais modifié.

Une réaction emoji Gmail peut apparaître sur l’e-mail concerné. La connexion Outlook ne permet pas d’envoyer de réactions aux e-mails.

## Photos des collègues et des contacts

Microsoft est également invité à lire les profils de base des personnes de votre organisation (nom, adresse e-mail et photo), ainsi que vos contacts Outlook. Votre Machine les utilise uniquement pour ajouter des photos, des intitulés de poste et des entreprises aux personnes déjà présentes dans votre Graph, dans la limite de 200 photos par jour. Une nouvelle vérification est effectuée après 30 jours pour les personnes sans photo.

L’administrateur de votre organisation devra peut-être approuver l’accès aux photos des collègues. Sans cette approbation, Outlook se connecte quand même, mais sans ces photos. Pour un compte connecté avant cette étape, une seule tâche apparaît : appuyez sur **Reconnecter** ou sur **Pas nécessaire** pour la fermer définitivement. Un compte personnel (Outlook.com, Hotmail) n’a pas de collègues : la tâche concerne uniquement les photos des contacts.

## Connecter Outlook

Sur une Machine hébergée :

1. Ouvrez votre page de configuration à l’adresse app.themachine.computer/setup.
2. Appuyez sur **Connecter Microsoft**, puis connectez-vous.
3. Si Microsoft demande l’approbation d’un administrateur, envoyez le lien à l’administrateur Microsoft 365 de votre organisation (**Copier le lien**). Une fois l’approbation accordée, tout le monde dans votre organisation peut se connecter. Si vous êtes l’administrateur, appuyez sur **Je suis l’administrateur : approuver maintenant**.

Vous pouvez aussi passer par le tableau de bord : ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Le lien destiné à l’administrateur se trouve juste sous le bouton.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **E-mail**, sélectionnez Outlook et appuyez sur **Se connecter avec Microsoft**. Les e-mails et l’agenda se connectent ensemble. Après l’étape Microsoft, vous revenez dans **Connexions** sur votre tableau de bord.

Pour les équipes informatiques qui utilisent leur propre application Microsoft Entra : ouvrez **Utiliser votre propre app** à cet endroit, ou exécutez `assistant connect outlook`.

## Si votre organisation bloque la connexion

Le message **Bloqué par votre organisation** dans Connexions signifie que les règles Microsoft de votre entreprise empêchent The Machine de se connecter. Réessayer ne changera rien. Demandez à votre administrateur d’autoriser l’accès. Votre Machine réessaie toutes les 15 minutes et rattrape son retard automatiquement.

Pour l’administrateur, dans Microsoft Entra :

1. Ouvrez les journaux de connexion de la personne et consultez les connexions non interactives de l’application **The Machine**.
2. L’échec de connexion indique la stratégie d’accès conditionnel qui a bloqué l’accès. Autorisez l’application ou la personne dans cette stratégie.
3. Aucune stratégie n’est indiquée ? Vérifiez dans Applications d’entreprise que The Machine est activée et que la personne est autorisée à l’utiliser.

The Machine lit vos e-mails depuis son propre ordinateur ou serveur, pas depuis votre ordinateur professionnel. Une stratégie qui exige un appareil d’entreprise ou une connexion au réseau de votre bureau l’en empêche.

## Déconnecter Outlook

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté du compte sur votre page de configuration. **Déconnecter ↗** dans Connexions ouvre cette page.
- Sur votre propre ordinateur : ouvrez **Connexions**, sélectionnez le compte, appuyez sur **Détails**, puis sur **Déconnecter**.

## Désinstaller l’application dans Microsoft

Microsoft ne nous permet pas de révoquer une connexion. Supprimez aussi l’application dans Microsoft :

- Compte professionnel ou scolaire : myapps.microsoft.com
- Compte personnel : account.live.com/consent/Manage
