---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 19e90604f49b0503
---
**Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connectée, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** s’il s’occupe de tout.

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer d’option à tout moment. L’option Inclus ne nécessite aucune connexion et utilise de petits modèles adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons, GPT-6 Luna pour tout le reste. L’option Votre IA utilise les modèles plus performants de votre forfait. La barre indique la part de votre utilisation mensuelle incluse déjà consommée et la date de réinitialisation.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’option Inclus continue de fonctionner. Une fois votre utilisation mensuelle incluse épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’option Inclus après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’option Inclus.

Sur une Machine hébergée avec une connexion ChatGPT, le modèle principal est GPT-6.2 Sol. Il fournit des réponses plus rapides que GPT-6.1 Sol, au même prix.

Quand The Machine renouvelle elle-même votre connexion ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous prévient et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi que cet e-mail s’il n’a pas encore été envoyé. En attendant que vous vous reconnectiez, le travail en arrière-plan est en pause. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Un forfait ChatGPT ou Claude personnel peut utiliser vos chats pour entraîner ses modèles par défaut. **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Vous ne voyez que les modèles et les niveaux proposés par votre compte.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais ralentit les réponses et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles, et consomme le plus. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et consomment beaucoup moins de votre forfait. Tout changement s’applique à partir du message suivant.

Pour ne changer le modèle ou le niveau de réflexion que pour un chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Pour revenir aux paramètres, choisissez de nouveau l’option Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, vous pouvez voir la part utilisée et la date de réinitialisation de chaque limite. Consulter vos messages ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause quand vous avez utilisé environ 65 % de la limite de 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol. Dans ce cas, GPT-6.2 ne réutilise pas ses instructions en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent manifestement aucune action, pour que les vérifications consomment moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose encore de réinitialisations, Tâches affiche une courte ligne lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Elle indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque la ligne jusqu’à la réinitialisation de cette limite. Si vous n’avez pas de réinitialisations, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex est connecté sur votre Machine au même compte ChatGPT. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration. Vous pourrez vous connecter avec un code, comme pour votre connexion ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, vous voyez la limite atteinte et sa date de réinitialisation. Le travail reprend ensuite là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe et la première vérification démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première vérification démarre alors automatiquement en quelques minutes.

## Avec un modèle de secours

Si votre Machine a un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail ne s’interrompt pas. En haut du tableau de bord, vous voyez « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez les guides [ChatGPT](chatgpt.md), [Mistral](mistral.md) et [des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
