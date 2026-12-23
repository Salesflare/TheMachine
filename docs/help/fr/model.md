---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: a7f5958c8b2930d4
---
**Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes : en ajouter, en changer ou en supprimer ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de passer de l’un à l’autre à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons, GPT-6 Luna pour tout le reste. Votre propre IA utilise les modèles plus performants de votre forfait. Tant que l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour la prochaine demande avant la fin du mois.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre utilisation du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Lorsque votre utilisation incluse du mois est épuisée, **Connecter votre propre modèle** s’affiche aussi à cet endroit. Si vous passez à l’IA incluse après avoir atteint la limite de votre propre forfait, les tâches reprennent immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre propre modèle prend le relais uniquement après avoir répondu à un message de test. S’il ne répond pas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « La limite d’utilisation de votre IA est atteinte. » **Réessayer** relance une tentative avec votre propre modèle.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de reprendre les tâches d’une simple pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous envoie aussi une seule notification sur votre téléphone, Telegram et par e-mail, selon vos paramètres. **Se reconnecter** relance les tâches en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu en avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste fonctionnelle et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et l’e-mail, s’il n’a pas encore été envoyé. En attendant que vous vous reconnectiez, les tâches en arrière-plan sont suspendues. **Se reconnecter** règle le problème en une étape, et les tâches reprennent immédiatement.

Un forfait ChatGPT ou Claude personnel peut utiliser vos conversations pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque cette ligne.

## Directement avec ChatGPT

Sur votre propre ordinateur, votre Machine peut proposer **Continuer avec ChatGPT** dans **Paramètres**, **Modèle** (désactivé pour le moment, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, pour des réponses plus rapides : réponses aux messages, questions dans Recherche et Aide, modifications d’un brouillon. Comme avant, cela est comptabilisé dans votre forfait ChatGPT.

Connectez-vous à l’aide d’un navigateur sur l’ordinateur où votre Machine fonctionne. La connexion se fait sur la page de ChatGPT, et votre Machine la conserve uniquement sur cet ordinateur.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez. Elle concerne les vérifications, les résumés et les brouillons préparés par votre Machine.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont suspendues jusqu’à ce que ChatGPT puisse de nouveau les fournir.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Votre autre connexion à ChatGPT n’est pas modifiée.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats liés aux tâches et pour Aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà présent dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. La vérification a lieu chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné, et un modèle que vous supprimez le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et la consommation de votre forfait est bien moindre. Toute modification s’applique à partir du message suivant.

Pour modifier le modèle ou le niveau de réflexion d’un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Sélectionnez de nouveau l’option Paramètres pour suivre les paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la part utilisée et la date de réinitialisation de chaque limite s’affichent. La consultation ne consomme pas votre forfait.

## De la marge pour vos propres chats

Les tâches en arrière-plan laissent de la marge pour vos propres chats. Elles sont suspendues lorsque la limite de 5 heures est utilisée à environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’entraîne jamais de suspension.

Si GPT Astra est votre modèle principal, les tâches en arrière-plan utilisent le modèle Sol admissible le plus récent de votre liste, auprès du même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle trouve un modèle admissible. D’ici là, ou si vous supprimez le seul modèle Sol, les tâches en arrière-plan continuent d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, les tâches en arrière-plan utilisent GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages envoyés par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations restantes, Tâches affiche brièvement un message lorsque les tâches en arrière-plan ralentissent : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez pas de réinitialisations, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Les tâches sont suspendues, puis reprennent là où elles en étaient. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe, et cette première vérification démarre automatiquement dès que la limite est réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur ; la première vérification démarre alors automatiquement en quelques minutes. Une clé API dont les limites d’utilisation ne peuvent pas être consultées, par exemple une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Les tâches sont alors suspendues une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop faibles pour votre Machine, et attendre n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un court test, atteint sa limite, **Vous attend** indique : « Votre clé IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de basculer d’une simple pression.

Si votre IA ne répond pas à son court test à temps, ou si OpenClaw est encore en cours de démarrage, Tâches indique : « Votre IA n’a pas encore répondu. Une nouvelle tentative aura lieu dans quelques minutes. » Vous n’avez rien à faire : le test est relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre mode de paiement avant votre première vérification, par exemple parce que la clé a été supprimée, la vérification est suspendue. **Vous attend** indique : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de basculer d’une simple pression. Dès que la nouvelle clé répond à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse pose une question lorsque la limite est atteinte : « La limite de ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre vos tâches immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois l’utilisation incluse du mois épuisée, la limite suspend de nouveau les tâches comme avant.

Lorsque l’IA incluse est votre modèle principal et que son utilisation du mois est épuisée, les tâches sont suspendues jusqu’au mois suivant. Le haut du tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour reprendre avant cette date, passez à votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, et les tâches ne sont pas suspendues. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les suspensions reprennent.

Si le service d’IA d’une tâche est surchargé ou ne répond plus temporairement, la tâche se poursuit avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est suspendue et de nouvelles tentatives ont lieu pendant un maximum de six heures. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Modifier le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
