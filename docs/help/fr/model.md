---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, à quel niveau de réflexion et quelle part des limites de votre forfait est utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6a43257c9456ca0c
---
**Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer de choix à tout moment. L’option incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. La barre indique quelle part de l’utilisation incluse du mois est consommée et quand elle est réinitialisée.

Avec l’option incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Une fois l’utilisation incluse du mois épuisée, **Connecter votre propre modèle** s’affiche aussi à cet endroit. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Sur une Machine hébergée sans IA fonctionnelle, par exemple si la connexion à ChatGPT ou Claude n’a pas abouti, le message s’affiche sous **Vous attend** : **Se reconnecter** ouvre la page Votre IA, et **Utiliser l’IA incluse** relance le travail en une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne affiche **Session maintenue par The Machine**. Elle est renouvelée à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue régulièrement, votre connexion reste active et l’équipe en est informée. Si ChatGPT vous déconnecte, le message **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle prend fin environ quatre semaines après votre connexion. Le message **Vous attend** s’affiche trois jours avant, et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi que cet e-mail s’il n’a pas encore été envoyé. En attendant de vous reconnecter, les tâches en arrière-plan sont en pause. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre compte s’affichent.

Un niveau de réflexion plus élevé permet de mieux répondre aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Toute modification s’applique à partir du message suivant.

Pour modifier le réglage d’un seul chat, appuyez sur le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez à nouveau l’option Paramètres pour reprendre le réglage défini dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 h et hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et leur date de réinitialisation s’affichent. Consulter ces informations n’utilise pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 h atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne met jamais le travail en pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, la version 6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications utilisent ainsi moins votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il reste des réinitialisations sur votre forfait ChatGPT, Tâches affiche un court message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 h ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. S’il ne reste aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex est connecté au même compte ChatGPT sur votre Machine. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT inclut des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans Codex connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe, et cette première consultation se lance automatiquement lorsque la limite est réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur ; la première consultation se lance alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Sur une Machine hébergée qui propose l’IA incluse, une fois la limite atteinte, un message vous demande : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet à votre travail de reprendre immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse prend le relais uniquement pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement. Une fois l’utilisation incluse du mois épuisée, la limite met de nouveau le travail en attente.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, sans mettre le travail en attente. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Modifier le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le modifier sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez les articles [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
