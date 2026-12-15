---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c88f881ec6ca5322
---
**Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un même modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes : en ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons sont générés avec GPT-6.1 Terra, et tout le reste avec GPT-6 Luna. Votre IA utilise les modèles plus performants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la part de votre quota mensuel déjà utilisée et la date de son renouvellement.

La barre est pleine lorsqu’il reste trop peu de quota mensuel pour traiter la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui garantit qu’elles n’épuisent jamais le quota mensuel.

**Votre IA** utilise votre compte ChatGPT, Claude ou une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun modèle ne vous appartenant n’est connecté, l’IA incluse continue de fonctionner. Une fois le quota mensuel inclus épuisé, **Connecter votre propre modèle** s’affiche aussi. Si vous repassez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre modèle ne prend le relais qu’après avoir répondu à un message de test. S’il ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre modèle.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou à Claude n’a pas abouti, un message s’affiche sous **Vous attend** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** relance le travail en un seul appui.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous l’indique. Pendant vos heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, sur Telegram et par e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle votre connexion à ChatGPT elle-même, la ligne affiche **Session maintenue par The Machine**. Le renouvellement est anticipé et effectué à un moment calme, jamais pendant une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue régulièrement, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous prévient et vous recevez un e-mail. À son expiration, vous recevez une notification et un e-mail si celui-ci n’a pas encore été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape, et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos discussions pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais ralentit les réponses et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus de ressources. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons, pour une consommation bien moindre de votre forfait. Tout changement s’applique à partir du message suivant.

Pour modifier ces paramètres dans un seul chat, appuyez sur le modèle ou le niveau de réflexion sous la zone de message. Choisissez de nouveau l’option Paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites sur 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la page indique la part utilisée et la date de réinitialisation de chaque limite. Consulter ces informations ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il est mis en pause lorsque la limite sur 5 heures atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’est jamais mise en pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, la version 6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise de nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT inclut des réinitialisations, **Tâches** affiche un bref message dès que le travail en arrière-plan ralentit : lorsque la limite sur 5 heures atteint environ 65 % ou la limite hebdomadaire environ 90 %. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** remet les limites à zéro après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez pas de réinitialisations, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex est connecté au même compte ChatGPT sur votre Machine. D’ici là, **Tâches** et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est suspendu, puis reprend là où il en était. Rien n’est perdu. Si votre forfait ChatGPT inclut des réinitialisations, **Utiliser une réinitialisation** remet les limites à zéro. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, **Tâches** l’indique, et la première consultation démarre automatiquement dès la réinitialisation. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur ; la première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre ne résout rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas répondre à un court test, atteint sa limite, **Vous attend** affiche : « Votre clé IA atteint sans cesse ses limites, comme c’est le cas des clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, et **Utiliser l’IA incluse** prend le relais en un seul appui.

Si votre fournisseur d’IA refuse votre clé API avant votre première consultation, par exemple parce qu’elle a été supprimée, la première consultation est suspendue. **Vous attend** affiche : « Votre clé API ne fonctionne plus. Ajoutez une nouvelle clé ou utilisez une autre IA. » Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** prend le relais en un seul appui. Dès que la nouvelle clé répond à un court test, la première consultation démarre automatiquement.

Pour les autres limites, si une Machine hébergée propose l’IA incluse, elle vous demande une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet à votre travail de reprendre immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre modèle reste votre modèle principal : l’IA incluse prend le relais uniquement pendant la durée de la limite, et le tableau de bord indique : « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18 h 30. » Après la réinitialisation, votre modèle reprend automatiquement le relais. Une fois le quota mensuel inclus épuisé, le travail est de nouveau suspendu comme avant.

Lorsque l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail attend le début du nouveau mois. Un message en haut du tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour continuer avant cette date, sélectionnez votre propre modèle sous **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais dès qu’une limite est atteinte et le travail n’est pas suspendu. Le haut du tableau de bord affiche : « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, dans la section Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
