---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe618d84acdbdb10
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle indique à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes : en ajouter une, en changer ou en supprimer une ne change rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsque le reste de votre utilisation du mois ne suffit plus pour la prochaine requête.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre modèle, l’IA incluse continue de fonctionner. Lorsque votre quota mensuel d’IA incluse est épuisé et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche aussi.

Si vous passez à l’IA incluse après avoir atteint la limite de votre propre forfait, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre propre IA.

Sur une Machine hébergée sans IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail d’une simple pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous envoie aussi une seule notification sur votre téléphone, par Telegram et par e-mail, selon vos paramètres. Si vous êtes toujours déconnecté trois jours plus tard, vous recevez un nouvel e-mail indiquant le nombre de messages en attente. **Se reconnecter** permet de relancer le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle votre connexion à ChatGPT automatiquement, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste active et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. **Vous attend** vous en informe trois jours à l’avance, et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et, si l’e-mail n’a pas encore été envoyé, cet e-mail aussi. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait ChatGPT ou Claude personnel peut utiliser vos discussions pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque cette ligne.

## Directement dans ChatGPT

Sur votre propre ordinateur, votre Machine peut proposer **Continuer avec ChatGPT** dans **Paramètres**, **Modèle** (désactivé pour le moment, `chatgpt_own_sign_in` dans config.json). Vos demandes sont alors envoyées directement à ChatGPT, ce qui accélère les réponses : réponses aux messages, questions dans Recherche et Aide, modifications d’un brouillon. Comme auparavant, cette utilisation est comptabilisée dans votre forfait ChatGPT.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Une question posée par un membre de votre Fleet Famille n’utilise jamais cette connexion.

La connexion s’effectue sur le site de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où votre Machine fonctionne, vous revenez automatiquement avec une session ouverte. Dans un autre navigateur, vous devez copier une adresse à la fin : après avoir confirmé, une page s’affiche sans s’ouvrir. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

Votre Machine conserve la connexion uniquement sur son propre ordinateur. Une fois connecté, vous pouvez voir la session et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un réglage : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. D’ici là, ChatGPT indique que votre organisation en restreint l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** fournit le texte à transmettre. Ensuite, appuyez de nouveau sur **Continuer avec ChatGPT**.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez : elle concerne les comptes rendus, synthèses et brouillons préparés par votre Machine. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir ce que vos applications ont utilisé et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont suspendues jusqu’à ce que ChatGPT puisse de nouveau répondre.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Vos autres connexions à ChatGPT ne sont pas modifiées.

## Modèle et réflexion dans les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion utilisés pour les chats liés à vos tâches et pour l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle sélectionné ne change pas, et un modèle supprimé ne réapparaît pas. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais elles sont plus lentes et consomment davantage de votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins utilisé. Toute modification s’applique à partir du message suivant.

Pour modifier le réglage d’un seul chat, appuyez sur le modèle ou le niveau de réflexion sous sa zone de saisie. Sélectionnez de nouveau l’option Paramètres pour suivre les réglages de Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, par exemple les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, votre Machine indique la part utilisée et la date de réinitialisation de chaque limite. Consulter ces informations n’utilise pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque vous atteignez environ 65 % de la limite de 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches consomment environ un septième du quota hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol le plus récent de votre liste qui répond aux critères, chez le même fournisseur. Si la liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui répond aux critères. En attendant, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme solution de repli pour le travail en arrière-plan. Vos chats conservent le modèle choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Sur cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache, et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, promotions et notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, une facture, une alerte de sécurité ou un code de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comporte des réinitialisations restantes, Tâches affiche brièvement un message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez plus de réinitialisations, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsqu’une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est suspendu, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comporte des réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre votre page de configuration à la place. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page ChatGPT correspondante.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe et la première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès du fournisseur : la première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Le travail attend alors une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre ne changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas réussir un bref test, atteint sa limite, **Vous attend** affiche : « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de basculer d’une simple pression.

Si votre IA ne répond pas à son bref test à temps, ou si OpenClaw est toujours en cours de démarrage, Tâches affiche : « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test est relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre moyen de paiement avant votre première consultation, par exemple parce que la clé a été supprimée, cette consultation est suspendue. **Vous attend** affiche : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de basculer d’une simple pression. Dès que la nouvelle clé répond à un bref test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse pose la question suivante dès qu’une limite est atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que tant que la limite est atteinte, et le tableau de bord indique : « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois le quota mensuel de l’IA incluse épuisé, le travail est suspendu comme auparavant.

Lorsque le quota mensuel de l’IA incluse est épuisé et que vous êtes également connecté à ChatGPT ou Claude, ce service prend en charge le travail jusqu’au début du nouveau mois. Le tableau de bord l’indique, par exemple : « Le quota de l’IA incluse est épuisé jusqu’au 1er janvier. ChatGPT effectue le travail d’ici là. » L’IA incluse est ensuite réactivée automatiquement. Une clé API ne prend le relais que si elle gérait déjà votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette option, qui reste désactivée les mois suivants. Vous pouvez la réactiver dans Paramètres, **Modèle**.

Si vous n’avez pas votre propre IA ou si elle a également atteint sa limite, le travail est suspendu. Le tableau de bord l’indique, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1er janvier. »

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est suspendu. Le tableau de bord indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA associé à une tâche est surchargé ou cesse temporairement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est suspendue et réessaie pendant six heures maximum. Les nouvelles tâches continuent de démarrer avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, vous pouvez le modifier sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** dans **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
