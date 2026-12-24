---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8eaef1e8ef13437c
---
Dans **Paramètres**, **Modèle** indique les modèles d’IA qui travaillent pour vous et la façon dont vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique son rôle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes : en ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez l’article [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de revenir sur votre choix à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus légers, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour la prochaine demande du mois.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre utilisation mensuelle.

**Votre IA** utilise votre compte ChatGPT, Claude ou un autre compte d’IA. **Connecter votre propre modèle** ouvre la page Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre IA, **IA** l’indique et l’IA incluse continue de fonctionner. Lorsque votre utilisation incluse du mois est épuisée et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** apparaît aussi.

Si vous passez à l’IA incluse après avoir atteint la limite de votre propre forfait, le travail reprend aussitôt : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** demande à nouveau une réponse à votre IA.

Sur une Machine hébergée sans IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre Votre IA et **Utiliser l’IA incluse** relance le travail d’une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, sur Telegram et par e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail indiquant le nombre de messages en attente. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste active et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant l’expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et l’e-mail si celui-ci n’a pas encore été envoyé. Le travail en arrière-plan est en attente jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos conversations pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur et **Fait** masque la ligne.

## Accéder directement à ChatGPT

Sur votre propre ordinateur, votre Machine peut proposer **Continuer avec ChatGPT** dans **Paramètres**, **Modèle** (désactivé pour le moment, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, pour des réponses plus rapides : réponses, questions dans Recherche et Aide, modifications d’un brouillon. Comme auparavant, elles sont comptabilisées dans votre forfait ChatGPT.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Les questions posées par un membre de votre Fleet Famille n’utilisent jamais cette connexion.

La connexion s’effectue sur la page de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où votre Machine fonctionne, la connexion est rétablie automatiquement. Dans un autre navigateur, vous devez copier une adresse à la fin : après avoir confirmé, une page s’affiche sans s’ouvrir. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

Votre Machine conserve la connexion uniquement sur son propre ordinateur. Une fois connecté, vous pouvez la consulter et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un paramètre : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. D’ici là, ChatGPT indique que votre organisation limite l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** vous fournit le texte à transmettre. Appuyez ensuite de nouveau sur **Continuer avec ChatGPT**.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez : elle concerne les comptes rendus, les synthèses et les brouillons préparés par votre Machine. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez consulter l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont en attente jusqu’à ce que ChatGPT puisse de nouveau les traiter.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est publiée, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle actuel reste sélectionné et tout modèle que vous supprimez le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé donne de meilleures réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus complexes et consomme le plus. Une nouvelle Machine utilise par défaut **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Toute modification s’applique à partir du message suivant.

Pour modifier le modèle ou le niveau de réflexion d’un seul chat, appuyez sur son nom sous la zone de saisie. Sélectionnez de nouveau l’option Paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait impose des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la page indique la part utilisée et la date de réinitialisation de chaque limite. Consulter ces informations ne consomme pas votre forfait.

## Garder de la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il s’interrompt lorsque la limite de 5 heures atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’interrompt jamais le travail.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui convient. D’ici là, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est jamais utilisé comme solution de repli en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol si cette option est disponible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations disponibles, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites à zéro après confirmation. × masque le message jusqu’à la réinitialisation de la limite correspondante. Si vous n’avez pas de réinitialisations disponibles, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites à zéro. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si vous atteignez la limite avant votre première consultation, Tâches vous en informe et la première consultation démarre automatiquement à la réinitialisation. Si le solde de votre compte associé à une clé API est épuisé, ajoutez des crédits auprès du fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre ne changera rien. Lorsqu’une clé gratuite, ou une clé Gemini incapable d’effectuer un bref test, atteint sa limite, **Vous attend** affiche « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas des clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA et **Utiliser l’IA incluse** permet de passer à l’IA incluse d’une seule pression.

Si votre IA ne répond pas à son bref test à temps ou si OpenClaw est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test est relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre mode de paiement avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est mise en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez son solde, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de passer à l’IA incluse d’une seule pression. Dès que la nouvelle clé répond à un bref test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous pose la question suivante une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail aussitôt. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite. Le tableau de bord affiche alors « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois votre utilisation mensuelle de l’IA incluse épuisée, la limite s’applique de nouveau comme auparavant.

Lorsque l’utilisation mensuelle de l’IA incluse est épuisée et que vous êtes aussi connecté à ChatGPT ou Claude, celui-ci prend le relais jusqu’au début du mois suivant. Le tableau de bord affiche par exemple « L’utilisation de l’IA incluse est épuisée jusqu’au 1er janv. Votre ChatGPT s’occupe du travail d’ici là. » L’IA incluse reprend ensuite automatiquement. Une clé API ne prend le relais que si elle exécutait déjà votre modèle principal.

**Ne plus utiliser ChatGPT** met fin à cette option, y compris les mois suivants. Vous pouvez la réactiver dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA, ou si elle a également atteint sa limite, le travail est mis en attente. Le tableau de bord affiche par exemple « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. »

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail n’est pas mis en attente. Le tableau de bord affiche « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les interruptions reprennent.

Si le service d’IA d’une tâche est saturé ou cesse brièvement de répondre, la tâche se poursuit avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est mise en attente et réessaie pendant jusqu’à six heures. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez les articles [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
