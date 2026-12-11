---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 2ce0bdc7b0378a25
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Sur les Machines hébergées qui le proposent, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer de choix à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour la prochaine requête du mois.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun modèle à vous n’est connecté, l’IA incluse continue de fonctionner. Lorsque votre quota mensuel d’IA incluse est épuisé, **Connecter votre propre modèle** s’affiche également. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre modèle ne prend le relais qu’après avoir répondu à un message de test. Si ce n’est pas le cas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre modèle.

Sur une Machine hébergée sans IA fonctionnelle, par exemple si la connexion à ChatGPT ou Claude n’a pas abouti, le message apparaît sous **Vous attend** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail en une seule action.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : ses réponses sont plus rapides que celles de GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous prévient également une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne affiche **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous en informe trois jours à l’avance et vous recevez un e-mail. À l’expiration, vous recevez une notification et l’e-mail si vous ne l’avez pas déjà reçu. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais ralentit le traitement et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et la consommation de votre forfait est bien moindre. Le changement s’applique à partir du message suivant.

Pour ne changer le modèle que dans un chat, touchez le modèle ou le niveau de réflexion sous la zone de saisie. Sélectionnez de nouveau l’option Paramètres pour suivre les paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la page indique la part utilisée et la date de réinitialisation de chaque limite. Consulter ces informations ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 heures atteint environ 65 %. Les vérifications des nouveaux messages se poursuivent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle, GPT-6 Luna avec ChatGPT ou Haiku avec Claude, écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables dans les résultats de recherche. Les messages d’une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations restantes, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si aucune réinitialisation ne reste, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine peut voir et utiliser les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsqu’une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et la date de sa réinitialisation. Le travail attend, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page ChatGPT correspondante.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédit, rechargez-le auprès de votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Sur une Machine hébergée qui propose l’IA incluse, une fois la limite atteinte, un message vous demande : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message apparaît à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal. L’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique : « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre modèle reprend automatiquement le relais. Une fois le quota mensuel de l’IA incluse épuisé, la limite s’applique de nouveau comme avant.

Lorsque l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail attend le début du nouveau mois. Un message en haut du tableau de bord vous en informe, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1 janv. » Pour continuer avant cette date, passez à votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsque vous atteignez une limite et le travail ne s’interrompt pas. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est celui que le reste de The Machine utilise. Sur une Machine hébergée, changez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez les articles [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
