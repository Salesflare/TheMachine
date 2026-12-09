---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: add3e117906dbbbe
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connectée, par exemple avec ChatGPT. La ligne de chaque modèle précise son rôle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** si un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Si votre compte hébergé le propose, **IA** vous permet de choisir **Inclus** ou **Votre IA**, puis de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra et tout le reste, GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Pendant l’utilisation de l’IA incluse, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Une fois votre quota mensuel inclus épuisé, **Connecter votre propre modèle** s’affiche aussi. En passant à l’IA incluse une fois la limite de votre forfait atteinte, vous pouvez reprendre le travail immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre propre modèle ne prend le relais qu’après avoir répondu à un message de test. Si ce n’est pas le cas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre propre modèle.

Si une Machine hébergée n’a pas d’IA opérationnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, l’état s’affiche sous **Vous attend** : **Se reconnecter** ouvre la page Votre IA et **Utiliser l’IA incluse** permet de reprendre le travail d’une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Quand The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement n’est pas actif ou échoue à répétition, votre connexion fonctionne toujours et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** l’indique.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous en informe trois jours à l’avance et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. En attendant que vous vous reconnectiez, le travail en arrière-plan est suspendu. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et pour l’aide. Vous ne voyez que les modèles et les niveaux proposés par votre compte.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus complexes et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Toute modification s’applique à partir du message suivant.

Pour modifier le réglage d’un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez de nouveau l’option des Paramètres pour suivre les réglages définis dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et de la semaine d’un forfait ChatGPT ou Claude, l’écran indique la part déjà utilisée et la date de réinitialisation de chaque limite. Consulter les informations n’utilise pas votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque vous atteignez environ 65 % de la limite de 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne met jamais le travail en pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’app qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations restantes, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** remet les limites à zéro après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre compte ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail reprend ensuite là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** remet les limites à zéro. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe et la première vérification démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur ; la première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Quand une Machine hébergée propose l’IA incluse, elle vous demande, une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message apparaît à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse prend le relais uniquement pendant la durée de la limite et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18 h 30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement. Lorsque le quota mensuel de l’IA incluse est épuisé, le travail est de nouveau suspendu en attendant.

Si l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail attend le début du mois suivant. Le haut du tableau de bord l’indique, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1er janvier. » Pour reprendre le travail avant cette date, sélectionnez votre propre modèle sous **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail n’est pas suspendu. Le haut du tableau de bord indique « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, le travail est de nouveau suspendu.

## Modifier le modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, vous pouvez le modifier sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
