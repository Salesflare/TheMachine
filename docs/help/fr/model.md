---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: bb980f6589511ca1
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA s’occupent de vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne indique à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes. En ajouter une, la remplacer ou la supprimer ne change rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le permet, **IA** vous propose de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches courantes : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Tant que l’IA incluse fonctionne, une barre indique la part utilisée ce mois-ci et la date de réinitialisation.

La barre est pleine quand le reste du mois ne suffit plus pour traiter la prochaine demande.

Avec l’IA incluse, moins de tâches sont rédigées à l’avance, à un rythme qui permet de ne jamais épuiser votre forfait du mois.

**Votre IA** utilise votre connexion ChatGPT, Claude ou à une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun modèle à vous n’est connecté, l’IA incluse continue de fonctionner. Lorsque l’utilisation incluse du mois est épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait personnel, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA prend le relais uniquement après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** sollicite à nouveau votre IA.

Sur une Machine hébergée sans IA fonctionnelle, par exemple si la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** relance le travail en une seule action.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol. Il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion ChatGPT expire, **Vous attend** vous en informe. Pendant les heures de travail, votre Machine vous prévient aussi une fois par notification téléphonique, Telegram et e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail indiquant le nombre de messages en attente. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle votre connexion ChatGPT automatiquement, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à plusieurs reprises, votre connexion reste active et l’équipe en est informée.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Après l’expiration, vous recevez une notification et, si vous ne l’avez pas déjà reçu, cet e-mail. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une seule étape, et le travail reprend aussitôt.

Par défaut, un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles. **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque la ligne.

## Accéder directement à ChatGPT

Sur votre propre ordinateur, votre Machine peut proposer **Continuer avec ChatGPT** dans **Paramètres**, **Modèle** (désactivé pour le moment, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, pour obtenir des réponses plus rapidement : réponses aux messages, questions dans Recherche et Aide, modifications apportées à un brouillon. Comme auparavant, elles sont comptabilisées dans votre forfait ChatGPT.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Les questions posées par une personne de votre Fleet Famille n’utilisent jamais cette connexion.

La connexion se fait sur le site de ChatGPT. Dans l’application The Machine sur votre téléphone ou ordinateur, ainsi que sur l’ordinateur où votre Machine fonctionne, la connexion est rétablie automatiquement. Dans un autre navigateur, vous devez copier une adresse à la fin de la procédure : après avoir accepté, une page s’affiche, mais ne s’ouvre pas. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

Votre Machine conserve la connexion uniquement sur son propre ordinateur. Une fois connecté, vous pouvez la consulter et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un réglage : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et régler **Utiliser le forfait ChatGPT** sur **Autorisé**. D’ici là, ChatGPT indique que votre organisation restreint l’accès. Vous n’êtes pas l’administrateur ? **Copier une note à leur envoyer** fournit le texte à transmettre. Appuyez ensuite à nouveau sur **Continuer avec ChatGPT**.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez. Elle concerne les analyses, les synthèses et les brouillons préparés par votre Machine. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez consulter l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont suspendues jusqu’à ce que ChatGPT puisse les traiter à nouveau.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Vos autres connexions ChatGPT restent inchangées.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est publiée, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle sélectionné ne change pas, et un modèle que vous avez supprimé reste supprimé. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé permet de mieux répondre aux questions difficiles, mais les réponses prennent plus de temps et consomment davantage de votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons tout en utilisant beaucoup moins de votre forfait. Tout changement s’applique à partir du message suivant.

Pour modifier le réglage d’un seul chat, appuyez sur le modèle ou le niveau de réflexion sous sa zone de message. Choisissez de nouveau l’option Paramètres pour suivre le réglage défini dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites sur 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, cette section indique la part utilisée et la date de réinitialisation de chaque limite. Consulter ces informations ne consomme pas votre forfait.

## De la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il s’interrompt lorsque vous avez utilisé environ 65 % de la limite sur 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais suspendue.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol le plus récent de votre liste qui remplit les conditions requises chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle trouve un modèle admissible. En attendant, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours pour le travail en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Si vous utilisez une connexion ChatGPT avec une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque cette option est autorisée. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les infolettres, les promotions et les notifications d’application qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose encore de réinitialisations, Tâches affiche un court message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite sur 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites à zéro après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez pas de réinitialisations, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations lorsque Codex est connecté sur votre Machine au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique quelle limite a été atteinte et quand elle sera réinitialisée. Le travail est suspendu, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT permet des réinitialisations, **Utiliser une réinitialisation** relance les limites à zéro. Sur une Machine hébergée sans connexion Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page ChatGPT correspondante.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe, et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur : la première consultation démarrera automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Le travail est alors suspendu pendant une demi-heure entre chaque tentative.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini incapable de réussir un court test, atteint sa limite, **Vous attend** affiche : « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé pour laquelle la facturation est activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA et **Utiliser l’IA incluse** permet de passer à l’IA incluse en une seule action.

Si votre IA ne répond pas à son court test à temps, ou si OpenClaw est encore en cours de démarrage, Tâches affiche : « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test sera relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou sa facturation avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est suspendue. **Vous attend** affiche : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** permet de passer à l’IA incluse en une seule action. Dès que la nouvelle clé répond à un court test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée proposant l’IA incluse pose la question suivante une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** vous permet de reprendre immédiatement le travail. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal. L’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique : « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre modèle reprend automatiquement le relais. Une fois l’utilisation incluse du mois épuisée, la limite vous suspend à nouveau comme auparavant.

Lorsque l’IA incluse est votre modèle principal et que son utilisation du mois est épuisée, le travail est suspendu jusqu’au début du mois suivant. Un message s’affiche alors en haut du tableau de bord, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour reprendre avant cette date, passez à votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail n’est pas suspendu. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, le travail est de nouveau suspendu.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est suspendue et réessaie pendant six heures au maximum. Les nouvelles tâches continuent de démarrer avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
