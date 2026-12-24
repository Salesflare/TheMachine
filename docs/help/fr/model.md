---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 7bedea13f4bd5d01
---
**Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne indique à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes. En ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus légers, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Pendant que l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine quand il ne vous reste pas assez d’utilisation pour la prochaine demande du mois.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou à un autre service d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, **IA** l’indique et l’IA incluse continue de fonctionner. Quand vous avez épuisé votre quota mensuel inclus et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche également.

Passer à l’IA incluse après avoir atteint la limite de votre propre forfait permet de reprendre le travail immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA prend le relais uniquement après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une demande à votre IA.

Sur une Machine hébergée sans IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la page Votre IA, et **Utiliser l’IA incluse** relance le travail d’une simple pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant les heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Si vous n’êtes toujours pas connecté trois jours plus tard, vous recevez un autre e-mail qui indique combien de messages sont en attente. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Elle renouvelle la connexion à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous en informe trois jours à l’avance et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan est en attente jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos discussions pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Accéder directement à ChatGPT

Sur votre propre ordinateur, votre Machine peut proposer **Continuer avec ChatGPT** dans **Paramètres**, **Modèle** (désactivé pour l’instant, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, pour obtenir des réponses plus rapidement : réponses, questions dans Recherche et Aide, modifications d’un brouillon. Comme auparavant, elles comptent dans votre forfait ChatGPT.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Une question posée par un membre de votre Fleet Famille n’utilise jamais cette connexion.

La connexion se fait sur la page de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où votre Machine s’exécute, la session s’ouvre automatiquement à votre retour. Dans un autre navigateur, vous devez copier une adresse à la fin : après avoir confirmé, une page qui ne s’ouvre pas s’affiche. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

Votre Machine conserve la connexion uniquement sur son propre ordinateur. Une fois connecté, vous pouvez le voir et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un paramètre : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et régler **Use ChatGPT plan** sur **Allowed**. Avant cela, ChatGPT indique que votre organisation restreint l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** contient le texte à transmettre. Appuyez ensuite de nouveau sur **Continuer avec ChatGPT**.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez. Elle concerne les révisions, les synthèses et les brouillons que votre Machine prépare. Ces messages sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir ce que vos applications ont utilisé et définir une limite pour chacune. Quand le message **Limite d’utilisation atteinte** s’affiche, les réponses sont en attente jusqu’à ce que ChatGPT soit de nouveau disponible.

**Se déconnecter** met fin à la session sur ChatGPT et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion dans les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Quand une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle actuellement sélectionné reste le même, et un modèle que vous supprimez le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Le changement s’applique à partir du message suivant.

Pour le modifier pour un seul chat, appuyez sur le modèle ou le niveau de réflexion sous la zone de saisie du message. Choisissez de nouveau l’option Paramètres pour suivre les paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, par exemple les limites sur 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, vous pouvez voir la part utilisée et la date de réinitialisation de chaque limite. Consulter les informations ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque vous atteignez environ 65 % de la limite sur 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol le plus récent de votre liste qui répond aux critères, chez le même fournisseur. Si votre liste ne contient aucun Sol, votre Machine en ajoute un lorsqu’elle trouve un modèle admissible. Jusque-là, ou si vous supprimez le seul Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache, et consomme donc davantage votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action, pour que les vérifications consomment moins votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations disponibles, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite sur 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois que Codex sur votre Machine est connecté au même compte ChatGPT. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique quelle limite a été atteinte et quand elle sera réinitialisée. Le travail est en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe et la première consultation démarre automatiquement dès la réinitialisation. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail est alors en attente pendant une demi-heure entre chaque nouvelle tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un bref test, atteint sa limite, **Vous attend** indique : « Votre clé IA atteint constamment ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de basculer d’une simple pression.

Si votre IA ne répond pas à son bref test à temps, ou si elle est encore en cours de démarrage, Tâches indique : « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test est relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre facturation avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est en attente. **Vous attend** indique : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** permet de basculer d’une simple pression. Une fois que la nouvelle clé répond à un bref test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande, une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste le modèle principal : l’IA incluse prend le relais uniquement tant que la limite s’applique. Le tableau de bord indique : « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement. Une fois le quota mensuel de l’IA incluse épuisé, le travail est de nouveau en attente comme auparavant.

Lorsque le quota mensuel de l’IA incluse est épuisé et que vous êtes également connecté à ChatGPT ou Claude, ce service effectue le travail jusqu’au début du mois suivant. Le tableau de bord l’indique, par exemple : « Le quota de l’IA incluse est épuisé jusqu’au 1er janvier. ChatGPT effectue le travail d’ici là. » L’IA incluse reprend ensuite automatiquement. Une clé API ne prend le relais que si elle exécutait déjà votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette option, y compris les mois suivants. Vous pouvez la réactiver dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA, ou si elle a elle aussi atteint sa limite, le travail est en attente. Le tableau de bord l’indique, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1er janvier. »

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail n’est pas interrompu. Le tableau de bord indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est en attente et réessaie pendant six heures au maximum. Les nouvelles tâches continuent de démarrer avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le modifier sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
