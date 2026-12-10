---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe4a1b1c61842c82
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA font le travail et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** si un seul modèle s’occupe de tout.

## IA incluse ou votre propre modèle

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’option incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches du quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour le reste. Votre IA utilise les modèles plus puissants de votre forfait. Quand l’option incluse est utilisée, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine quand il ne reste pas assez d’utilisation pour la prochaine demande du mois.

Avec l’option incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre utilisation mensuelle.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre Votre IA dans votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’option incluse continue de fonctionner. Lorsque votre utilisation incluse du mois est épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’option incluse après avoir atteint la limite de votre propre forfait, le travail reprend aussitôt : les limites de votre forfait ne s’appliquent pas à l’option incluse.

Votre modèle ne prend le relais qu’après avoir répondu à un message de test. Si ce n’est pas le cas, l’option incluse continue de fonctionner et **IA** indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre propre modèle.

Si une Machine hébergée n’a aucun modèle d’IA opérationnel, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, la section **Vous attend** l’indique. **Se reconnecter** ouvre Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail en une seule action.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol au même prix.

Quand The Machine renouvelle votre connexion à ChatGPT automatiquement, la ligne indique **Session maintenue par The Machine**. Le renouvellement est effectué à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste opérationnelle et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** l’indique.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous prévient trois jours à l’avance, et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et l’e-mail, s’il n’a pas encore été envoyé. En attendant que vous vous reconnectiez, le travail en arrière-plan est suspendu. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut entraîner ses modèles avec vos chats par défaut. **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais elles prennent plus de temps et consomment davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise **Réflexion faible** par défaut : les résultats sont bons et consomment bien moins votre forfait. Tout changement s’applique à partir du message suivant.

Pour changer le modèle ou le niveau de réflexion d’un seul chat, appuyez sous sa zone de saisie sur le modèle ou le niveau de réflexion. Sélectionnez de nouveau l’option des Paramètres pour suivre ceux-ci.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait impose des limites d’utilisation, comme les limites sur 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la page indique la quantité utilisée et la date de réinitialisation de chaque limite. La lecture ne consomme rien de votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause quand la limite sur 5 heures est utilisée à environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats gardent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent accessibles dans la recherche. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comporte des réinitialisations disponibles, Tâches affiche un court message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite sur 5 heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation disponible, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est suspendu, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comporte des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous l’indique, et la première vérification démarre automatiquement à la réinitialisation de la limite. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première vérification démarre alors automatiquement en quelques minutes. Une clé API dont les limites d’utilisation ne peuvent pas être consultées, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Quand une Machine hébergée propose l’IA incluse, elle vous pose la question suivante dès que la limite est atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail aussitôt. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal. L’IA incluse prend le relais uniquement pendant la durée de la limite, et le tableau de bord indique par exemple : « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18 h 30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois l’utilisation incluse du mois épuisée, la limite s’applique de nouveau comme avant.

Si l’IA incluse est votre modèle principal et que son utilisation du mois est épuisée, le travail attend le mois suivant. Un message l’indique en haut du tableau de bord, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1 janv. » Pour reprendre avant cette date, sélectionnez votre propre modèle dans **Paramètres**, sous **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsque vous atteignez une limite et le travail n’est pas suspendu. Un message s’affiche en haut du tableau de bord : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
