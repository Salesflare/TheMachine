---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c77c64bb09123d6
---
**Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes. En ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre IA

Lorsque votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et vous pouvez changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches quotidiennes : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus performants de votre forfait. Quand l’IA incluse est utilisée, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour effectuer la prochaine demande ce mois-ci.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota du mois.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre compte d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun modèle personnel n’est connecté, l’IA incluse continue de fonctionner. Lorsque votre quota mensuel d’IA incluse est épuisé, **Connecter votre propre modèle** s’affiche également. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait personnel, le travail reprend aussitôt : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre IA.

Si une Machine hébergée n’a aucune IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la section Votre IA, tandis que **Utiliser l’IA incluse** relance le travail en un clic.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, par Telegram et par e-mail, selon vos paramètres. Si vous êtes toujours déconnecté trois jours plus tard, vous recevez un autre e-mail indiquant le nombre de messages en attente. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Elle renouvelle la connexion à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue constamment, votre connexion reste active et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi que cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend aussitôt.

Un forfait ChatGPT ou Claude personnel peut utiliser vos conversations pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Accès direct à ChatGPT

Sur votre propre ordinateur, votre Machine peut afficher **Continuer avec ChatGPT** sous **Paramètres**, **Modèle** (désactivé pour l’instant, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, pour des réponses plus rapides : réponses, questions dans Recherche et Aide, modifications de brouillon. Comme auparavant, elles sont comptabilisées dans votre forfait ChatGPT.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Une question posée par un membre de votre Fleet Famille n’utilise jamais cette connexion.

La connexion se fait sur la page de ChatGPT, dans un navigateur sur l’ordinateur où votre Machine est installée. Le bouton s’affiche uniquement sur cet ordinateur, pas sur votre téléphone ni sur un autre ordinateur, et votre Machine n’y conserve la connexion que sur cet ordinateur. Une fois connecté, le bouton s’affiche et vous pouvez vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un réglage : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. Jusque-là, ChatGPT indique que votre organisation limite l’accès. Vous n’êtes pas administrateur ? **Copier une note pour votre administrateur** vous permet de copier le texte à lui envoyer. Appuyez ensuite à nouveau sur **Continuer avec ChatGPT**.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez. Elle concerne les comptes rendus, synthèses et brouillons préparés par votre Machine. Ces messages sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir ce que vos applications ont utilisé et fixer une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont en attente jusqu’à ce que ChatGPT puisse de nouveau les traiter.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre compte s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà présent dans votre liste est publiée, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné et tout modèle que vous supprimez le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Tout changement s’applique à partir du message suivant.

Pour ne changer le réglage que dans un chat, appuyez sur le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez de nouveau l’option Paramètres pour suivre les réglages généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires des forfaits ChatGPT ou Claude, leur niveau d’utilisation et la date de réinitialisation de chacune s’affichent. Consulter ces informations n’utilise pas votre forfait.

## De la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque vous atteignez environ 65 % de la limite de 5 heures. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais mise en pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui convient. D’ici là, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol, lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent manifestement aucune action, pour réduire l’utilisation de votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations disponibles, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, rien ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous l’indique et la première vérification démarre automatiquement à la réinitialisation de la limite. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès du fournisseur. La première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Le travail attend alors une demi-heure entre chaque nouvelle tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre n’y change rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un bref test, atteint sa limite, **Vous attend** indique : « Votre clé d’IA atteint constamment ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA et **Utiliser l’IA incluse** permet de passer à l’IA incluse en un clic.

Si votre IA ne répond pas à temps au bref test ou si OpenClaw est toujours en cours de démarrage, Tâches affiche : « Votre IA n’a pas encore répondu. Une nouvelle tentative aura lieu dans quelques minutes. » Vous n’avez rien à faire : le test est automatiquement relancé.

Si votre fournisseur d’IA refuse votre clé API ou votre mode de paiement avant votre première vérification, par exemple parce que la clé a été supprimée, la première vérification est mise en attente. **Vous attend** indique : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de passer à l’IA incluse en un clic. Dès que la nouvelle clé répond à un bref test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse affiche une question dès que la limite est atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord affiche « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre propre modèle reprend automatiquement. Lorsque votre quota mensuel d’IA incluse est épuisé, le travail est mis en attente comme auparavant.

Lorsque l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail attend le début du mois suivant. Un message s’affiche en haut du tableau de bord, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. » Pour reprendre le travail avant cette date, choisissez votre propre modèle sous Paramètres, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail n’est pas mis en attente. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle attend et réessaie pendant six heures maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer le modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
