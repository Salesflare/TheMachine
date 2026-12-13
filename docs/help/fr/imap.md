---
title: Autre e-mail (IMAP)
area: connections
summary: Les e-mails de tout fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f1b7e47f23568b5a
---
## Ce qu’elle lit

Votre boîte de réception et votre dossier Envoyés : les e-mails des 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails. Les nouveaux e-mails arrivent sur votre Machine en quelques secondes si votre fournisseur le permet, ce qui est le cas de la plupart d’entre eux. Sinon, ils arrivent sous 5 minutes. Les e-mails que vous envoyez sont aussi pris en compte pour qu’elle apprenne votre façon d’écrire et ce que vous avez promis. Les autres dossiers ne sont pas consultés.

Rien ne change dans votre boîte aux lettres, à part la copie des e-mails envoyés par The Machine, qui est placée dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

Elle conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme source de connaissance, jamais comme tâche. Consultez [Les fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut faire

Elle n’envoie des e-mails qu’après que vous avez appuyé sur **Envoyer**. Ils passent par le serveur de messagerie de votre fournisseur (SMTP), avec le même mot de passe. Une copie est placée dans votre dossier Envoyés. Les réponses restent dans leur fil de discussion. Votre signature est celle définie dans **Paramètres** ou, à défaut, celle qui figure à la fin de vos e-mails envoyés.

Une réaction emoji Gmail peut s’afficher sur l’e-mail concerné. IMAP ne permet pas d’envoyer de réactions aux e-mails.

## Connecter

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Appuyez sur **Connecter**.

De nombreux fournisseurs exigent un mot de passe d’application pour les applications de messagerie, plutôt que votre mot de passe habituel. Créez-en un dans les paramètres de votre compte chez votre fournisseur :

- iCloud : un mot de passe spécifique à l’application sur account.apple.com.
- Yahoo : Account security, Generate app password.
- Fastmail : Settings, Privacy and security, App passwords.
- Telenet : votre mot de passe habituel pour la messagerie Telenet.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, sous Security.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe affiché par Bridge. Cette méthode fonctionne uniquement si The Machine est sur le même ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à celui-ci.

Les réglages du serveur sont préremplis pour la plupart des fournisseurs. Le vôtre n’apparaît pas ? Ouvrez **Réglages du serveur** et saisissez les informations fournies par votre fournisseur pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le protocole de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou la messagerie Microsoft, même avec votre propre domaine ? Choisissez plutôt **Gmail** ou **Outlook**. Ces services vous permettent de vous connecter sans mot de passe. Les serveurs que vous avez saisis dans Réglages du serveur sont aussi pris en compte ici : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire le détecte et affiche **Se connecter avec Microsoft** à la place du champ de mot de passe. La page de connexion Outlook s’ouvre. Si la détection prend plus de quelques secondes, le champ de mot de passe reste disponible.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez changé ou le mot de passe d’application a été supprimé. Reconnectez le compte avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : aucun e-mail n’a été envoyé. Reconnectez le compte. Si le serveur refuse toujours le mot de passe, vérifiez le serveur SMTP dans Réglages du serveur. En attendant, The Machine ne fait que lire vos e-mails.
- **Le serveur de messagerie est injoignable** : The Machine réessaie automatiquement. Si le problème persiste, vérifiez le nom du serveur dans Réglages du serveur.
- **Le certificat du serveur de messagerie est émis pour** un autre nom : les serveurs d’hébergement partagé répondent souvent avec leur propre nom de serveur. Saisissez le nom indiqué dans Réglages du serveur. The Machine ne contourne jamais la vérification du certificat.

## Supprimer la connexion

**Connexions**, ouvrez le compte, puis **Détails** et **Déconnecter**. The Machine cesse de lire vos e-mails, mais conserve ceux qu’elle a déjà importés. Supprimez aussi le mot de passe d’application chez votre fournisseur.
