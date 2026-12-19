---
title: Paramètres
area: settings
summary: Où trouver chaque paramètre, du mode clair à la sécurité et à votre compte.
covers: settings:general
code: dashboard.html
order: 1
translated: 849b22af0209212d
---
Ouvrez **Paramètres** avec la roue dentée en haut. Les onglets :

- **Compte** : **Vos adresses** (celles qui sont considérées comme les vôtres) et **Se déconnecter**, en haut. Sur une Machine hébergée, vous trouverez aussi votre forfait, vos factures, vos sauvegardes, Fleet, vos amis, vos informations de connexion et vos données, avec **Résilier le forfait** et **Supprimer le compte** tout en bas. Sur une Machine installée sur votre ordinateur et associée au Network : votre Fleet, votre nom d’utilisateur, vos amis et vos informations de connexion, chacun avec un lien vers la section correspondante de votre compte (où vous connecter), et **Supprimer le compte** en bas. Si elle n’est pas encore associée : **Rejoindre le Network**, en haut. Consultez [Forfaits et facturation](plans-and-billing.md).
- **Général** : la langue et la région, cet appareil, la saisie vocale, le navigateur de votre Machine, votre Fleet, l’exportation et l’importation, ainsi que la version installée. Sans onglet Compte, **Rejoindre le Network** apparaît à la fin.
- **Sécurité** : Standard ou Prudent. Consultez [Niveaux de sécurité](security-levels.md). Vous trouverez aussi **Accès du support** lorsqu’il est activé : consultez [Contacter le support](get-support.md#support-access).
- **Activité** : tout ce que The Machine a fait pour vous, du plus récent au plus ancien. Consultez [Activité](activity.md).
- **Notifications** : où vous les recevez et vos heures de travail. Consultez [Notifications](notifications.md) et [Heures de travail](work-hours.md).
- **Rédaction** : vos signatures et votre façon d’écrire. Consultez [Rédaction](writing.md).
- **Applis** : les applis de The Machine pour votre téléphone et votre ordinateur, puis Claude, ChatGPT et les autres IA que vous avez connectées, ainsi que les actions qu’elles peuvent effectuer. Sur un ordinateur, la liste comprend l’appli pour Windows, Mac et Linux, avec **Télécharger** pour Windows et Linux et le **Mac App Store** pour Mac. L’appli utilisée sur **Cet ordinateur** est indiquée. Consultez [L’application mobile](mobile-app.md), [L’application de bureau](desktop-app.md) et [Connecter d’autres IA](ai-connections.md).
- **Modèle** : l’IA qui lit et rédige pour vous, et ses limites. Consultez [Modèle](model.md). Vous trouverez aussi **Codex et Claude Code** : consultez [Transférer à Claude Code ou Codex](hand-to-agent.md). Et **Recherche par le sens**, plus bas.

Un onglet sans contenu est masqué.

## Général

- **Langue et région** : votre **Région** détermine l’affichage des dates, des heures et des nombres (24 oct. ou 24 octobre). **Format de l’heure** permet de choisir le format sur 12 heures (2:05 PM) ou sur 24 heures (14:05). Les tâches, Telegram, le récap et les messages Fleet respectent ces deux paramètres. Une Machine hébergée utilise le fuseau horaire choisi lors de l’inscription.
- **Langue** : English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 ou Русский. La langue de votre navigateur est utilisée par défaut. Le tableau de bord, l’aide, les notifications, Telegram, le récap hebdo et les tâches rédigées par votre Machine changent dès que vous choisissez une langue. Les anciens textes restent tels quels. Vos collègues reçoivent les questions Fleet et Famille dans leur langue, et les brouillons destinés à d’autres personnes restent dans la langue de leur conversation.
- **Cet appareil** : **Installer l’app**, **Notifications** avec **Envoyer un test**, et **Mode clair**, pour ce navigateur ou ce téléphone uniquement. Consultez [Installer l’app et activer les notifications](phone-app.md). Sur [Omarchy](omarchy.md), vous trouverez aussi **Thème Omarchy**. De la mi-décembre au début janvier, **Look des fêtes** désactive la neige et le chapeau du robot.
- **Saisie vocale** : comment vos paroles sont converties en texte et quelle voix est utilisée pour Talk live. Consultez [Saisie vocale](voice-input.md) et [Parler en direct](talk-live.md).
- **Ouvrir le navigateur de la Machine ↗** : le navigateur utilisé par votre Machine pour des sites comme LinkedIn.
- **Règles Fleet** : consultez [Règles de partage](sharing-rules.md).
- **Exporter** :
  - **Tout** : toutes les connaissances de votre Machine dans un seul fichier chiffré, pour les transférer ou les conserver, et **Importer** pour importer un fichier. Consultez [Transférer vers un autre ordinateur](moving.md).
  - **Connaissances pour une autre IA** : ce que votre Machine a appris, dans des fichiers lisibles par n’importe quelle IA. Consultez [Connaissances pour une autre IA](knowledge-export.md).

## Version

La version utilisée par votre Machine. Les mises à jour s’installent automatiquement. Lorsqu’une nouvelle version est prête sur une Machine hébergée, **Mettre à jour** l’installe immédiatement. L’opération prend quelques minutes et vos données sont conservées. **Code source** ouvre le code de la version installée.

Sur votre propre ordinateur, une tâche planifiée installe chaque nouvelle version signée sur Linux, Windows et macOS. Une tâche vous en informe si une mise à jour échoue ou a plus d’une semaine de retard. Consultez [Exécuter The Machine sur votre propre ordinateur](self-hosted-setup.md).

## Recherche par le sens

Dans **Paramètres**, ouvrez **Modèle**. Cette fonction recherche les e-mails, les messages et les notes en fonction de leur sujet, pas seulement des mots qu’ils contiennent. Sur une Machine hébergée, une petite IA installée sur la Machine s’en charge, sans rien envoyer ailleurs. La fonction est activée à partir de 8 Go de mémoire. Avec 4 Go, activez-la avec son interrupteur. Elle utilise environ un demi-gigaoctet, ce qui peut ralentir une Machine très sollicitée. Si elle est désactivée, la préparation d’une tâche recherche quand même les messages associés en fonction des mots utilisés.

Sur votre propre ordinateur, il s’agit du bloc `embeddings` dans `config.json`. Redémarrez la Machine après toute modification.

## Sur cette Machine

Lorsque votre Machine tourne sur votre propre ordinateur, quelques opérations sont effectuées dans un terminal :

- Le fichier de paramètres, `config.json` : tous les paramètres au même endroit. Redémarrez la Machine après toute modification.
- `assistant connect` : ajouter une source, comme `assistant connect gmail` ou `assistant connect outlook`.
- `assistant telegram on` ou `off` : les messages sur Telegram. Consultez [Telegram](telegram.md).
- `assistant doctor` : vérifie tout et affiche une solution pour chaque problème.

## Vos adresses

Toutes les adresses que votre Machine a trouvées : celles de vos comptes, vos alias Gmail ou Outlook, votre agenda et vos profils Slack et Intercom. Les e-mails et les réunions de ces adresses sont considérés comme venant de vous. **Retirer** une adresse qui n’est pas la vôtre.

Une adresse partagée, comme info@ ou un groupe Google, n’est jamais considérée comme la vôtre à elle seule. Les adresses dont votre Machine n’est pas sûre apparaissent sous **Peut-être à vous**. Choisissez une option :

- **À moi : personne d’autre n’y répond** : l’adresse est considérée comme la vôtre. Les e-mails qui lui sont envoyés peuvent devenir vos tâches.
- **À l’équipe : d’autres y répondent aussi** : l’adresse n’est pas considérée comme la vôtre. Les e-mails envoyés uniquement à cette adresse ne génèrent pas de tâches ni de brouillons pour vous. Ils contribuent quand même au Graph.
- **Pas à moi** : l’adresse ne sera pas considérée comme la vôtre.

Choisissez en fonction de la personne qui répond aux messages aujourd’hui. Une boîte d’équipe comme support@ appartient à l’équipe. Une adresse comme partnerships@, à laquelle vous êtes la seule personne à répondre, est à vous. Modifiez ce choix quand d’autres personnes commencent à y répondre.

**Modifier** sur la ligne correspondante vous permet de changer ce choix plus tard. Votre propre adresse de connexion est toujours considérée comme la vôtre.

### Les domaines de votre entreprise

Les domaines de vos propres adresses sont considérés comme ceux de votre entreprise. Vous utilisez aussi un autre domaine, comme acme.co en plus de acme.com ? Saisissez-le sous **Les domaines de votre entreprise**, puis appuyez sur **Ajouter**.

Les personnes qui utilisent ces domaines sont alors considérées comme des collègues, jamais comme des clients : leurs fils de discussion n’apparaissent pas dans le Graph d’équipe, et aucune organisation n’est créée pour eux. **Retirer** permet de supprimer un domaine. Les domaines de messagerie gratuits comme gmail.com ne peuvent pas être ajoutés.

Un alias Gmail qui vous appartient peut aussi apparaître dans le champ **De** d’un brouillon, si Gmail confirme que vous pouvez envoyer des messages avec cette adresse. Consultez [Gmail](gmail.md#what-it-can-send).
