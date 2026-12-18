---
title: Paramètres
area: settings
summary: Où trouver chaque paramètre, du mode clair à la sécurité et à votre compte.
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
Ouvrez les **Paramètres** avec la roue dentée en haut. Voici les onglets :

- **Compte** : **Vos adresses** (celles qui vous identifient) et **Se déconnecter**, en haut. Sur une Machine hébergée, vous trouverez aussi votre forfait, vos factures, vos sauvegardes, Fleet, vos amis, vos options de connexion et vos données, avec **Résilier le forfait** et **Supprimer le compte** tout en bas. Sur une Machine installée sur votre ordinateur et associée au Network : votre Fleet, votre nom d’utilisateur, vos amis et vos options de connexion, avec pour chacun un lien vers la partie correspondante de votre compte (connectez-vous depuis cette page), ainsi que **Supprimer le compte** tout en bas. Si la Machine n’est pas encore associée, **Rejoindre le Network** s’affiche en haut. Consultez [Forfaits et facturation](plans-and-billing.md).
- **Général** : la langue et la région, cet appareil, la saisie vocale, le navigateur de votre Machine, votre Fleet, l’exportation et l’importation, ainsi que la version utilisée. S’il n’y a pas d’onglet Compte, **Rejoindre le Network** apparaît à la fin.
- **Sécurité** : Standard ou Prudent. Consultez [Niveaux de sécurité](security-levels.md). **Accès du support** s’affiche aussi lorsqu’il est activé : consultez [Contacter le support](get-support.md#support-access).
- **Activité** : tout ce que The Machine a fait pour vous, du plus récent au plus ancien. Consultez [Activité](activity.md).
- **Notifications** : ce qui vous est envoyé et où, ainsi que vos heures de travail. Consultez [Notifications](notifications.md) et [Heures de travail](work-hours.md).
- **Rédaction** : vos signatures et votre façon d’écrire. Consultez [Rédaction](writing.md).
- **Compétences** : les guides que votre Machine suit. Consultez [Compétences](skills.md).
- **Applis** : les applis de The Machine pour votre téléphone et votre ordinateur, puis Claude, ChatGPT et les autres IA que vous avez connectées, avec les autorisations de chacune. Sur un ordinateur, la liste comprend l’application de bureau pour Windows, Mac et Linux, avec **Télécharger** pour Windows et Linux et le **Mac App Store** pour Mac. L’application de **Cet ordinateur** est indiquée. Consultez [L’application mobile](mobile-app.md), [L’application de bureau](desktop-app.md) et [Connecter d’autres IA](ai-connections.md).
- **Modèle** : l’IA qui lit et rédige pour vous, ainsi que ses limites. Consultez [Modèle](model.md). Vous y trouverez aussi **Codex et Claude Code** : consultez [Transférer à Claude Code ou Codex](hand-to-agent.md). Et **Recherche par le sens**, plus bas.

Un onglet sans contenu à afficher est masqué.

## Général

- **Langue et région** : votre **Région** détermine le format des dates, des heures et des nombres (24 oct. ou 24 octobre). **Format de l’heure** permet de choisir le format sur 12 heures (2:05 PM) ou sur 24 heures (14:05). Les tâches, Telegram, le récap et les messages Fleet utilisent ces deux paramètres. Une Machine hébergée utilise le fuseau horaire choisi lors de l’inscription.
- **Langue** : English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. La langue de votre navigateur est sélectionnée par défaut. Le tableau de bord, l’aide, les notifications, Telegram, le récap hebdo et les tâches rédigées par votre Machine changent dès que vous choisissez une langue. Les anciens textes restent inchangés. Vos collègues reçoivent les questions Fleet et Fleet Famille dans leur langue, et les brouillons destinés à d’autres personnes restent dans la langue de leur conversation.
- **Cet appareil** : **Installer l’app**, **Notifications** avec **Envoyer un test**, et **Mode clair**, uniquement pour ce navigateur ou ce téléphone. Consultez [Installer l’app et activer les notifications](phone-app.md). Sur [Omarchy](omarchy.md), vous trouverez aussi **Thème Omarchy**. De la mi-décembre au début janvier, **Look des fêtes** désactive la neige et le chapeau du robot.
- **Saisie vocale** : comment vos paroles sont converties en texte, et quelle voix est utilisée pour Talk live. Consultez [Saisie vocale](voice-input.md) et [Parler en direct](talk-live.md).
- **Ouvrir le navigateur de la Machine ↗** : le navigateur utilisé par votre Machine pour des sites comme LinkedIn.
- **Règles Fleet** : consultez [Règles de partage](sharing-rules.md).
- **Exporter** :
  - **Tout** : tout ce que votre Machine sait, dans un fichier chiffré, à transférer ou à conserver, et **Importer** pour en importer un. Consultez [Transférer vers un autre ordinateur](moving.md).
  - **Connaissances pour une autre IA** : ce que votre Machine a appris, dans des fichiers lisibles par n’importe quelle IA. Consultez [Connaissances pour une autre IA](knowledge-export.md).

## Version

La version utilisée par votre Machine. Les mises à jour s’installent automatiquement. Lorsqu’une nouvelle version est disponible sur une Machine hébergée, **Mettre à jour** l’installe immédiatement. L’installation prend quelques minutes et vos données sont conservées.

Sur votre propre ordinateur, une tâche planifiée installe chaque nouvelle version signée sur Linux, Windows et macOS. Une tâche vous en informe en cas d’échec de la mise à jour ou si elle a une semaine de retard. Consultez [Exécuter The Machine sur votre propre ordinateur](self-hosted-setup.md).

## Recherche par le sens

Dans **Paramètres**, sous **Modèle**. Cette fonction trouve des e-mails, des messages et des notes par leur sujet, et pas seulement par les mots qu’ils contiennent. Sur une Machine hébergée, une petite IA installée sur la Machine s’en charge, sans rien envoyer ailleurs. La fonction est activée à partir de 8 Go de mémoire. Avec 4 Go, activez-la à l’aide de son interrupteur. Elle utilise environ un demi-gigaoctet de mémoire et peut ralentir une Machine très sollicitée. Si elle est désactivée, la préparation d’une tâche recherche toujours les messages associés, à partir des mots utilisés.

Sur votre propre ordinateur, cette option correspond au bloc `embeddings` dans `config.json`. Redémarrez la Machine après toute modification.

## Sur cette Machine

Lorsque votre Machine fonctionne sur votre propre ordinateur, quelques opérations se font dans un terminal :

- Le fichier de paramètres, `config.json` : tous les paramètres au même endroit. Redémarrez la Machine après toute modification.
- `assistant connect` : ajouter une source, comme `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off` : les messages sur Telegram. Consultez [Telegram](telegram.md).
- `assistant doctor` : vérifie tout et affiche une solution pour chaque problème.

## Vos adresses

Toutes les adresses vous appartenant que la Machine a trouvées : vos comptes, vos alias Gmail ou Outlook, votre agenda, ainsi que vos profils Slack et Intercom. Les e-mails et les réunions de toutes ces adresses sont considérés comme les vôtres. **Retirer** une adresse qui ne vous appartient pas.

Une adresse partagée, comme info@ ou un groupe Google, n’est jamais considérée comme la vôtre par défaut. Les adresses dont la propriété n’est pas certaine apparaissent sous **Peut-être à vous**. Choisissez une option :

- **À moi : personne d’autre n’y répond** : l’adresse est considérée comme la vôtre. Les e-mails qui y sont envoyés peuvent devenir vos tâches.
- **À l’équipe : d’autres y répondent aussi** : l’adresse ne vous appartient pas. Les e-mails envoyés uniquement à cette adresse ne génèrent ni tâches ni brouillons pour vous. Ils alimentent quand même le Graph.
- **Pas à moi** : l’adresse ne sera pas considérée comme la vôtre.

Choisissez selon les personnes qui répondent aux messages aujourd’hui. Une boîte d’équipe comme support@ appartient à l’équipe. Une adresse comme partnerships@ à laquelle vous êtes la seule personne à répondre vous appartient. Modifiez ce choix lorsque d’autres personnes commencent à répondre.

L’option **Modifier** sur la ligne de l’adresse permet de changer ce choix plus tard. Votre adresse de connexion personnelle vous appartient toujours.

### Domaines de votre entreprise

Les domaines de vos propres adresses sont considérés comme ceux de votre entreprise. Vous en utilisez un autre, comme acme.co en plus de acme.com ? Saisissez-le sous **Les domaines de votre entreprise**, puis appuyez sur **Ajouter**.

Les personnes de ces domaines sont alors considérées comme des collègues, jamais comme des clients. Leurs conversations n’apparaissent pas dans le Graph d’équipe et aucune organisation n’est créée pour elles. **Retirer** permet de supprimer un domaine. Les domaines de messagerie gratuits, comme gmail.com, ne peuvent pas être ajoutés.

Un alias Gmail vous appartenant peut aussi être indiqué dans le champ **From** d’un brouillon, si Gmail confirme que vous pouvez envoyer des messages depuis cette adresse. Consultez [Gmail](gmail.md#what-it-can-send).
