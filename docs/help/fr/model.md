---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8cea10f01bcb6bb8
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes : en ajouter, en changer ou en supprimer ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le propose, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de passer de l’un à l’autre à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à une utilisation quotidienne : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre propre IA utilise les modèles plus puissants de votre forfait. **IA** indique laquelle effectue le travail. Lorsque l’IA incluse fonctionne, une barre indique la part de votre utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez de temps dans le mois pour traiter la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre forfait du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou à une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucune IA à vous n’est connectée, **IA** l’indique et l’IA incluse continue de fonctionner. Lorsque l’utilisation incluse du mois est épuisée et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche également.

Passer à l’IA incluse après avoir atteint la limite de votre propre forfait permet de reprendre le travail immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre propre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** demande à nouveau une réponse à votre propre IA.

Si une Machine hébergée ne dispose d’aucune IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail d’une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous l’indique. Si vous avez déjà utilisé l’IA incluse sur cette Machine, elle effectue les tâches jusqu’à ce que vous vous reconnectiez.

Pendant vos heures de travail, votre Machine vous en informe aussi une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail qui indique le nombre de messages en attente. **Se reconnecter** permet de reprendre les tâches en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle automatiquement votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification, ainsi que cet e-mail s’il n’a pas encore été envoyé. Les tâches en arrière-plan sont suspendues jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et les tâches reprennent immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Accéder directement à ChatGPT

Avec un forfait ChatGPT, vous pouvez vous connecter pour The Machine elle-même, dans **Paramètres**, **Modèle**. Vos demandes sont alors envoyées directement à ChatGPT, ce qui accélère les réponses : les réponses aux messages, les questions dans Recherche et Aide, et les modifications apportées à un brouillon. Comme avant, elles sont comptabilisées dans votre forfait ChatGPT. Cette option est disponible uniquement avec ChatGPT Go, Plus, Pro ou Business, et non avec un forfait gratuit.

Si votre Machine utilise déjà votre forfait ChatGPT, une carte dans **Tâches** peut vous proposer de vous connecter une nouvelle fois. D’ici là, tout continue de fonctionner comme maintenant. **Plus tard** masque la carte pendant une semaine. Vous pouvez le faire quelques fois. Le bouton reste dans **Paramètres**, **Modèle**.

Une fois connecté, votre Machine bascule automatiquement. Si votre forfait ne comprend pas le modèle choisi, ou si des membres de votre famille posent des questions à votre Machine, celle-ci ne change pas de fonctionnement et **Paramètres**, **Modèle** vous en indique la raison.

Si votre connexion à ChatGPT expire, votre Machine reprend son fonctionnement précédent et vous demande de vous reconnecter.

Dans **Aussi pour les tâches qu’elle effectue seule**, vous pouvez choisir si cette connexion sert aussi aux vérifications, aux synthèses et aux brouillons.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI, ainsi que le contenu qu’elle consulte pour les vérifications, les synthèses et les brouillons lorsque cette option est activée. Les questions posées par un membre de votre Fleet Famille n’utilisent jamais cette connexion.

La connexion s’effectue sur la page de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où fonctionne votre Machine, vous êtes automatiquement reconnecté. Dans un autre navigateur, vous devez copier une adresse à la fin : après avoir accepté, une page qui ne s’ouvre pas s’affiche. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

La connexion est conservée sur l’ordinateur ou le serveur où fonctionne votre Machine, et nulle part ailleurs. Une fois connecté, vous pouvez la consulter et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un réglage : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et régler **Use ChatGPT plan** sur **Allowed**. D’ici là, ChatGPT indique que votre organisation restreint l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** contient le texte à transmettre. Reconnectez-vous ensuite.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez : elle concerne les vérifications, les synthèses et les brouillons préparés par votre Machine. Les messages associés sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez voir l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont suspendues jusqu’à ce que ChatGPT puisse de nouveau les traiter.

**Se déconnecter** met fin à la connexion ici et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et pour Aide. Vous ne voyez que les modèles et niveaux proposés par votre connexion.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle actuellement sélectionné reste sélectionné, et un modèle que vous supprimez reste supprimé. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé donne de meilleures réponses aux questions difficiles, mais prend plus de temps et consomme davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine démarre avec **Réflexion faible** : de bons résultats pour une part bien plus faible de votre forfait. Toute modification s’applique à partir du message suivant.

Pour modifier ce réglage pour un seul chat, appuyez sur le modèle ou le niveau de réflexion sous sa zone de saisie. Choisissez à nouveau l’option Paramètres pour reprendre le réglage défini dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, la page indique la part utilisée et la date de réinitialisation de chaque limite. La consultation ne consomme rien de votre forfait.

## Garder de la marge pour vos propres chats

Les tâches en arrière-plan laissent de la marge pour vos propres chats. Elles s’interrompent lorsque la limite de 5 heures atteint environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais suspendue.

Si GPT Astra est votre modèle principal, les tâches en arrière-plan utilisent le modèle Sol le plus récent de votre liste qui répond aux critères, chez le même fournisseur. Si votre liste ne contient aucun Sol, votre Machine en ajoute un lorsqu’elle trouve un modèle admissible. D’ici là, ou si vous supprimez le seul modèle Sol, les tâches en arrière-plan continuent d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de remplacement pour les tâches en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, les tâches en arrière-plan utilisent GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait.

Avant une vérification, un petit modèle, GPT-6 Luna avec ChatGPT ou Haiku avec Claude, met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune intervention. Les vérifications consomment ainsi moins votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations restantes, Tâches affiche brièvement un message lorsque les tâches en arrière-plan ralentissent : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Le message indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après votre confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez plus de réinitialisations, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois que Codex est connecté au même compte ChatGPT sur votre Machine. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez avec un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Les tâches sont mises en attente, puis reprennent là où elles en étaient. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe et votre première consultation démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser. Les tâches sont alors mises en attente pendant une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre ne changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas traiter un court test, atteint sa limite, **Vous attend** indique : « Votre clé d’IA atteint sans cesse ses limites, comme c’est le cas des clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, et **Utiliser l’IA incluse** permet de basculer d’une seule pression.

Si votre IA ne répond pas à son court test à temps ou est encore en cours de démarrage, Tâches indique : « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test est relancé automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre facturation avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est mise en attente. **Vous attend** indique : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** permet de basculer d’une seule pression. Dès que la nouvelle clé répond à un court test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous pose la question une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Sous **IA**, vous voyez également : « Votre connexion fonctionne. La limite est réinitialisée à 16:30. » Vous n’avez pas besoin de vous reconnecter pour une limite.

Après vous être reconnecté à ChatGPT ou Claude, **IA** vérifie la connexion en posant une courte question. Le message indique « Tout fonctionne » ou précise le problème. Après une connexion à ChatGPT, votre Machine doit d’abord redémarrer, ce qui prend environ une minute.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord indique : « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement. Une fois l’utilisation incluse du mois épuisée, la limite s’applique à nouveau comme avant.

Lorsque l’utilisation mensuelle de l’IA incluse est épuisée et que vous êtes également connecté à ChatGPT ou Claude, ce dernier prend le relais jusqu’au début du mois suivant. Le tableau de bord l’indique, par exemple : « L’utilisation de l’IA incluse est épuisée jusqu’au 1er janv. Votre ChatGPT effectue les tâches d’ici là. » L’IA incluse est ensuite de nouveau disponible automatiquement. Une clé API ne prend le relais que si elle exécutait déjà votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette utilisation, y compris les mois suivants. Vous pouvez la réactiver dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA ou si elle a également atteint sa limite, les tâches sont mises en attente. Le tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. » Le message peut s’afficher avec une ou deux minutes de retard.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsque vous atteignez une limite et rien n’est mis en attente. Le tableau de bord indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les interruptions reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche se poursuit avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est mise en attente et réessaie pendant six heures au maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, modifiez-le sur votre page de configuration, dans Votre IA, ou avec **Changer d’IA** sous le modèle. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
