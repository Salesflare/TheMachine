---
title: Paramètres
area: settings
summary: Où trouver chaque paramètre, du mode clair à la sécurité et à votre compte.
covers: settings:general
code: dashboard.html
order: 1
translated: 67bbd4f54042fb32
---
Ouvrez **Paramètres** avec la roue dentée en haut. Les onglets :

- **Compte** : **Vos adresses** (celles qui sont reconnues comme les vôtres) et **Se déconnecter**, en haut. Sur une Machine hébergée, vous trouverez aussi votre forfait, vos factures, Fleet, vos amis, la connexion et les données, avec **Résilier le forfait** et **Supprimer le compte** tout en bas. Sur une Machine installée sur votre ordinateur et associée au Network, vous trouverez votre Fleet, votre nom d’utilisateur, vos amis et la connexion, chacun avec un lien vers la partie correspondante de votre compte (où vous connecter), ainsi que **Supprimer le compte** en bas. Si elle n’est pas encore associée au Network : **Rejoindre le Network**, en haut. Voir [Forfaits et facturation](plans-and-billing.md).
- **Général** : langue et région, cet appareil, saisie vocale, navigateur de votre Machine, votre Fleet, export et import, et version utilisée. Sans onglet Compte, **Rejoindre le Network** se trouve tout en bas.
- **Sécurité** : Standard ou Prudent. Voir [Niveaux de sécurité](security-levels.md). Vous trouverez aussi **Accès du support** lorsqu’il est activé : voir [Contacter le support](get-support.md#support-access).
- **Activité** : tout ce que The Machine a fait pour vous, du plus récent au plus ancien. Voir [Activité](activity.md).
- **Notifications** : ce qui vous parvient et où, ainsi que vos heures de travail. Voir [Notifications](notifications.md) et [Heures de travail](work-hours.md).
- **Rédaction** : signatures et style rédactionnel. Voir [Rédaction](writing.md).
- **Compétences** : les guides que votre Machine suit. Voir [Compétences](skills.md).
- **Applis** : les applis de The Machine pour votre téléphone et votre ordinateur, puis Claude, ChatGPT et les autres IA que vous avez connectées, et les actions autorisées pour chacune. Sur un ordinateur, la liste comprend l’appli de bureau pour Windows, Mac et Linux, avec **Télécharger** pour Windows et Linux et **Mac App Store** pour Mac. L’appli utilisée sur **Cet ordinateur** est indiquée. Voir [L’application mobile](mobile-app.md), [L’application de bureau](desktop-app.md) et [Connecter d’autres IA](ai-connections.md).
- **Modèle** : l’IA qui lit et rédige pour vous, ainsi que ses limites. Voir [Modèle](model.md). Vous trouverez aussi **Codex et Claude Code** : voir [Transférer une tâche à Claude Code ou Codex](hand-to-agent.md). Et **Recherche par le sens**, ci-dessous.

Un onglet sans contenu est masqué.

## Général

- **Langue et région** : votre **Région** détermine l’affichage des dates, des heures et des nombres (24/10 ou 24 oct.). **Format de l’heure** permet de choisir l’affichage sur 12 heures (2:05 PM) ou sur 24 heures (14:05). Les tâches, Telegram, le récap et les messages Fleet suivent ces deux paramètres. Une Machine hébergée utilise le fuseau horaire choisi lors de l’inscription.
- **Langue** : English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. La langue est définie à partir de celle de votre navigateur. Le tableau de bord, l’aide, les notifications, Telegram, le récap hebdo et les tâches rédigées par votre Machine changent dès que vous faites votre choix. Les anciens textes restent inchangés. Vos collègues reçoivent les questions Fleet Travail et Fleet Famille dans leur propre langue, et les brouillons destinés à d’autres personnes restent dans la langue de leur conversation.
- **Cet appareil** : **Installer l’app**, **Notifications** avec **Envoyer un test**, et **Mode clair**, uniquement pour ce navigateur ou téléphone. Voir [Installer l’app et activer les notifications](phone-app.md). Sur [Omarchy](omarchy.md), vous trouverez aussi **Thème Omarchy**.
- **Saisie vocale** : comment vos paroles sont converties en texte et quelle voix est utilisée pour Talk en direct. Voir [Saisie vocale](voice-input.md) et [Parler en direct](talk-live.md).
- **Ouvrir le navigateur de la Machine ↗** : le navigateur que votre Machine utilise pour des sites comme LinkedIn.
- **Règles Fleet** : voir [Règles de partage](sharing-rules.md).
- **Exporter** :
  - **Tout** : tout ce que votre Machine sait, dans un seul fichier chiffré à transférer ou à conserver, et **Importer** pour en importer un. Voir [Transférer vers un autre ordinateur](moving.md).
  - **Connaissances pour une autre IA** : ce que votre Machine a appris, dans des fichiers lisibles par n’importe quelle IA. Voir [Connaissances pour une autre IA](knowledge-export.md).

## Version

La version utilisée par votre Machine. Les mises à jour s’installent automatiquement. Lorsqu’une nouvelle version est prête sur une Machine hébergée, **Mettre à jour** l’installe immédiatement. L’opération prend quelques minutes et vos données sont conservées.

Sur votre propre ordinateur, une tâche nocturne installe chaque nouvelle version signée sous Linux, Windows et macOS. Une tâche vous prévient si une mise à jour échoue ou si elle a plus d’une semaine de retard. Voir [Installer The Machine sur votre propre ordinateur](self-hosted-setup.md).

## Recherche par le sens

Dans **Paramètres**, ouvrez **Modèle**. Cette fonction trouve des e-mails, des messages et des notes selon leur sujet, pas seulement selon les mots utilisés. Sur une Machine hébergée, une petite IA intégrée à la Machine s’en charge et aucune donnée n’est envoyée ailleurs. Elle est activée à partir de 8 Go de mémoire. Avec 4 Go, activez-la à l’aide de son interrupteur. Elle utilise environ un demi-Go de mémoire, ce qui peut ralentir une Machine très sollicitée. Lorsqu’elle est désactivée, la préparation d’une tâche recherche tout de même les messages associés, en fonction des mots utilisés.

Sur votre propre ordinateur, c’est le bloc `embeddings` dans `config.json`. Redémarrez la Machine après toute modification.

## Sur cette Machine

Lorsque votre Machine fonctionne sur votre propre ordinateur, certaines opérations s’effectuent dans un terminal :

- Le fichier de paramètres, `config.json` : tous les paramètres au même endroit. Redémarrez la Machine après toute modification.
- `assistant connect` : ajouter une source, comme `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off` : les messages sur Telegram. Voir [Telegram](telegram.md).
- `assistant doctor` : vérifie tout et affiche une solution pour chaque problème.

## Vos adresses

Toutes les adresses que la Machine a trouvées pour vous : vos comptes, vos alias Gmail ou Outlook, votre agenda, vos profils Slack et Intercom. Les e-mails et les réunions associés à chacune sont considérés comme les vôtres. **Retirer** celles qui ne vous appartiennent pas.

Une adresse partagée, comme info@ ou un groupe Google, n’est jamais considérée comme la vôtre à elle seule. Une adresse dont la Machine n’est pas sûre apparaît sous **Peut-être à vous**. Choisissez une option :

- **À moi : personne d’autre n’y répond** : l’adresse est considérée comme la vôtre. Les e-mails qui y sont envoyés peuvent devenir vos tâches.
- **À l’équipe : d’autres y répondent aussi** : l’adresse n’est pas considérée comme la vôtre. Les e-mails envoyés uniquement à cette adresse ne créent pas de tâches ni de brouillons pour vous. Ils alimentent tout de même le Graph.
- **Pas à moi** : l’adresse ne sera pas considérée comme la vôtre.

Choisissez en fonction de la personne qui répond actuellement. Une boîte de réception d’équipe comme support@ appartient à l’équipe. Une adresse comme partnerships@, à laquelle vous seule répondez, vous appartient. Modifiez ce choix dès que d’autres personnes commencent à y répondre.

**Modifier** sur la ligne correspondante permet de changer ce choix plus tard. Votre propre adresse de connexion vous appartient toujours.

### Domaines de votre entreprise

Les domaines associés à vos propres adresses sont considérés comme ceux de votre entreprise. Vous en utilisez un autre, comme acme.co en plus de acme.com ? Saisissez-le sous **Les domaines de votre entreprise**, puis appuyez sur **Ajouter**.

Les personnes qui utilisent ces domaines sont alors considérées comme des collègues, et jamais comme des clients : leurs fils de discussion n’apparaissent pas dans le Team Graph et aucune organisation n’est créée pour ce domaine. **Retirer** permet de le supprimer. Les domaines de messagerie gratuits comme gmail.com ne peuvent pas être ajoutés.

Un alias Gmail qui vous appartient peut aussi être indiqué comme **De** dans un brouillon, si Gmail confirme que vous pouvez envoyer des messages depuis cette adresse. Voir [Gmail](gmail.md#what-it-can-send).
