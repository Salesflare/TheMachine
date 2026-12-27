---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 46f7ee2cb87c6b50
---
**Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise son utilisation : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes : en ajouter, en changer ou en supprimer ne modifie rien ici. Consultez [Changer ou ajouter une IA](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous propose de choisir **Inclus** ou **Votre IA**, et de revenir à votre choix précédent à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons, GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. **IA** indique laquelle travaille. Lorsque l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne vous reste pas assez d’utilisation pour la prochaine demande ce mois-ci.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre utilisation du mois.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre compte d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, **IA** vous l’indique et l’IA incluse continue de fonctionner. Une fois l’utilisation mensuelle de l’IA incluse épuisée, si vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche également.

Passer à l’IA incluse après avoir atteint la limite de votre propre forfait permet au travail de reprendre immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « La limite d’utilisation de votre IA est atteinte. » **Réessayer** demande à nouveau une réponse à votre IA.

Sur une Machine hébergée qui n’a pas d’IA fonctionnelle, par exemple après une connexion ChatGPT ou Claude qui n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** vous permet de vous connecter directement, et **Utiliser l’IA incluse** relance le travail en une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, pour le même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous le signale. Si vous avez déjà utilisé l’IA incluse sur cette Machine, elle s’occupe du travail jusqu’à ce que vous vous reconnectiez.

Pendant vos heures de travail, votre Machine vous avertit également une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail, qui indique combien de messages sont en attente. **Se reconnecter** ouvre le tableau de bord, où vous pouvez vous connecter, et relance le travail en arrière-plan. Le même avertissement s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Elle la renouvelle à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous le signale et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et l’e-mail, s’il n’a pas encore été envoyé. Le travail en arrière-plan attend que vous vous reconnectiez.

**Se reconnecter** vous guide étape par étape : **Ouvrir Claude**, puis coller le code affiché. Votre Machine pose une courte question à Claude et vous indique si la connexion fonctionne. Si vous vous arrêtez en cours de route ou si le code est refusé, votre connexion précédente reste inchangée.

Par défaut, un forfait personnel ChatGPT ou Claude peut utiliser vos discussions pour entraîner ses modèles : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque la ligne.

## Accéder directement à ChatGPT

Avec un forfait ChatGPT, vous pouvez vous connecter à ChatGPT pour The Machine, dans **Paramètres**, **Modèle**. Vos demandes sont alors envoyées directement à ChatGPT, ce qui accélère les réponses : réponses aux messages, questions dans Rechercher et Aide, modifications d’un brouillon. Comme auparavant, elles sont prises en compte dans votre forfait ChatGPT. Cette option est disponible avec ChatGPT Go, Plus, Pro ou Business, mais pas avec un forfait gratuit.

Si votre Machine utilise déjà votre forfait ChatGPT, une carte dans **Tâches** peut vous inviter à vous connecter une nouvelle fois. D’ici là, tout continue de fonctionner comme avant. **Plus tard** masque la carte pendant une semaine. Vous pouvez le faire quelques fois. Le bouton reste disponible dans **Paramètres**, **Modèle**.

Une fois connecté, votre Machine bascule automatiquement. Si votre forfait ne comprend pas le modèle choisi, ou si votre famille pose des questions à votre Machine, elle ne change pas de fonctionnement. **Paramètres**, **Modèle** en indique la raison.

Si votre connexion à ChatGPT expire, votre Machine reprend son fonctionnement précédent et vous invite à vous reconnecter.

Sous **Aussi pour les tâches qu’elle effectue seule**, vous choisissez si cette connexion doit aussi servir aux vérifications, aux notes d’information et aux brouillons.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Si cette option est activée, les informations consultées pour les vérifications, les notes d’information et les brouillons le sont également. Les questions posées par un membre de votre Fleet Famille n’utilisent jamais cette connexion.

La connexion s’effectue sur la page de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où fonctionne votre Machine, vous revenez automatiquement avec une session ouverte. Dans un autre navigateur, vous devez copier une adresse à la fin de la procédure : après avoir confirmé, une page s’affiche, mais ne s’ouvre pas. Copiez son adresse et collez-la dans la fenêtre qui l’attend. Vous l’avez fermée ? **Afficher**, dans **Paramètres**, **Modèle**, permet de la rouvrir.

La connexion est conservée uniquement sur l’ordinateur ou le serveur où fonctionne votre Machine. Une fois connecté, vous pouvez la voir et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un réglage : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. D’ici là, ChatGPT indique que votre organisation restreint l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** contient le texte à transmettre. Reconnectez-vous ensuite.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est un deuxième choix, désactivé jusqu’à ce que vous l’activiez. Il concerne les vérifications, les notes d’information et les brouillons préparés par votre Machine. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT. Vous pouvez y voir l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses attendent que ChatGPT soit à nouveau disponible.

**Se déconnecter** met fin à la session dans ChatGPT et sur votre ordinateur. Votre autre session ChatGPT reste inchangée.

## Modèle et réflexion dans les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle de votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné, et un modèle que vous avez supprimé le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Tout changement prend effet à partir du message suivant.

Pour le modifier dans un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Choisissez à nouveau le paramètre pour reprendre celui des **Paramètres**.

Les vérifications, votre profil et les brouillons préparés à l’avance utilisent leur propre modèle.

## Limites

Si votre forfait prévoit des limites d’utilisation, comme les limites de cinq heures et de la semaine des forfaits ChatGPT ou Claude, leur niveau d’utilisation et leur date de réinitialisation s’affichent. Consulter ces informations ne consomme pas votre forfait.

## De la place pour vos propres chats

Le travail en arrière-plan laisse de la place à vos propres chats. Il se met en pause lorsque vous atteignez environ 65 % de la limite de cinq heures. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne se met jamais en pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui convient. D’ici là, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra ne sert pas de modèle de remplacement en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol, si cette option est disponible. Avec cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT vous laisse des réinitialisations, Tâches affiche brièvement un message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de cinq heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** remet les limites à zéro après votre confirmation. × masque le message jusqu’à la réinitialisation de la limite concernée. Si vous n’avez aucune réinitialisation, aucun message ne s’affiche.

Sur une Machine hébergée, votre Machine peut voir et utiliser les réinitialisations une fois que Codex est connecté sur votre Machine au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option vous connecte à Codex à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail attend, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT vous laisse des réinitialisations, **Utiliser une réinitialisation** remet les limites à zéro. Sur une Machine hébergée où Codex n’est pas connecté, **Activer les réinitialisations** vous connecte d’abord à Codex. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page ChatGPT correspondante.

Si la limite est atteinte avant votre première consultation, Tâches vous l’indique et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte lié à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API dont les limites d’utilisation ne sont pas consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Le travail attend alors une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine. Attendre ne résoudra pas le problème. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas répondre à un court test, atteint sa limite, **Vous attend** indique : « Votre clé d’IA atteint constamment ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de basculer en une seule pression.

Si votre IA ne répond pas à son court test à temps, ou si elle est encore en cours de démarrage, Tâches indique : « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test sera relancé automatiquement.

Si, avant votre première consultation, votre fournisseur d’IA refuse votre clé API ou sa facturation, par exemple parce que la clé a été supprimée, la première consultation attend. **Vous attend** indique : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** permet de basculer en une seule pression. Dès que la nouvelle clé répond à un court test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet à votre travail de reprendre immédiatement. Sous **IA**, vous verrez également : « Votre connexion fonctionne. La limite sera réinitialisée à 16 h 30. » Il n’est pas nécessaire de vous reconnecter lorsque vous atteignez une limite.

Une fois reconnecté à ChatGPT ou Claude, **IA** vérifie la connexion en posant une courte question. Le message indique « Ça fonctionne » ou précise le problème. Après une connexion à ChatGPT, votre Machine doit d’abord redémarrer, ce qui prend environ une minute.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que tant que dure la limite, et le tableau de bord indique : « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18 h 30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois l’utilisation mensuelle de l’IA incluse épuisée, le travail attend comme auparavant.

Si l’utilisation mensuelle de l’IA incluse est épuisée et que vous êtes également connecté à ChatGPT ou Claude, ce service s’occupe du travail jusqu’au début du mois suivant. Le tableau de bord l’indique, par exemple : « L’utilisation de l’IA incluse est épuisée jusqu’au 1er janvier. ChatGPT s’occupe du travail d’ici là. » L’IA incluse reprend alors automatiquement le relais. Une clé API ne prend le relais que si elle exécutait déjà votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à ce fonctionnement, y compris les mois suivants. Vous pouvez le réactiver dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA, ou si elle a également atteint sa limite, le travail attend. Le tableau de bord l’indique, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1er janvier. » Le message peut s’afficher avec une ou deux minutes de retard.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsque vous atteignez une limite. Rien n’attend. Le tableau de bord indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Si aucun modèle de secours ne fonctionne, elle attend et réessaie pendant six heures au maximum. Les nouvelles tâches continuent d’utiliser votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le modifier dans votre page de configuration, sous Votre IA, ou avec **Changer d’IA** sous le modèle. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
