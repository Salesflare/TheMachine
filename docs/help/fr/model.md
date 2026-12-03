---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: e5c778af4a0f6674
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA s’occupent de vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque modèle est associé aux tâches qu’il prend en charge : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus légers, adaptés aux tâches quotidiennes : GPT-6.1 Terra pour les brouillons, GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. La barre indique la part de votre utilisation incluse du mois déjà consommée et la date de sa réinitialisation.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun modèle personnel n’est connecté, l’IA incluse continue de fonctionner. Une fois votre utilisation incluse du mois épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait personnel, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Quand The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste active et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi qu’un e-mail si celui-ci n’a pas encore été envoyé. En attendant que vous vous reconnectiez, les tâches en arrière-plan sont suspendues. **Se reconnecter** règle le problème en une étape, et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre compte s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais ralentit leur génération et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et consomme le plus de ressources. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins utilisé. La modification s’applique à partir du message suivant.

Pour changer le modèle ou le niveau de réflexion d’un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Sélectionnez de nouveau l’option Paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance utilisent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et la date de leur réinitialisation s’affichent. La consultation de vos contenus n’utilise pas votre forfait.

## Réserver de la capacité pour vos chats

Le travail en arrière-plan laisse de la capacité pour vos propres chats. Il est suspendu lorsque la limite de 5 heures atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais suspendue.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas les instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan réutilise votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un modèle léger (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action, afin de réduire l’utilisation de votre forfait. Ces messages restent accessibles dans les résultats de recherche. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations disponibles, la section Tâches affiche un bref message dès que le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, rien ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, les sections Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail reprend ensuite là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, la section Tâches vous en informe, et la première vérification démarre automatiquement à la réinitialisation de la limite. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première vérification démarre alors automatiquement en quelques minutes.

Sur une Machine hébergée qui propose l’IA incluse, le message suivant s’affiche une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement. Quand votre utilisation incluse du mois est épuisée, la limite s’applique de nouveau comme avant.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail n’est pas suspendu. En haut du tableau de bord, un message indique « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les suspensions reprennent.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
