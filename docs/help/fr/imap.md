---
title: Autre e-mail (IMAP)
area: connections
summary: Les e-mails de tout fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f2c704a3ee11c221
---
## Ce que la connexion lit

Votre boîte de réception et votre dossier Envoyés : les 7 derniers jours à la connexion, puis tous les nouveaux e-mails. Les nouveaux e-mails arrivent dans votre Machine en quelques secondes si votre fournisseur le permet, ce qui est le cas de la plupart d’entre eux. Sinon, comptez jusqu’à 5 minutes. Les e-mails que vous envoyez sont aussi pris en compte : votre assistante apprend ainsi votre façon d’écrire et les promesses que vous avez faites. Les autres dossiers ne sont pas lus.

Rien n’est modifié dans votre boîte mail, à part une copie de ce que The Machine envoie, dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

Le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails est aussi conservé comme connaissance, jamais comme tâche. Consultez l’article [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce que la connexion permet

The Machine envoie des e-mails uniquement avec votre approbation, via le serveur de messagerie de votre fournisseur (SMTP), avec le même mot de passe. Une copie est enregistrée dans votre dossier Envoyés. Les réponses restent dans le fil de discussion, et votre signature est celle définie dans Paramètres, ou, à défaut, celle qui apparaît à la fin de vos e-mails envoyés.

Une réaction emoji de Gmail peut apparaître sur l’e-mail correspondant. IMAP ne permet pas d’envoyer des réactions aux e-mails.

## Connecter la messagerie

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Appuyez sur **Connecter**.

De nombreux fournisseurs exigent un mot de passe d’application pour les applications de messagerie, et non votre mot de passe habituel. Créez-en un dans les paramètres de votre compte chez votre fournisseur :

- iCloud : un mot de passe spécifique à l’application sur account.apple.com.
- Yahoo : Sécurité du compte, Générer un mot de passe d’application.
- Fastmail : Settings, Privacy and security, App passwords.
- Telenet : votre mot de passe habituel pour la messagerie Telenet.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, dans Security.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe affiché par Bridge. Cela fonctionne uniquement si The Machine se trouve sur ce même ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à celui-ci.

Les réglages du serveur sont préremplis pour la plupart des fournisseurs. Vous ne trouvez pas le vôtre ? Ouvrez **Réglages du serveur** et saisissez les informations fournies par votre fournisseur pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le protocole de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou la messagerie Microsoft, même avec votre propre domaine ? Choisissez plutôt **Gmail** ou **Outlook**. La connexion se fait sans mot de passe. Les serveurs saisis dans **Réglages du serveur** sont aussi proposés ici : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire le détecte et affiche **Se connecter avec Microsoft** à la place du champ de mot de passe. La page de connexion Outlook s’ouvre. Si l’adresse n’est pas détectée en quelques secondes, le formulaire de mot de passe reste affiché.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez changé ou le mot de passe d’application a été supprimé. Reconnectez la messagerie avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : aucun e-mail n’a été envoyé. Reconnectez la messagerie. Si le refus persiste, vérifiez le serveur SMTP dans **Réglages du serveur**. En attendant, la messagerie ne fait que lire les e-mails.
- **Le serveur de messagerie est injoignable** : The Machine réessaie automatiquement. Si le problème persiste, vérifiez le nom du serveur dans **Réglages du serveur**.
- **Le certificat du serveur de messagerie correspond à** un autre nom : c’est fréquent avec l’hébergement mutualisé, qui répond souvent avec le nom de son propre serveur. Saisissez le nom indiqué dans **Réglages du serveur**. The Machine ne contourne jamais la vérification du certificat.

## Supprimer la connexion

**Connexions**, ouvrez le compte, puis **Détails** et **Déconnecter**. La messagerie cesse d’être lue, mais les données déjà importées sont conservées. Supprimez aussi le mot de passe d’application chez votre fournisseur.
