---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 9cff4d9ebc0e5d1a
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** si un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes. En ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Ajouter une IA ou en changer](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à une utilisation quotidienne : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre propre IA utilise les modèles plus puissants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la quantité de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour traiter la prochaine demande ce mois-ci.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou à une autre IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre IA, l’IA incluse continue de fonctionner. Lorsque le quota mensuel de l’IA incluse est épuisé, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend aussitôt : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre propre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre IA.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail en une seule action.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : ses réponses sont plus rapides que celles de GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous en informe trois jours à l’avance, et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et un e-mail si celui-ci n’a pas déjà été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend aussitôt.

Un forfait ChatGPT ou Claude personnel peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné et tout modèle que vous supprimez le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé permet de mieux répondre aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Tout changement s’applique à partir du message suivant.

Pour modifier le réglage d’un seul chat, touchez le modèle ou le niveau de réflexion sous sa zone de saisie. Sélectionnez à nouveau l’option des Paramètres pour suivre les réglages des Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait a des limites d’utilisation, comme les limites de 5 h et hebdomadaires d’un forfait ChatGPT ou Claude, la quantité utilisée et la date de réinitialisation de chaque limite s’affichent. Les recherches n’utilisent pas votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il s’interrompt lorsque la limite de 5 h atteint environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol le plus récent de votre liste qui répond aux critères, chez le même fournisseur. Si la liste ne contient aucun modèle Sol, votre Machine en ajoute un dès qu’elle en trouve un qui répond aux critères. En attendant, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est jamais utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions en cache et consomme donc davantage votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, promotions et notifications d’applications qui ne nécessitent clairement aucune action, afin que les vérifications utilisent moins votre forfait. Ces messages restent consultables. Les messages d’une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il vous reste des réinitialisations sur votre forfait ChatGPT, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 h ou 90 % de la limite hebdomadaire. Il indique la quantité utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** remet les limites à zéro après votre confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex est connecté sur votre Machine au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT permet des réinitialisations, **Utiliser une réinitialisation** remet les limites à zéro. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe, et la première vérification démarre automatiquement dès la réinitialisation de la limite. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et patienter n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un court test, atteint sa limite, **Vous attend** affiche « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé pour laquelle la facturation est activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de passer à l’IA incluse en une seule action.

Si votre IA ne répond pas à son court test à temps ou si OpenClaw est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test se relance automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre facturation avant votre première vérification, par exemple parce que la clé a été supprimée, la première vérification est mise en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de passer à l’IA incluse en une seule action. Dès que la nouvelle clé répond à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande quoi faire une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail aussitôt. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord affiche « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement. Une fois le quota mensuel de l’IA incluse épuisé, la limite s’applique de nouveau comme avant.

Lorsque l’IA incluse est votre modèle principal et que son quota mensuel est épuisé, le travail est mis en attente jusqu’au mois suivant. Un message s’affiche en haut du tableau de bord, par exemple « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. » Pour reprendre avant cette date, passez à votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, celui-ci prend le relais lorsqu’une limite est atteinte, et rien n’est mis en attente. En haut du tableau de bord, un message indique « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours ne fonctionne plus, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle attend et réessaie pendant six heures au maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
