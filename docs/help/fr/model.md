---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 192cfa6041a3aa67
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA font le travail et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne indique à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle fait tout.

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. Pendant que l’IA incluse fonctionne, une barre indique la part de votre utilisation mensuelle déjà consommée et la date de réinitialisation.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun de vos modèles n’est connecté, l’IA incluse continue de fonctionner. Une fois l’utilisation mensuelle incluse épuisée, **Connecter votre propre modèle** s’affiche aussi. Passer à l’IA incluse après avoir atteint la limite de votre forfait vous permet de reprendre le travail sans attendre : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre IA.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, l’état s’affiche sous **Vous attend** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail d’une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous le signale.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle prend fin environ quatre semaines après votre connexion. **Vous attend** vous prévient trois jours à l’avance, et un e-mail vous en informe. À son expiration, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. En attendant que vous vous reconnectiez, le travail en arrière-plan est suspendu. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion dans les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Vous ne voyez que les modèles et niveaux proposés par votre compte.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais ralentit les réponses et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons, pour une consommation bien moindre de votre forfait. Toute modification s’applique à partir du message suivant.

Pour changer le modèle ou le niveau de réflexion d’un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez de nouveau l’option Paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 h et les limites hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et leur date de réinitialisation s’affichent. Consulter cette page ne consomme pas votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 h atteint environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à ce que la limite hebdomadaire atteigne environ 90 % ; les autres tâches consomment environ un septième de la semaine par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache, ce qui consomme davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables dans les recherches. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il reste des réinitialisations sur votre forfait ChatGPT, Tâches affiche une courte ligne lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 h ou 90 % de la limite hebdomadaire. Elle indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque la ligne jusqu’à la réinitialisation de cette limite. Si aucune réinitialisation n’est disponible, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine voit les réinitialisations et peut les utiliser dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, vous voyez quelle limite a été atteinte et à quelle date elle est réinitialisée. Le travail est suspendu, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comporte des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page ChatGPT correspondante.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur ; la première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre les tentatives.

Sur une Machine hébergée qui propose l’IA incluse, à l’atteinte de la limite, un message vous demande : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** vous permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre modèle reste le modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre modèle reprend automatiquement le relais. Une fois l’utilisation mensuelle incluse épuisée, la limite suspend de nouveau le travail comme auparavant.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, sans suspendre le travail. En haut du tableau de bord, vous voyez « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer le modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
