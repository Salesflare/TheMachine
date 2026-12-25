---
title: Modèle
area: settings
summary: Découvrez quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: ae98b017b8d10fd6
---
**Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont indépendantes. En ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le propose, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. Lorsque l’IA incluse fonctionne, une barre indique la part utilisée ce mois-ci et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour effectuer la prochaine demande ce mois-ci.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota mensuel.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez pas connecté votre propre IA, **IA** l’indique et l’IA incluse continue de fonctionner. Lorsque le quota mensuel inclus est épuisé et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche aussi.

Passer à l’IA incluse une fois la limite de votre forfait personnel atteinte permet de reprendre le travail immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une demande à votre IA.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple si la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre Votre IA et **Utiliser l’IA incluse** relance le travail en un seul clic.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol. Il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous le signale. Si vous avez déjà utilisé l’IA incluse sur cette Machine, elle effectue les tâches jusqu’à ce que vous vous reconnectiez.

Pendant vos heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail indiquant le nombre de messages en attente. **Se reconnecter** relance les tâches en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle automatiquement votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant son expiration, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et, si l’e-mail n’a pas encore été envoyé, vous le recevez aussi. Les tâches en arrière-plan sont en attente jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Directement dans ChatGPT

Avec un forfait ChatGPT, vous pouvez vous connecter à ChatGPT pour The Machine, dans **Paramètres**, **Modèle**. Vos demandes sont alors envoyées directement à ChatGPT, ce qui accélère les réponses : réponses aux messages, questions dans Recherche et Aide, modifications d’un brouillon. Elles sont toujours comptabilisées dans votre forfait ChatGPT. Cette option est réservée aux forfaits ChatGPT Go, Plus, Pro ou Business.

Si votre Machine utilise déjà votre forfait ChatGPT, une carte dans **Tâches** peut vous demander de vous connecter à nouveau. En attendant, tout continue de fonctionner comme avant. **Plus tard** masque la carte pendant une semaine, et ce plusieurs fois. Le bouton reste disponible dans **Paramètres**, **Modèle**.

Une fois connecté, votre Machine bascule automatiquement. Si votre forfait ne comprend pas le modèle choisi, ou si votre famille pose des questions à votre Machine, elle conserve son fonctionnement actuel et **Paramètres**, **Modèle** vous indique pourquoi.

Si ChatGPT met fin à la connexion, votre Machine reprend son fonctionnement précédent et vous demande de vous reconnecter.

Dans **Aussi pour les tâches qu’elle effectue seule**, vous pouvez choisir si cette connexion sert aussi aux synthèses, aux notes d’information et aux brouillons.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Lorsque cette option est activée, les contenus lus pour les synthèses, les notes d’information et les brouillons le sont également. Les questions posées par une personne de votre Famille n’utilisent jamais cette connexion.

La connexion s’effectue sur le site de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, et sur l’ordinateur où votre Machine fonctionne, vous revenez automatiquement connecté. Dans un autre navigateur, vous devez copier une adresse à la dernière étape : après avoir confirmé, une page s’affiche sans s’ouvrir. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

La connexion est conservée sur l’ordinateur ou le serveur où votre Machine fonctionne, et nulle part ailleurs. Une fois connecté, vous pouvez consulter la connexion et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord une modification de paramètre : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. Tant que ce n’est pas fait, ChatGPT indique que votre organisation limite l’accès. Vous n’êtes pas l’administrateur ? **Copier une note à leur envoyer** fournit le texte à lui transmettre. Reconnectez-vous ensuite.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée par défaut. Elle concerne les synthèses, les notes d’information et les brouillons préparés par votre Machine. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont en attente jusqu’à ce que ChatGPT soit à nouveau disponible.

**Se déconnecter** met fin à la connexion dans ChatGPT et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné et un modèle que vous supprimez le reste. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et consomme davantage de votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons tout en consommant beaucoup moins de votre forfait. Tout changement s’applique à partir du message suivant.

Pour le modifier dans un seul chat, appuyez sur le modèle ou le niveau de réflexion sous la zone de saisie. Choisissez à nouveau l’option Paramètres pour suivre les paramètres généraux.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et de la semaine d’un forfait ChatGPT ou Claude, la page indique la part utilisée et la date de réinitialisation de chaque limite. Consulter ces informations ne consomme pas votre forfait.

## De la place pour vos propres chats

Les tâches en arrière-plan laissent de la place à vos propres chats. Elles se mettent en pause vers 65 % de la limite de 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, les tâches en arrière-plan utilisent le modèle Sol le plus récent de votre liste qui remplit les critères, chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui remplit les critères. En attendant, ou si vous supprimez le seul modèle Sol, les tâches en arrière-plan continuent d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, les tâches en arrière-plan utilisent GPT-6.1 Sol au lieu de GPT-6.2 Sol, lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages d’une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations disponibles, Tâches affiche un bref message lorsque les tâches en arrière-plan ralentissent : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après votre confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Quand une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Les tâches sont en attente, puis reprennent là où elles s’étaient arrêtées. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous le signale et la première consultation démarre automatiquement dès la réinitialisation. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Les tâches sont alors en attente pendant une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre ne changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un court test, atteint sa limite, **Vous attend** affiche « Votre clé d’IA atteint constamment ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA et **Utiliser l’IA incluse** permet de basculer en un seul clic.

Si votre IA ne répond pas à son court test à temps ou est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test se relance automatiquement.

Si le fournisseur de votre IA refuse votre clé API ou votre mode de paiement avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez ses crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de basculer en un seul clic. Dès que la nouvelle clé répond à un court test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande, une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal. L’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois le quota mensuel inclus épuisé, la limite fonctionne comme avant.

Lorsque le quota mensuel de l’IA incluse est épuisé et que vous êtes également connecté à ChatGPT ou Claude, cette IA effectue les tâches jusqu’au début du mois suivant. Le tableau de bord l’indique, par exemple : « Le quota de l’IA incluse est épuisé jusqu’au 1er janvier. ChatGPT effectue les tâches d’ici là. » L’IA incluse redevient ensuite disponible automatiquement. Une clé API ne prend le relais que si elle exécutait déjà votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette utilisation, et le changement reste en vigueur les mois suivants. Vous pouvez la réactiver dans Paramètres, **Modèle**.

Si vous n’avez pas votre propre IA ou si elle a elle aussi atteint sa limite, les tâches sont en attente. Le tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. »

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est mis en attente. Le tableau de bord indique « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse momentanément de répondre, la tâche se poursuit avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est mise en attente et réessaie pendant six heures au maximum. Les nouvelles tâches démarrent quand même avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** dans **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
