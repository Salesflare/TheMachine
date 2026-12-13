---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3ae29b050dcdb1f1
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un même modèle s’occupe de tout.

## IA incluse ou votre propre modèle

Si votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches du quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste plus assez d’utilisation pour traiter la prochaine demande ce mois-ci.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui ne consomme jamais toute votre utilisation du mois.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Lorsque l’utilisation de l’IA incluse du mois est épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous repassez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre propre modèle prend le relais uniquement après avoir répondu à un message de test. Si ce n’est pas le cas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre propre modèle.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, le message s’affiche sous **Vous attend** : **Se reconnecter** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail en une seule action.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol. Il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous prévient également une fois par notification sur votre téléphone, par Telegram et par e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous en informe trois jours à l’avance, et vous recevez un e-mail. À son expiration, vous recevez une notification et, si vous ne l’avez pas encore reçu, cet e-mail. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque cette ligne.

## Modèle et réflexion dans les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et consomme davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Toute modification s’applique à partir du message suivant.

Pour modifier le modèle ou le niveau de réflexion d’un seul chat, touchez celui qui s’affiche sous la zone de message. Sélectionnez de nouveau l’option Paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance utilisent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites sur 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la quantité utilisée et la date de réinitialisation de chaque limite s’affichent. La consultation ne consomme jamais votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite sur 5 heures est atteinte à environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, par exemple avec une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins votre forfait. Ces messages restent accessibles dans la recherche. Les messages d’une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il vous reste des réinitialisations sur votre forfait ChatGPT, une courte indication s’affiche dans Tâches lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite sur 5 heures ou 90 % de la limite hebdomadaire. Elle indique la quantité utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. Le bouton × masque l’indication jusqu’à la réinitialisation de la limite concernée. Si vous n’avez pas de réinitialisations, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, **Activer les réinitialisations** s’affiche dans Tâches et Paramètres. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre compte ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail attend, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe et cette première vérification démarre automatiquement à la réinitialisation de la limite. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Le travail attend alors une demi-heure entre chaque tentative.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre ne changera rien. Lorsqu’une clé gratuite ou une clé Gemini qui ne peut pas effectuer un court test atteint sa limite, **Vous attend** affiche : « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, et **Utiliser l’IA incluse** bascule vers l’IA incluse en une seule action.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous pose la question dès que la limite est atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal. L’IA incluse ne le remplace que pendant la durée de la limite, et le tableau de bord indique par exemple : « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement. Lorsque l’utilisation mensuelle de l’IA incluse est épuisée, l’attente liée à la limite reprend comme avant.

Lorsque l’IA incluse est votre modèle principal et que son utilisation du mois est épuisée, le travail attend le début du nouveau mois. Un message s’affiche en haut du tableau de bord, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour reprendre le travail avant cette date, sélectionnez votre propre modèle sous **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail ne s’interrompt pas. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
