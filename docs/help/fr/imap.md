---
title: Autre e-mail (IMAP)
area: connections
summary: Des e-mails de n’importe quel fournisseur compatible avec IMAP, comme iCloud, Yahoo, Fastmail, Telenet ou votre propre domaine.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 6236ae213c0f5607
---
## Ce que The Machine lit

Votre boîte de réception et votre dossier Envoyés : les 7 derniers jours au moment de la connexion, puis tous les nouveaux e-mails. Les nouveaux e-mails arrivent sur votre Machine en quelques secondes si votre fournisseur le permet, comme c’est le cas pour la plupart, et sinon dans les 5 minutes. Les e-mails que vous envoyez sont également pris en compte pour qu’elle apprenne votre façon d’écrire et ce que vous avez promis. Les autres dossiers ne sont pas lus.

Rien ne change dans votre boîte mail, à part une copie des e-mails envoyés par The Machine dans votre dossier Envoyés. Les e-mails ne sont pas marqués comme lus.

Le texte des fichiers PDF, Word, Excel et PowerPoint joints à vos e-mails est également conservé comme connaissance, jamais comme tâche. Consultez l’article [Fichiers dans vos e-mails](gmail.md#files-in-your-email).

## Ce qu’elle peut faire

The Machine envoie des e-mails uniquement avec votre accord, par l’intermédiaire du serveur de messagerie de votre fournisseur (SMTP), avec le même mot de passe. Une copie est enregistrée dans votre dossier Envoyés. Les réponses restent dans le fil de discussion d’origine. Votre signature est celle définie dans Paramètres, ou, à défaut, celle qui figure à la fin de vos e-mails envoyés.

Une réaction avec un emoji dans Gmail peut apparaître sur l’e-mail correspondant. IMAP ne permet pas d’envoyer de réactions par e-mail.

## Connecter votre compte

1. Dans le tableau de bord, ouvrez **Connexions**, puis **E-mail**, et sélectionnez **Autre e-mail**.
2. Saisissez votre adresse e-mail et votre mot de passe.
3. Cliquez sur **Connecter**.

De nombreux fournisseurs exigent un mot de passe d’application pour les applications de messagerie, et non votre mot de passe habituel. Créez-en un dans les paramètres de votre compte chez votre fournisseur :

- iCloud : un mot de passe spécifique à l’application sur account.apple.com.
- Yahoo : Sécurité du compte, Générer un mot de passe d’application.
- Fastmail : Paramètres, Confidentialité et sécurité, Mots de passe d’application.
- Telenet : votre mot de passe habituel pour Telenet Mail.
- Zoho Mail avec l’authentification à deux facteurs : un mot de passe spécifique à l’application dans votre compte Zoho, sous Sécurité.
- Proton Mail : lancez Proton Mail Bridge sur le même ordinateur et utilisez le mot de passe affiché par Bridge. Cela ne fonctionne avec The Machine que sur ce même ordinateur. The Machine affiche l’empreinte du certificat de Bridge et ne fait confiance qu’à celui-ci.

Les réglages du serveur sont préremplis pour la plupart des fournisseurs. Vous ne trouvez pas le vôtre ? Ouvrez **Réglages du serveur** et saisissez les informations fournies par votre fournisseur pour les applications de messagerie : les serveurs IMAP et SMTP, leurs ports et le protocole de sécurité (SSL/TLS ou STARTTLS). The Machine ne se connecte jamais sans TLS.

Vous utilisez Gmail ou Microsoft pour vos e-mails, même avec votre propre domaine ? Sélectionnez plutôt **Gmail** ou **Outlook**. La connexion se fait sans mot de passe. Si vous saisissez leurs serveurs dans Réglages du serveur, vous serez également redirigé vers ces options : Microsoft n’accepte plus les mots de passe des applications de messagerie.

Vous avez saisi une adresse Microsoft 365 ? Le formulaire le détecte et affiche **Se connecter avec Microsoft** à la place du champ de mot de passe. La page de connexion Outlook s’ouvre. Si l’adresse n’est pas reconnue en quelques secondes, le formulaire de mot de passe reste affiché.

## En cas de problème

- **Le serveur de messagerie a refusé le mot de passe** : vous l’avez changé ou le mot de passe d’application a été supprimé. Reconnectez le compte avec le nouveau mot de passe.
- **Le serveur de messagerie a refusé le mot de passe pour l’envoi** : aucun e-mail n’a été envoyé. Reconnectez le compte. Si le problème persiste, vérifiez le serveur SMTP dans Réglages du serveur. En attendant, le compte ne fait que lire les e-mails.
- Si un envoi échoue et indique une adresse, c’est que votre serveur de messagerie l’a refusée. L’e-mail n’a donc été envoyé à personne. Corrigez ou supprimez cette adresse, puis renvoyez l’e-mail.
- **Le serveur de messagerie ne peut pas traiter la demande pour le moment** : il a essayé pendant une heure, mais aucun e-mail n’a été envoyé. Sélectionnez **Renvoyer** plus tard.
- **Le serveur de messagerie est injoignable** : The Machine réessaie automatiquement. Si le problème persiste, vérifiez le nom du serveur dans Réglages du serveur.
- **Le certificat du serveur de messagerie correspond à** un autre nom : les serveurs d’hébergement mutualisé répondent souvent avec leur propre nom de serveur. Saisissez le nom affiché dans Réglages du serveur. The Machine ne contourne jamais la vérification du certificat.

## Supprimer la connexion

Ouvrez **Connexions**, sélectionnez le compte, puis **Détails** et **Déconnecter**. The Machine cesse de lire les e-mails, mais conserve ceux qu’elle a déjà récupérés. Supprimez également le mot de passe d’application chez votre fournisseur.
