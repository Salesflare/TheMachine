---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 35f8614d48350083
---
**Paramètres**, **Modèle** indique quels modèles d’IA s’occupent de vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes : en ajouter une, la remplacer ou la supprimer ne change rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre IA

Si votre compte hébergé le propose, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux usages quotidiens : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Quand l’IA incluse est active, une barre indique quelle part de votre utilisation du mois est consommée et quand elle est réinitialisée.

La barre est pleine quand il ne reste pas assez d’utilisation pour envoyer la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance sous forme de brouillons. Leur nombre est ajusté pour ne jamais épuiser l’utilisation du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou une autre IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Quand l’utilisation incluse du mois est épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend aussitôt : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une demande à votre IA.

Si une Machine hébergée n’a aucune IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, le message s’affiche sous **Vous attend** : **Se reconnecter** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail d’une seule pression.

Sur une Machine hébergée avec une connexion à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous l’indique. Pendant les heures de travail, votre Machine vous prévient aussi une fois par notification sur téléphone, Telegram et e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Quand The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue constamment, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi que cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan est en pause jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos discussions pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Quand une nouvelle version d’un modèle de votre liste sort, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné, et un modèle que vous supprimez le reste. L’IA incluse garde ses propres modèles.

Un niveau de réflexion plus élevé donne de meilleures réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et consomment bien moins de votre forfait. Tout changement s’applique à partir du message suivant.

Pour le changer uniquement dans un chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Choisissez de nouveau l’option Paramètres pour suivre les paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait a des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, l’écran indique la quantité utilisée et la date de réinitialisation de chaque limite. Consulter ces informations n’utilise jamais votre forfait.

## Garder de la marge pour vos chats

Le travail en arrière-plan laisse de la marge pour vos chats. Il se met en pause lorsque la limite de 5 heures est utilisée à environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de cette limite par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, chez le même fournisseur. Si la liste ne contient aucun modèle Sol, votre Machine en ajoute un dès qu’elle en trouve un qui remplit les conditions. En attendant, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est jamais utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol, si possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations restantes, Tâches affiche un court message quand le travail en arrière-plan ralentit : lorsque la limite de 5 heures est utilisée à environ 65 % ou la limite hebdomadaire à environ 90 %. Le message indique la quantité utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation restante, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est mis en pause, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première analyse, Tâches vous en informe et cette première analyse démarre automatiquement à la réinitialisation de la limite. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez le fournisseur ; la première analyse démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre les tentatives.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre n’y changera rien. Quand une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un court test, atteint sa limite, **Vous attend** affiche « Votre clé IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, et **Utiliser l’IA incluse** permet de passer à l’IA incluse d’une seule pression.

Si votre fournisseur d’IA refuse votre clé API avant votre première analyse, par exemple parce qu’elle a été supprimée, cette analyse est mise en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Ajoutez une nouvelle clé ou utilisez une autre IA. » Sur une Machine hébergée, **Choisir votre IA** ouvre la page Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de passer à l’IA incluse d’une seule pression. Dès que la nouvelle clé répond à un court test, la première analyse démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous pose la question une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail aussitôt. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre modèle reste le modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord affiche « IA incluse utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre modèle reprend automatiquement le relais. Une fois l’utilisation incluse du mois épuisée, le travail est mis en attente comme auparavant.

Quand l’IA incluse est votre modèle principal et que son utilisation du mois est épuisée, le travail attend le début du mois suivant. Le haut du tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour reprendre avant cette date, passez à votre propre modèle sous **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine a un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais quand une limite est atteinte et le travail n’est pas mis en pause. Le haut du tableau de bord affiche « Limite ChatGPT atteinte, votre modèle de secours est utilisé. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle attend et réessaie pendant six heures maximum. Les nouvelles tâches démarrent quand même avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui que le reste de The Machine utilise. Sur une Machine hébergée, changez-le sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
