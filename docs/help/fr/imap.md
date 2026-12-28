---
title: Autre e-mail (IMAP)
area: connections
summary: Les e-mails de tout fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## Ce qu’elle lit

Votre boîte de réception et votre dossier Envoyés : les 7 derniers jours à la connexion, puis tous les nouveaux e-mails. Les nouveaux e-mails arrivent sur votre Machine en quelques secondes si votre fournisseur le permet, comme c’est le cas pour la plupart, ou en moins de 5 minutes. Les e-mails que vous envoyez comptent aussi : elle apprend ainsi votre façon d’écrire et les promesses que vous faites. Les autres dossiers ne sont pas lus.

Rien ne change dans votre boîte mail, à part une copie des e-mails envoyés par The Machine dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

Elle conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme source de connaissances, jamais comme tâche. Consultez [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut faire

Elle envoie des e-mails uniquement avec votre accord, via le serveur de messagerie de votre fournisseur (SMTP) et avec le même mot de passe. Une copie est placée dans votre dossier Envoyés. Les réponses conservent leur fil de discussion, et votre signature est celle définie dans Paramètres ou, à défaut, celle qui figure à la fin de vos e-mails envoyés.

Une réaction emoji de Gmail peut apparaître sur son e-mail. IMAP ne permet pas d’envoyer des réactions aux e-mails.

## Connecter le compte

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Appuyez sur **Connecter**.

De nombreux fournisseurs exigent un mot de passe d’application pour les applications de messagerie, et non votre mot de passe habituel. Créez-en un dans les paramètres de votre compte chez votre fournisseur :

- iCloud : un mot de passe pour application sur account.apple.com.
- Yahoo : Sécurité du compte, Générer un mot de passe d’application.
- Fastmail : Paramètres, Confidentialité et sécurité, Mots de passe d’application.
- Telenet : votre mot de passe de messagerie Telenet habituel.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, sous Sécurité.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe indiqué par Bridge. Cela fonctionne uniquement avec The Machine sur cet ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à celui-ci.

Les réglages du serveur sont préremplis pour la plupart des fournisseurs. Vous ne trouvez pas les vôtres ? Ouvrez **Réglages du serveur** et saisissez les paramètres fournis par votre fournisseur pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le type de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou la messagerie Microsoft, y compris avec votre propre domaine ? Choisissez plutôt **Gmail** ou **Outlook**. La connexion se fait sans mot de passe. Si vous saisissez leurs serveurs dans Réglages du serveur, vous arrivez aussi à cette connexion : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire l’indique et affiche **Se connecter avec Microsoft** à la place du mot de passe. Cela ouvre la page de connexion Outlook. Si l’adresse n’est pas reconnue en quelques secondes, le formulaire du mot de passe reste affiché.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez changé ou le mot de passe d’application a été supprimé. Reconnectez le compte avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : aucun e-mail n’a été envoyé. Reconnectez le compte. Si le serveur refuse toujours le mot de passe, vérifiez le serveur SMTP dans Réglages du serveur. En attendant, le compte ne fait que lire vos e-mails.
- Si l’échec d’un envoi indique une adresse, c’est que votre serveur de messagerie l’a refusée. Rien n’a été envoyé, à personne. Corrigez ou supprimez cette adresse, puis renvoyez l’e-mail.
- **Le serveur de messagerie n’accepte pas l’e-mail pour le moment** : elle a essayé pendant une heure, mais rien n’a été envoyé. Appuyez sur **Renvoyer** plus tard.
- **Le serveur de messagerie est injoignable** : elle réessaie automatiquement. Si le problème persiste, vérifiez le nom du serveur dans Réglages du serveur.
- **Le certificat du serveur de messagerie est émis pour** un autre nom : c’est fréquent avec l’hébergement mutualisé, qui répond souvent avec le nom de son propre serveur. Saisissez le nom indiqué dans Réglages du serveur. The Machine ne passe jamais outre la vérification du certificat.

## Supprimer le compte

Ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**. Elle cesse de lire vos e-mails, mais ceux qu’elle a déjà importés restent disponibles. Supprimez aussi le mot de passe d’application chez votre fournisseur.
