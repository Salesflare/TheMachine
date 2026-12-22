---
title: Autre e-mail (IMAP)
area: connections
summary: Les e-mails de tout fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 66c4ef3e3147267a
---
## Ce que la Machine lit

Votre boîte de réception et votre dossier Envoyés : les 7 derniers jours à la connexion, puis tous les nouveaux messages. Les nouveaux e-mails arrivent sur votre Machine en quelques secondes si votre fournisseur le permet, ce qui est le cas de la plupart. Sinon, ils arrivent sous 5 minutes. Les e-mails que vous envoyez sont aussi pris en compte. Votre assistante apprend ainsi votre façon d’écrire et les promesses que vous avez faites. Les autres dossiers ne sont pas lus.

Rien n’est modifié dans votre boîte mail, à part une copie des messages envoyés par The Machine dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

The Machine conserve aussi le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails, comme source de connaissances, jamais comme tâche. Voir [Les fichiers joints à vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut faire

Elle envoie des e-mails uniquement avec votre accord, via le serveur de messagerie de votre fournisseur (SMTP), avec le même mot de passe. Une copie est enregistrée dans votre dossier Envoyés. Les réponses conservent leur fil de discussion. Votre signature est celle définie dans Paramètres, ou, à défaut, celle qui figure à la fin de vos e-mails envoyés.

Une réaction avec un emoji dans Gmail peut apparaître sur l’e-mail correspondant. IMAP ne permet pas d’envoyer de réactions aux e-mails.

## Connecter le compte

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et choisissez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Appuyez sur **Connecter**.

De nombreux fournisseurs exigent un mot de passe d’application pour les applications de messagerie, plutôt que votre mot de passe habituel. Créez-en un dans les paramètres de votre compte chez votre fournisseur :

- iCloud : un mot de passe spécifique à l’application sur account.apple.com.
- Yahoo : Sécurité du compte, Générer un mot de passe d’application.
- Fastmail : Paramètres, Confidentialité et sécurité, Mots de passe d’application.
- Telenet : votre mot de passe de messagerie Telenet habituel.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, sous Sécurité.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe affiché par Bridge. Cela fonctionne uniquement si The Machine se trouve sur le même ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à ce certificat.

Les réglages du serveur sont préremplis pour la plupart des fournisseurs. Vous ne trouvez pas le vôtre ? Ouvrez **Réglages du serveur** et saisissez les informations fournies par votre fournisseur pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le type de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou la messagerie Microsoft, y compris avec votre propre domaine ? Choisissez plutôt **Gmail** ou **Outlook**. La connexion se fait sans mot de passe. Si vous saisissez leurs serveurs dans Réglages du serveur, ils seront également associés à ces services : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire le détecte et affiche **Se connecter avec Microsoft** à la place du champ du mot de passe. La page de connexion Outlook s’ouvre. Si l’adresse n’est pas détectée en quelques secondes, le formulaire de mot de passe reste affiché.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez changé ou le mot de passe d’application a été supprimé. Reconnectez le compte avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : rien n’a été envoyé. Reconnectez le compte. Si le refus persiste, vérifiez le serveur SMTP dans Réglages du serveur. En attendant, le compte ne fait que lire les e-mails.
- Si un envoi échoue et indique une adresse, c’est que votre serveur de messagerie l’a refusée. Rien n’a donc été envoyé, à personne. Corrigez ou supprimez cette adresse, puis renvoyez le message.
- **Le serveur de messagerie n’accepte pas les messages pour le moment** : The Machine a essayé pendant une heure, mais rien n’a été envoyé. Appuyez sur **Renvoyer** plus tard.
- **Le serveur de messagerie est injoignable** : The Machine réessaie automatiquement. Si le problème persiste, vérifiez le nom du serveur dans Réglages du serveur.
- **Le certificat du serveur de messagerie est prévu pour** un autre nom : les hébergements mutualisés répondent souvent avec le nom de leur propre serveur. Saisissez le nom indiqué dans Réglages du serveur. The Machine ne contourne jamais la vérification du certificat.

## Supprimer le compte

Ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**. The Machine cesse de lire les e-mails, mais conserve ceux qu’elle a déjà récupérés. Supprimez aussi le mot de passe d’application chez votre fournisseur.
