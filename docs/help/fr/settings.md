---
title: Paramètres
area: settings
summary: Où trouver chaque réglage, du mode clair à la sécurité et à votre compte.
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
Ouvrez **Paramètres** avec la roue dentée en haut. Les onglets :

- **Compte** : **Vos adresses** (celles qui sont considérées comme les vôtres) et **Se déconnecter**, en haut. Sur une Machine hébergée, vous trouverez aussi votre forfait, vos factures, vos sauvegardes, Fleet, vos amis, vos informations de connexion et vos données, avec **Résilier le forfait** et **Supprimer le compte** tout en bas. Sur une Machine installée sur votre propre ordinateur et associée au Network : votre Fleet, votre nom d’utilisateur, vos amis et vos informations de connexion, chacun avec un lien qui ouvre la section correspondante de votre compte (connectez-vous à cet endroit), ainsi que **Supprimer le compte** en bas. Si elle n’est pas encore associée au Network : **Rejoindre le Network**, en haut. Voir [Forfaits et facturation](plans-and-billing.md).
- **Général** : la langue et la région, cet appareil, la saisie vocale, le navigateur de votre Machine, votre Fleet, l’export et l’import, et la version utilisée. Si l’onglet Compte n’apparaît pas, **Rejoindre le Network** se trouve à la fin.
- **Sécurité** : Standard ou Prudent. Voir [Niveaux de sécurité](security-levels.md). Vous trouverez aussi **Accès du support** lorsqu’il est activé : voir [Contacter le support](get-support.md#support-access).
- **Activité** : tout ce que The Machine a fait pour vous, du plus récent au plus ancien. Voir [Activité](activity.md).
- **Notifications** : ce qui vous est envoyé et où, ainsi que vos heures de travail. Voir [Notifications](notifications.md) et [Heures de travail](work-hours.md).
- **Rédaction** : vos signatures et votre façon d’écrire. Voir [Rédaction](writing.md).
- **Applis** : les apps de The Machine pour votre téléphone et votre ordinateur, puis Claude, ChatGPT et les autres IA que vous avez connectées, ainsi que ce que chacune peut faire. Sur un ordinateur, la liste comprend l’app de bureau pour Windows, Mac et Linux, avec **Télécharger** pour Windows et Linux et le **Mac App Store** pour Mac. L’app installée sur **Cet ordinateur** est indiquée. Voir [L’app mobile](mobile-app.md), [L’application de bureau](desktop-app.md) et [Connecter d’autres IA](ai-connections.md).
- **Modèle** : l’IA qui lit et rédige pour vous, ainsi que ses limites. Voir [Modèle](model.md). Vous trouverez aussi **Codex et Claude Code** : voir [Transférer à Claude Code ou Codex](hand-to-agent.md). Et **Recherche par le sens**, plus bas.

Un onglet sans contenu est masqué.

## Général

- **Langue et région** : votre **Région** détermine la façon dont les dates, les heures et les nombres s’affichent (Oct 24 ou 24 oct.). **Format de l’heure** permet de choisir entre le format 12 heures (2:05 PM) et le format 24 heures (14:05). Les tâches, Telegram, le récap et les messages Fleet utilisent ces deux réglages. Une Machine hébergée utilise le fuseau horaire choisi lors de l’inscription.
- **Langue** : English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. La langue de votre navigateur est sélectionnée par défaut. Le tableau de bord, l’aide, les notifications, Telegram, le récap hebdo et les tâches rédigées par votre Machine changent dès que vous choisissez une langue. Les anciens textes restent inchangés. Vos collègues reçoivent les questions Fleet Travail et Fleet Famille dans leur langue, tandis que les brouillons destinés à d’autres personnes restent dans la langue de leur conversation.
- **Cet appareil** : **Installer l’app**, **Notifications** avec **Envoyer un test**, et **Mode clair**, uniquement pour ce navigateur ou téléphone. Voir [Installer l’app et activer les notifications](phone-app.md). Sur [Omarchy](omarchy.md), vous trouverez aussi **Thème Omarchy**. De la mi-décembre au début janvier, **Look des fêtes** désactive la neige et le chapeau du robot.
- **Saisie vocale** : comment vos paroles sont converties en texte et quelle voix est utilisée pour Parler en direct. Voir [Saisie vocale](voice-input.md) et [Parler en direct](talk-live.md).
- **Ouvrir le navigateur de la Machine ↗** : le navigateur que votre Machine utilise pour des sites comme LinkedIn.
- **Règles Fleet** : voir [Règles de partage](sharing-rules.md).
- **Exporter** :
  - **Tout** : tout ce que votre Machine sait, dans un seul fichier chiffré à transférer ou à conserver, et **Importer** pour en importer un. Voir [Passer à un autre ordinateur](moving.md).
  - **Connaissances pour une autre IA** : ce que votre Machine a appris, dans des fichiers lisibles par n’importe quelle IA. Voir [Connaissances pour une autre IA](knowledge-export.md).

## Version

La version utilisée par votre Machine. Les mises à jour s’installent automatiquement. Lorsqu’une nouvelle version est prête sur une Machine hébergée, **Mettre à jour** l’installe immédiatement. L’opération prend quelques minutes et vos données sont conservées. **Code source** ouvre le code de la version que vous utilisez.

Sur votre propre ordinateur, une tâche nocturne installe chaque nouvelle version signée sur Linux, Windows et macOS. Une tâche vous prévient si une mise à jour échoue ou accuse une semaine de retard. Voir [Lancer The Machine sur votre ordinateur](self-hosted-setup.md).

## Recherche par le sens

Dans **Paramètres**, sous **Modèle**. Cette fonction trouve les e-mails, les messages et les notes selon leur sujet, pas seulement selon les mots qu’ils contiennent. Sur une Machine hébergée, une petite IA installée sur la Machine s’en charge, sans rien envoyer ailleurs. Elle est activée à partir de 8 Go de mémoire. Avec 4 Go, activez-la à l’aide de son interrupteur. Elle utilise environ un demi-gigaoctet de mémoire. Une Machine très sollicitée peut donc ralentir. Lorsqu’elle est désactivée, la préparation d’une tâche recherche quand même les messages associés à l’aide de mots-clés.

Sur votre propre ordinateur, c’est le bloc `embeddings` dans `config.json`. Redémarrez la Machine après toute modification.

## Sur cette Machine

Lorsque votre Machine fonctionne sur votre propre ordinateur, certaines opérations s’effectuent dans un terminal :

- Le fichier de paramètres, `config.json` : tous les réglages réunis au même endroit. Redémarrez la Machine après toute modification.
- `assistant connect` : ajouter une source, comme `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off` : les messages sur Telegram. Voir [Telegram](telegram.md).
- `assistant doctor` : vérifie tout et affiche une solution pour chaque problème. Pendant que le moteur de The Machine fonctionne, cette commande indique aussi la quantité de travail effectuée, les erreurs et, si vous utilisez OpenClaw, ce qu’il a fait, uniquement sous forme de nombres.

## Vos adresses

Toutes les adresses que votre Machine a trouvées : vos comptes, vos alias Gmail ou Outlook, votre agenda, vos profils Slack et Intercom. Les e-mails et les réunions provenant de chacune de ces adresses sont considérés comme les vôtres. Appuyez sur **Retirer** pour enlever une adresse qui ne vous appartient pas.

Une adresse partagée, comme info@ ou un groupe Google, n’est jamais considérée comme la vôtre à elle seule. Les adresses dont votre Machine n’est pas sûre apparaissent sous **Peut-être à vous**. Choisissez une option :

- **À moi : personne d’autre n’y répond** : l’adresse est considérée comme la vôtre. Les e-mails qui lui sont envoyés peuvent devenir vos tâches.
- **À l’équipe : d’autres y répondent aussi** : l’adresse n’est pas considérée comme la vôtre. Les e-mails envoyés uniquement à cette adresse ne créent ni tâches ni brouillons pour vous. Ils alimentent quand même le Graph.
- **Pas à moi** : l’adresse ne sera pas considérée comme la vôtre.

Choisissez en fonction des personnes qui répondent aujourd’hui. Une boîte d’équipe comme support@ appartient à l’équipe. Une adresse comme partnerships@ à laquelle vous seul répondez vous appartient. Modifiez ce choix dès que d’autres personnes commencent à y répondre.

**Modifier** sur la ligne de l’adresse permet de changer ce choix plus tard. Votre propre adresse de connexion vous appartient toujours.

### Les domaines de votre entreprise

Les domaines de vos propres adresses sont considérés comme ceux de votre entreprise. Vous en utilisez un autre aussi, comme acme.co en plus de acme.com ? Saisissez-le sous **Les domaines de votre entreprise**, puis appuyez sur **Ajouter**.

Les personnes qui utilisent ce domaine sont alors considérées comme des collègues, jamais comme des clients. Leurs fils de discussion n’apparaissent pas dans le Graph de l’équipe et aucune organisation n’est créée pour eux. **Retirer** supprime de nouveau le domaine. Les domaines de messagerie gratuits comme gmail.com ne peuvent pas être ajoutés.

Un alias Gmail qui vous appartient peut aussi être l’adresse **De** d’un brouillon, si Gmail confirme que vous pouvez envoyer des messages avec cet alias. Voir [Gmail](gmail.md#what-it-can-send).
