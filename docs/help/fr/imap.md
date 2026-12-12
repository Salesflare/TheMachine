---
title: Autre e-mail (IMAP)
area: connections
summary: E-mails de n’importe quel fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 94d50e5b6f908354
---
## Ce que The Machine lit

Votre boîte de réception et votre dossier Envoyés : les 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails. Les nouveaux e-mails arrivent sur votre Machine en quelques secondes si votre fournisseur le permet, comme la plupart d’entre eux. Sinon, ils arrivent en moins de 5 minutes. Les e-mails que vous envoyez sont aussi pris en compte pour que votre Machine apprenne votre façon d’écrire et ce que vous avez promis. Les autres dossiers ne sont pas lus.

Rien ne change dans votre boîte aux lettres, à part une copie des e-mails envoyés par The Machine dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

## Ce que The Machine peut faire

The Machine envoie des e-mails uniquement après que vous avez appuyé sur **Envoyer**, par l’intermédiaire du serveur de messagerie de votre fournisseur (SMTP), avec le même mot de passe. Une copie est ajoutée à votre dossier Envoyés. Les réponses restent dans le même fil, et votre signature est celle définie dans les Paramètres, ou, à défaut, celle qui apparaît à la fin de vos e-mails envoyés.

Une réaction emoji de Gmail peut apparaître sur un e-mail. IMAP ne permet pas d’envoyer de réactions aux e-mails.

## Connecter le compte

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Appuyez sur **Connecter**.

Beaucoup de fournisseurs demandent un mot de passe d’application pour les applications de messagerie, plutôt que votre mot de passe habituel. Créez-en un dans les paramètres de votre compte chez votre fournisseur :

- iCloud : un mot de passe spécifique à l’application sur account.apple.com.
- Yahoo : Sécurité du compte, Générer un mot de passe d’application.
- Fastmail : Settings, Privacy and security, App passwords.
- Telenet : votre mot de passe habituel pour la messagerie Telenet.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, sous Security.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe indiqué par Bridge. Cela fonctionne uniquement avec The Machine sur ce même ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à celui-ci.

Les réglages du serveur sont renseignés pour la plupart des fournisseurs. Vous ne trouvez pas le vôtre ? Ouvrez **Réglages du serveur** et saisissez les informations que votre fournisseur donne pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le type de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou la messagerie Microsoft, y compris avec votre propre domaine ? Choisissez plutôt **Gmail** ou **Outlook**. Vous pouvez vous y connecter sans mot de passe. Les serveurs saisis dans Réglages du serveur sont aussi accessibles ici : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire le détecte et affiche **Se connecter avec Microsoft** à la place du champ de mot de passe. Cela ouvre la connexion Outlook. Si l’adresse n’est pas détectée en quelques secondes, le champ de mot de passe reste affiché.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez changé ou le mot de passe d’application a été supprimé. Reconnectez le compte avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : aucun e-mail n’a été envoyé. Reconnectez le compte. Si le refus persiste, vérifiez le serveur SMTP dans Réglages du serveur. En attendant, le compte ne fait que lire les e-mails.
- **Le serveur de messagerie est injoignable** : The Machine réessaie automatiquement. Si le problème persiste, vérifiez le nom du serveur dans Réglages du serveur.
- **Le certificat du serveur de messagerie est émis pour** un autre nom : les hébergements mutualisés répondent souvent avec le nom de leur propre serveur. Saisissez le nom indiqué dans Réglages du serveur. The Machine ne contourne jamais la vérification du certificat.

## Supprimer le compte

Ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**. The Machine arrête de lire vos e-mails, mais conserve ceux déjà importés. Supprimez aussi le mot de passe d’application chez votre fournisseur.
