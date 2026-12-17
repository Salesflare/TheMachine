---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3207943318029064
---
Dans **Paramètres**, **Modèle** vous indique quels modèles d’IA font le travail et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise l’usage du modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes : en ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou la vôtre

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de revenir sur votre choix à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus performants de votre forfait. Tant que l’IA incluse fonctionne, une barre indique la part utilisée ce mois-ci et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste plus assez de temps dans le mois pour traiter la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Lorsque le quota mensuel de l’IA incluse est épuisé, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse une fois la limite de votre forfait atteinte, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** vous explique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une demande à votre IA.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, le message s’affiche sous **Vous attend** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** relance le travail en un clic.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous l’indique. Pendant vos heures de travail, votre Machine vous en informe aussi une fois par notification sur votre téléphone, par Telegram et par e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue régulièrement, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi que cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Par défaut, un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Vous ne voyez que les modèles et les niveaux proposés par votre connexion.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle que vous utilisez reste sélectionné, et un modèle que vous supprimez reste supprimé. L’IA incluse conserve ses propres modèles.

Une réflexion plus poussée améliore les réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine commence avec **Réflexion faible** : de bons résultats pour une consommation bien moindre. Les changements s’appliquent à partir du message suivant.

Pour modifier ces paramètres dans un seul chat, appuyez sur le modèle ou le niveau de réflexion sous la zone de message. Sélectionnez de nouveau l’option des paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait a des limites d’utilisation, comme les limites de 5 h et hebdomadaires d’un forfait ChatGPT ou Claude, la barre indique la part utilisée et la date de chaque réinitialisation. Consulter la barre n’utilise pas votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 h est utilisée à environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne met jamais le travail en pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui remplit les conditions. Jusque-là, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours pour le travail en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action, afin de réduire la consommation de votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations restantes, Tâches affiche un court message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 h ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez pas de réinitialisation disponible, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine peut détecter et utiliser les réinitialisations dès que Codex est connecté au même compte ChatGPT sur votre Machine. Jusque-là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et la date de sa réinitialisation. Le travail reprend ensuite là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur ; la première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre les tentatives.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre ne changera rien. Lorsqu’une clé gratuite, ou une clé Gemini incapable de réussir un bref test, atteint sa limite, **Vous attend** affiche : « Votre clé d’IA atteint sans cesse ses limites, comme les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, et **Utiliser l’IA incluse** vous permet de passer à l’IA incluse en un clic.

Si votre fournisseur d’IA refuse votre clé API avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est suspendue. **Vous attend** affiche : « Votre clé API ne fonctionne plus. Ajoutez une nouvelle clé ou utilisez une autre IA. » Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** vous permet de passer à l’IA incluse en un clic. Dès que la nouvelle clé réussit un bref test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous pose la question suivante dès que la limite est atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet au travail de reprendre immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord affiche « IA incluse utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18 h 30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement le relais. Lorsque le quota mensuel de l’IA incluse est épuisé, le travail est de nouveau suspendu, comme auparavant.

Lorsque l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail attend le début du nouveau mois. Le haut du tableau de bord vous l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. » Pour continuer avant cette date, passez à votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, sans interrompre le travail. Le haut du tableau de bord affiche : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** dans **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
