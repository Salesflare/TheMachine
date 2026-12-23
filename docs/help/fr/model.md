---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 348eef000b7ea857
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes : en ajouter, en changer ou en supprimer une ne change rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons, GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. Quand l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine quand le quota restant pour le mois est insuffisant pour traiter la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser le quota du mois.

**Votre IA** utilise la connexion à votre compte ChatGPT, Claude ou à une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucune IA personnelle n’est connectée, l’IA incluse continue de fonctionner. Quand le quota mensuel de l’IA incluse est épuisé, **Connecter votre propre modèle** s’affiche aussi. Passer à l’IA incluse une fois la limite de votre forfait atteinte permet de reprendre le travail immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** sollicite à nouveau votre IA.

Sur une Machine hébergée sans IA opérationnelle, par exemple si la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail en une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : ses réponses sont plus rapides que celles de GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant les heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail indiquant le nombre de messages en attente. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Elle renouvelle la connexion à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste active et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait ChatGPT ou Claude personnel peut entraîner les modèles avec vos conversations par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Directement dans ChatGPT

Sur votre propre ordinateur, votre Machine peut proposer **Continuer avec ChatGPT** dans **Paramètres**, **Modèle** (désactivé pour l’instant, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, ce qui accélère les réponses : réponses, questions dans Recherche et Aide, modifications d’un brouillon. Comme auparavant, cette utilisation est comptabilisée dans votre forfait ChatGPT.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Les questions posées par un membre de votre Fleet Famille n’utilisent jamais cette connexion.

Connectez-vous dans un navigateur sur l’ordinateur où votre Machine fonctionne. La connexion se fait sur la page de ChatGPT, et votre Machine ne conserve la connexion que sur cet ordinateur.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez : elle concerne les comptes rendus, les synthèses et les brouillons qu’elle prépare. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir ce qu’ont utilisé vos applications et définir une limite pour chacune. Lorsque **Limite d’utilisation atteinte** s’affiche, ces réponses sont suspendues jusqu’à ce que ChatGPT ait de nouveau du quota.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats liés aux tâches et à l’Aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Quand une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle sélectionné ne change pas, et un modèle que vous supprimez reste supprimé. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et consomment beaucoup moins de votre forfait. Tout changement s’applique à partir du message suivant.

Pour le modifier dans un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de message. Choisissez de nouveau l’option Paramètres pour suivre les paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, l’écran indique la part utilisée et la date de réinitialisation de chaque limite. Le consulter ne consomme rien de votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan préserve de la marge pour vos propres chats. Il se met en pause quand la limite de 5 heures est atteinte à environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol le plus récent de votre liste qui répond aux critères et provient du même fournisseur. Si aucun Sol ne figure dans la liste, votre Machine en ajoute un lorsqu’elle trouve un modèle éligible. D’ici là, ou si vous supprimez le seul Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’application qui ne nécessitent clairement aucune action, afin que les vérifications consomment moins de votre forfait. Ces messages restent accessibles dans la recherche. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il reste des réinitialisations dans votre forfait ChatGPT, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est suspendu, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT inclut des réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Dans les autres cas, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe et cette première vérification démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur ; la première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini incapable de réussir un court test, atteint sa limite, **Vous attend** affiche « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas des clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA, et **Utiliser l’IA incluse** permet de passer à cette option en une seule pression.

Si votre IA ne répond pas à temps à son court test, ou si OpenClaw est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Un nouvel essai aura lieu dans quelques minutes. » Vous n’avez rien à faire : le test est relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre facturation avant votre première vérification, par exemple parce que la clé a été supprimée, cette vérification est suspendue. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de passer à cette option en une seule pression. Une fois que la nouvelle clé répond à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous pose la question suivante une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** vous permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord affiche « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement le relais. Lorsque le quota mensuel de l’IA incluse est épuisé, le travail est de nouveau suspendu comme auparavant.

Quand l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail attend le mois suivant. Un message s’affiche alors en haut du tableau de bord, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour reprendre le travail avant cette date, passez à votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine a un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est suspendu. Un message s’affiche en haut du tableau de bord : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec le modèle de secours opérationnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. En l’absence de modèle de secours opérationnel, la tâche est suspendue et de nouvelles tentatives sont effectuées pendant six heures au maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** dans **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
