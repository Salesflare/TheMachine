---
title: Paramètres
area: settings
summary: Où trouver chaque paramètre, du mode clair à la sécurité et à votre compte.
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
Ouvrez les **Paramètres** avec l’icône d’engrenage en haut. Les onglets :

- **Compte** : **Vos adresses** (celles qui vous correspondent) et **Se déconnecter**, en haut. Sur une Machine hébergée, vous trouverez aussi votre forfait, vos factures, vos sauvegardes, Fleet, vos amis, vos informations de connexion et vos données, avec **Résilier le forfait** et **Supprimer le compte** tout en bas. Sur une Machine installée sur votre ordinateur et associée au Network : votre Fleet, votre nom d’utilisateur, vos amis et vos informations de connexion. Chaque élément comporte un lien vers la partie correspondante de votre compte, où vous pouvez vous connecter, et **Supprimer le compte** se trouve en bas. Si la Machine n’est pas encore associée au Network, **Rejoindre le Network** se trouve en haut. Voir [Forfaits et facturation](plans-and-billing.md).
- **Général** : la langue et la région, cet appareil, la saisie vocale, le navigateur de votre Machine, votre Fleet, l’exportation et l’importation, ainsi que la version utilisée. Si l’onglet Compte n’apparaît pas, **Rejoindre le Network** se trouve à la fin.
- **Sécurité** : Standard ou Prudent. Voir [Niveaux de sécurité](security-levels.md). Vous trouverez aussi **Accès du support** lorsque cette option est activée : voir [Contacter le support](get-support.md#support-access).
- **Activité** : tout ce que The Machine a fait pour vous, du plus récent au plus ancien. Voir [Activité](activity.md).
- **Notifications** : ce qui vous est envoyé et où, ainsi que vos heures de travail. Voir [Notifications](notifications.md) et [Heures de travail](work-hours.md).
- **Rédaction** : les signatures et votre style d’écriture. Voir [Rédaction](writing.md).
- **Applis** : les applis de The Machine pour votre téléphone et votre ordinateur, puis Claude, ChatGPT et les autres IA que vous avez connectées, avec les actions autorisées pour chacune. Sur un ordinateur, la liste indique l’appli de bureau pour Windows, Mac et Linux, avec **Télécharger** pour Windows et Linux et **Mac App Store** pour Mac. Elle indique aussi celle de **Cet ordinateur**. Voir [L’application mobile](mobile-app.md), [L’application de bureau](desktop-app.md) et [Connecter d’autres IA](ai-connections.md).
- **Modèle** : l’IA qui lit et rédige pour vous, ainsi que ses limites. Voir [Modèle](model.md). Vous trouverez aussi **Codex et Claude Code** : voir [Transférer à Claude Code ou Codex](hand-to-agent.md). Et **Recherche par le sens**, ci-dessous.

Un onglet sans contenu est masqué.

## Général

- **Langue et région** : la **Région** définit l’affichage des dates, des heures et des nombres (24 oct. ou 24 octobre). **Format de l’heure** permet de choisir le format sur 12 heures (2:05 PM) ou sur 24 heures (14:05). Les tâches, Telegram, le récap et les messages Fleet suivent ces deux paramètres. Sur une Machine hébergée, le fuseau horaire est celui que vous avez choisi à l’inscription.
- **Langue** : English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. La langue est définie par celle de votre navigateur. Le tableau de bord, l’aide, les notifications, Telegram, le récap hebdo et les tâches rédigées par votre Machine changent dès que vous faites votre choix. Les anciens textes restent inchangés. Les questions Fleet et Fleet Famille sont envoyées à vos collègues dans leur langue, et les brouillons destinés à d’autres personnes restent dans la langue de leur conversation.
- **Cet appareil** : **Installer l’app**, **Notifications** avec **Envoyer un test**, et **Mode clair**, uniquement pour ce navigateur ou ce téléphone. Voir [Installer l’app et activer les notifications](phone-app.md). Sur [Omarchy](omarchy.md), vous trouverez aussi **Thème Omarchy**. De la mi-décembre au début janvier, **Look des fêtes** désactive la neige et le chapeau du robot.
- **Saisie vocale** : comment vos paroles sont transformées en texte et quelle voix est utilisée pour Talk live. Voir [Saisie vocale](voice-input.md) et [Parler en direct](talk-live.md).
- **Ouvrir le navigateur de la Machine ↗** : le navigateur utilisé par votre Machine pour des sites comme LinkedIn.
- **Règles Fleet** : voir [Règles de partage](sharing-rules.md).
- **Exporter** :
  - **Tout** : tout ce que votre Machine sait, dans un seul fichier chiffré, pour le transférer ou le conserver. **Importer** permet d’en importer un. Voir [Transférer vers un autre ordinateur](moving.md).
  - **Connaissances pour une autre IA** : ce que votre Machine a appris, dans des fichiers lisibles par toute IA. Voir [Connaissances pour une autre IA](knowledge-export.md).

## Version

La version utilisée par votre Machine. Les mises à jour s’installent automatiquement. Lorsqu’une nouvelle version est disponible sur une Machine hébergée, **Mettre à jour** l’installe immédiatement. L’opération prend quelques minutes et vos données sont conservées.

Sur votre propre ordinateur, une tâche planifiée chaque nuit installe chaque nouvelle version signée sur Linux, Windows et macOS. Une tâche vous prévient si une mise à jour échoue ou prend une semaine de retard. Voir [Exécuter The Machine sur votre propre ordinateur](self-hosted-setup.md).

## Recherche par le sens

Dans **Paramètres**, **Modèle**. Cette fonction trouve les e-mails, les messages et les notes en fonction de leur sujet, et pas seulement de leurs mots. Sur une Machine hébergée, une petite IA intégrée à la Machine s’en charge, sans rien envoyer ailleurs. La fonction est activée à partir de 8 Go de mémoire. Avec 4 Go, activez-la à l’aide de son interrupteur. Elle utilise environ un demi-gigaoctet de mémoire et peut donc ralentir une Machine très sollicitée. Lorsqu’elle est désactivée, la préparation d’une tâche recherche quand même les messages pertinents, à partir des mots.

Sur votre propre ordinateur, cette fonction correspond au bloc `embeddings` dans `config.json`. Redémarrez la Machine après toute modification.

## Sur cette Machine

Lorsque votre Machine est installée sur votre propre ordinateur, quelques opérations se font dans un terminal :

- Le fichier de paramètres, `config.json` : tous les paramètres sont réunis au même endroit. Redémarrez la Machine après toute modification.
- `assistant connect` : ajoutez une source, comme `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off` : messages sur Telegram. Voir [Telegram](telegram.md).
- `assistant doctor` : vérifie tout et affiche une correction pour chaque problème.

## Vos adresses

Toutes les adresses vous appartenant que la Machine a trouvées : vos comptes, vos alias Gmail ou Outlook, votre agenda, vos profils Slack et Intercom. Les e-mails et les réunions provenant de ces adresses vous sont attribués. **Retirer** permet d’en supprimer une qui ne vous appartient pas.

Une adresse partagée, comme info@ ou un groupe Google, ne vous est jamais attribuée par défaut. Si la Machine n’est pas sûre, l’adresse apparaît sous **Peut-être à vous**. Choisissez une option :

- **À moi : personne d’autre n’y répond** : l’adresse vous est attribuée. Les e-mails qui y sont envoyés peuvent devenir vos tâches.
- **À l’équipe : d’autres y répondent aussi** : l’adresse ne vous est pas attribuée. Les e-mails envoyés uniquement à cette adresse ne génèrent ni tâches ni brouillons pour vous. Ils alimentent quand même le Graph.
- **Pas à moi** : l’adresse ne vous sera pas attribuée.

Choisissez selon la personne qui répond aux messages aujourd’hui. Une boîte d’équipe comme support@ appartient à l’équipe. Une adresse comme partnerships@ à laquelle vous seul répondez vous appartient. Modifiez ce choix dès que d’autres personnes commencent à y répondre.

**Modifier**, sur la ligne de l’adresse, permet de changer ce choix par la suite. Votre propre adresse de connexion vous appartient toujours.

### Les domaines de votre entreprise

Les domaines de vos adresses personnelles sont considérés comme ceux de votre entreprise. Vous en utilisez aussi un autre, comme acme.co en plus de acme.com ? Saisissez-le sous **Les domaines de votre entreprise**, puis cliquez sur **Ajouter**.

Les personnes qui utilisent ces domaines sont alors considérées comme des collègues, jamais comme des clients : leurs fils de discussion n’apparaissent pas dans le Graph d’équipe et aucune organisation n’est créée pour elles. **Retirer** permet de supprimer un domaine. Les domaines de messagerie gratuits, comme gmail.com, ne peuvent pas être ajoutés.

Un alias Gmail vous appartenant peut aussi être l’adresse **De** d’un brouillon, si Gmail confirme que vous pouvez envoyer des e-mails avec cette adresse. Voir [Gmail](gmail.md#what-it-can-send).
