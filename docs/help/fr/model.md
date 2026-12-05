---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6e7088e0ae28dd37
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA font le travail et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** si un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le propose, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’option incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches du quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus performants de votre forfait. La barre indique la part de votre utilisation mensuelle incluse déjà consommée et la date de réinitialisation.

Avec l’option incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre utilisation mensuelle.

**Votre IA** utilise votre connexion ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre Votre IA dans votre compte, où vous pouvez vous connecter. Tant qu’aucun de vos modèles n’est connecté, l’option incluse continue de fonctionner. Une fois votre utilisation mensuelle incluse épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous repassez à l’option incluse après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’option incluse.

Sur une Machine hébergée avec une connexion ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Lorsque The Machine renouvelle elle-même votre connexion ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée. Si ChatGPT vous déconnecte, **Vous attend** vous l’indique.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous l’indique et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et un e-mail si celui-ci n’a pas encore été envoyé. En attendant que vous vous reconnectiez, les tâches en arrière-plan sont en pause. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais ralentit le modèle et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et votre forfait est bien moins sollicité. La modification s’applique à partir du message suivant.

Pour changer le réglage d’un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Sélectionnez de nouveau l’option Paramètres pour suivre les réglages de Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et la date de chaque réinitialisation s’affichent. La consultation ne consomme jamais votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause à environ 65 % de la limite de 5 heures. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de la semaine par jour. Une connexion sans limite, comme une clé API, ne se met jamais en pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action, afin de réduire la consommation de votre forfait. Ces messages restent consultables. Les messages rédigés par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose encore de réinitialisations, la section Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Le message indique le niveau d’utilisation et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après votre confirmation. × masque le message jusqu’à la réinitialisation de la limite concernée. Si vous n’avez aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine voit et utilise les réinitialisations dès que Codex est connecté au même compte ChatGPT que celui de votre Machine. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, vous voyez la limite atteinte et sa date de réinitialisation. Le travail est mis en pause, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique, et la première lecture démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur ; la première lecture démarre alors automatiquement en quelques minutes.

Lorsqu’une Machine hébergée qui propose l’IA incluse atteint sa limite, elle vous demande : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet au travail de reprendre immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre modèle reste le modèle principal : l’IA incluse prend le relais uniquement jusqu’à la réinitialisation de la limite, et le tableau de bord indique « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre modèle reprend automatiquement le relais. Une fois votre utilisation mensuelle incluse épuisée, la limite s’applique de nouveau comme avant.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, sans mettre le travail en pause. En haut du tableau de bord, vous voyez « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
