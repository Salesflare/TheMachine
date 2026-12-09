---
title: Autre e-mail (IMAP)
area: connections
summary: Les e-mails de tout fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: c79df568c98adee5
---
## Ce que la Machine lit

Votre boîte de réception et votre dossier Envoyés : les 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails. Les nouveaux e-mails arrivent dans votre Machine en quelques secondes si votre fournisseur prend cette fonction en charge, ce qui est le cas de la plupart d’entre eux. Sinon, ils arrivent sous 5 minutes. Les e-mails que vous envoyez sont également pris en compte, pour que votre Machine apprenne votre façon d’écrire et les promesses que vous avez faites. Les autres dossiers ne sont pas consultés.

Rien n’est modifié dans votre boîte aux lettres, à part une copie des e-mails envoyés par The Machine, placée dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

## Ce que la Machine peut faire

Elle envoie des e-mails uniquement après que vous avez appuyé sur **Envoyer**, via le serveur de messagerie de votre fournisseur (SMTP), avec le même mot de passe. Une copie est placée dans votre dossier Envoyés. Les réponses conservent leur fil de discussion, et votre signature est celle de **Paramètres**, ou, à défaut, celle qui figure à la fin des e-mails que vous avez envoyés.

## Connecter le compte

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Appuyez sur **Connecter**.

De nombreux fournisseurs exigent un mot de passe d’application pour les applications de messagerie, plutôt que votre mot de passe habituel. Créez-en un dans les paramètres de votre compte auprès de votre fournisseur :

- iCloud : un mot de passe spécifique à l’application sur account.apple.com.
- Yahoo : Sécurité du compte, Générer un mot de passe d’application.
- Fastmail : Paramètres, Confidentialité et sécurité, Mots de passe d’application.
- Telenet : votre mot de passe habituel pour la messagerie Telenet.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, sous Sécurité.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe affiché par Bridge. Cette option fonctionne uniquement si The Machine se trouve sur ce même ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à celui-ci.

Les paramètres du serveur sont renseignés pour la plupart des fournisseurs. Vous ne trouvez pas le vôtre ? Ouvrez **Réglages du serveur** et saisissez les paramètres fournis par votre fournisseur pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le type de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou la messagerie Microsoft, y compris avec votre propre domaine ? Choisissez plutôt **Gmail** ou **Outlook**. Ces services permettent de vous connecter sans mot de passe. Si vous saisissez leurs serveurs dans Réglages du serveur, ils seront également pris en compte : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire le détecte et affiche **Se connecter avec Microsoft** à la place du champ de mot de passe. La page de connexion Outlook s’ouvre. Si la détection prend plus de quelques secondes, le formulaire de mot de passe reste affiché.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez modifié ou le mot de passe d’application a été supprimé. Reconnectez le compte avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : aucun e-mail n’a été envoyé. Reconnectez le compte. Si le refus persiste, vérifiez le serveur SMTP dans Réglages du serveur. En attendant, la connexion sert uniquement à consulter les e-mails.
- **Le serveur de messagerie est injoignable** : la connexion est réessayée automatiquement. Si le problème persiste, vérifiez le nom du serveur dans Réglages du serveur.
- **Le certificat du serveur de messagerie correspond à** un autre nom : les hébergements partagés répondent souvent avec le nom de leur propre serveur. Saisissez le nom indiqué dans Réglages du serveur. The Machine ne contourne jamais la vérification du certificat.

## Supprimer le compte

Ouvrez **Connexions**, puis le compte, **Détails**, et enfin **Déconnecter**. La consultation des e-mails s’arrête, et ceux déjà récupérés restent disponibles. Pensez aussi à supprimer le mot de passe d’application chez votre fournisseur.
