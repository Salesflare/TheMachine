---
title: Paramètres
area: settings
summary: Où trouver chaque paramètre, du mode clair à la sécurité et à votre compte.
covers: settings:general
code: dashboard.html
order: 1
translated: c9e8722fba2d64e1
---
Ouvrez **Paramètres** avec la roue dentée en haut. Ses onglets :

- **Compte** : **Vos adresses** (celles qui sont considérées comme les vôtres) et **Se déconnecter**, en haut. Sur une Machine hébergée, vous trouverez aussi votre forfait, vos factures, vos sauvegardes, Fleet, vos amis, la connexion et les données, avec **Résilier le forfait** et **Supprimer le compte** tout en bas. Sur une Machine installée sur votre ordinateur et associée au Network, vous trouverez votre Fleet, votre nom d’utilisateur, vos amis et la connexion, chacun avec un lien qui ouvre la partie correspondante de votre compte (connectez-vous à cet endroit), ainsi que **Supprimer le compte** en bas. Si elle n’est pas encore associée : **Rejoindre le Network**, en haut. Consultez [Forfaits et facturation](plans-and-billing.md).
- **Général** : la langue et la région, cet appareil, la saisie vocale, le navigateur de votre Machine, votre Fleet, l’export et l’import, ainsi que la version utilisée. Sans onglet Compte, **Rejoindre le Network** se trouve tout en bas.
- **Sécurité** : Standard ou Prudent. Consultez [Niveaux de sécurité](security-levels.md). Vous trouverez aussi **Accès du support** lorsqu’il est activé : consultez [Contacter le support](get-support.md#support-access).
- **Activité** : tout ce que The Machine a fait pour vous, du plus récent au plus ancien. Consultez [Activité](activity.md).
- **Notifications** : ce qui vous est envoyé et où, ainsi que vos heures de travail. Consultez [Notifications](notifications.md) et [Heures de travail](work-hours.md).
- **Rédaction** : les signatures et votre style d’écriture. Consultez [Rédaction](writing.md).
- **Compétences** : les guides que suit votre Machine. Consultez [Compétences](skills.md).
- **Applis** : les applis de The Machine pour votre téléphone et votre ordinateur, puis Claude, ChatGPT et les autres IA que vous avez connectées, ainsi que ce que chacune peut faire. Sur un ordinateur, la liste inclut l’appli de bureau pour Windows, Mac et Linux, avec **Télécharger** pour Windows et Linux et **Mac App Store** pour Mac. L’appli utilisée sur **Cet ordinateur** est indiquée. Consultez [L’application mobile](mobile-app.md), [L’application de bureau](desktop-app.md) et [Connecter d’autres IA](ai-connections.md).
- **Modèle** : l’IA qui lit et rédige pour vous, ainsi que ses limites. Consultez [Modèle](model.md). Vous trouverez aussi **Codex et Claude Code** : consultez [Transférer à Claude Code ou Codex](hand-to-agent.md). Et **Recherche par le sens**, ci-dessous.

Un onglet sans contenu est masqué.

## Général

- **Langue et région** : votre **Région** détermine l’affichage des dates, des heures et des nombres (Oct 24 ou 24 Oct). **Format de l’heure** permet de choisir entre le format 12 heures (2:05 PM) et le format 24 heures (14:05). Les tâches, Telegram, le récap et les messages Fleet suivent ces deux paramètres. Une Machine hébergée utilise le fuseau horaire choisi lors de l’inscription.
- **Langue** : English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. La langue de votre navigateur est sélectionnée par défaut. Le tableau de bord, l’aide, les notifications, Telegram, le récap hebdo et les tâches rédigées par votre Machine changent dès que vous faites votre choix. Les anciens textes restent tels quels. Les collègues reçoivent les questions Fleet et Fleet Famille dans leur propre langue, et les brouillons destinés à d’autres personnes restent dans la langue de leur conversation.
- **Cet appareil** : **Installer l’app**, **Notifications** avec **Envoyer un test**, et **Mode clair**, uniquement pour ce navigateur ou ce téléphone. Consultez [Installer l’app et activer les notifications](phone-app.md). Sur [Omarchy](omarchy.md), vous trouverez aussi **Thème Omarchy**.
- **Saisie vocale** : comment vos paroles sont converties en texte et quelle voix est utilisée pour Parler en direct. Consultez [Saisie vocale](voice-input.md) et [Parler en direct](talk-live.md).
- **Ouvrir le navigateur de la Machine ↗** : le navigateur utilisé par votre Machine pour des sites comme LinkedIn.
- **Règles Fleet** : consultez [Règles de partage](sharing-rules.md).
- **Exporter** :
  - **Tout** : tout ce que votre Machine sait, dans un seul fichier chiffré, à transférer ou à conserver. **Importer** permet d’en importer un. Consultez [Transférer vers un autre ordinateur](moving.md).
  - **Connaissances pour une autre IA** : ce que votre Machine a appris, dans des fichiers que n’importe quelle IA peut lire. Consultez [Connaissances pour une autre IA](knowledge-export.md).

## Version

La version utilisée par votre Machine. Les mises à jour s’installent automatiquement. Lorsqu’une nouvelle version est prête sur une Machine hébergée, **Mettre à jour** l’installe immédiatement. L’opération prend quelques minutes et vos données sont conservées.

Sur votre propre ordinateur, une tâche nocturne installe chaque nouvelle version signée sur Linux, Windows et macOS. Une tâche vous avertit si une mise à jour échoue ou prend une semaine de retard. Consultez [Exécuter The Machine sur votre propre ordinateur](self-hosted-setup.md).

## Recherche par le sens

Dans **Paramètres**, **Modèle**. Cette fonction trouve des e-mails, des messages et des notes en fonction de leur sujet, et pas seulement des mots qu’ils contiennent. Sur une Machine hébergée, une petite IA installée directement sur la Machine s’en charge, sans rien envoyer ailleurs. La fonction est activée à partir de 8 Go de mémoire. Avec 4 Go, activez-la à l’aide de son interrupteur. Elle utilise environ un demi-gigaoctet de mémoire, ce qui peut ralentir une Machine très sollicitée. Si elle est désactivée, la préparation d’une tâche recherche quand même les messages associés, à partir des mots.

Sur votre propre ordinateur, c’est le bloc `embeddings` dans `config.json`. Redémarrez la Machine après toute modification.

## Sur cette Machine

Lorsque votre Machine fonctionne sur votre propre ordinateur, certaines opérations se font dans un terminal :

- Le fichier de paramètres, `config.json` : tous les paramètres au même endroit. Redémarrez la Machine après toute modification.
- `assistant connect` : ajouter une source, comme `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off` : les messages sur Telegram. Consultez [Telegram](telegram.md).
- `assistant doctor` : vérifie tout et affiche une solution pour chaque problème.

## Vos adresses

Toutes les adresses vous appartenant que votre Machine a trouvées : vos comptes, vos alias Gmail ou Outlook, votre agenda, vos profils Slack et Intercom. Les e-mails et les réunions provenant de ces adresses sont considérés comme venant de vous. **Retirer** permet d’en supprimer une qui ne vous appartient pas.

Une adresse partagée, comme info@ ou un Google Group, n’est jamais considérée comme la vôtre par défaut. Si votre Machine a un doute, elle apparaît sous **Peut-être à vous**. Choisissez une option :

- **À moi : personne d’autre n’y répond** : l’adresse est considérée comme la vôtre. Les e-mails qui lui sont envoyés peuvent devenir vos tâches.
- **À l’équipe : d’autres y répondent aussi** : l’adresse ne vous est pas attribuée. Les e-mails envoyés uniquement à cette adresse ne créent ni tâches ni brouillons pour vous. Ils alimentent quand même le Graph.
- **Pas à moi** : l’adresse ne sera pas considérée comme la vôtre.

Choisissez en fonction de qui répond à l’adresse aujourd’hui. Une boîte d’équipe comme support@ appartient à l’équipe. Une adresse comme partnerships@, à laquelle vous seule répondez, vous appartient. Modifiez ce choix lorsque d’autres personnes commencent à y répondre.

**Modifier** sur la ligne correspondante permet de changer le choix plus tard. Votre propre adresse de connexion vous appartient toujours.

### Les domaines de votre entreprise

Les domaines de vos propres adresses sont considérés comme ceux de votre entreprise. Vous en utilisez un autre, comme acme.co en plus de acme.com ? Saisissez-le sous **Les domaines de votre entreprise**, puis cliquez sur **Ajouter**.

Les personnes de ces domaines sont alors considérées comme des collègues, jamais comme des clients : leurs fils de discussion n’apparaissent pas dans le Graph d’équipe et aucune organisation n’est créée pour eux. **Retirer** permet de supprimer un domaine. Il est impossible d’ajouter des domaines de messagerie gratuits comme gmail.com.

Un alias Gmail vous appartenant peut aussi être utilisé dans le champ **De** d’un brouillon, si Gmail confirme que vous pouvez envoyer des messages depuis cette adresse. Consultez [Gmail](gmail.md#what-it-can-send).
