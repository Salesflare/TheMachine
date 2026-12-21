---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: de5e77a04b52f393
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA font le travail et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un même modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes : en ajouter une, en changer ou en supprimer une ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. Lorsqu’elle utilise l’IA incluse, une barre indique la part de l’utilisation du mois déjà consommée et la date de réinitialisation.

La barre est pleine lorsque le reste de l’utilisation du mois ne suffit plus pour la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser l’utilisation du mois.

**Votre IA** utilise la connexion à votre compte ChatGPT, Claude ou à une autre IA. **Connecter votre propre modèle** ouvre la rubrique Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun de vos modèles n’est connecté, l’IA incluse continue de fonctionner. Une fois l’utilisation mensuelle incluse épuisée, **Connecter votre propre modèle** s’affiche également ici. Si vous passez à l’IA incluse après avoir atteint la limite de votre propre forfait, le travail peut reprendre immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre modèle ne prend le relais qu’après avoir répondu à un message de test. Si ce n’est pas le cas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre modèle.

Si une Machine hébergée n’a aucune IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, le message s’affiche sous **Vous attend** : **Se reconnecter** ouvre la rubrique Votre IA, et **Utiliser l’IA incluse** relance le travail en un seul geste.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Pendant vos heures de travail, votre Machine vous envoie aussi une seule notification sur votre téléphone, Telegram et par e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste active et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et l’e-mail, s’il n’a pas encore été envoyé. Le travail en arrière-plan est suspendu jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape, et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion pour les chats

Sous **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’aide. Seuls les modèles et les niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà présent dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné, et un modèle que vous supprimez reste supprimé. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé permet de mieux répondre aux questions difficiles, mais les réponses prennent plus de temps et utilisent davantage votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine démarre avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Le changement s’applique à partir du message suivant.

Pour ne modifier le réglage que dans un chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Sélectionnez de nouveau le choix des Paramètres pour suivre les Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et la date de réinitialisation de chacune s’affichent. Consulter ces informations n’utilise pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 heures atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, ne met jamais le travail en pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, chez le même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui convient. D’ici là, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme solution de repli en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache, et utilise donc davantage votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications utilisent ainsi moins votre forfait. Ces messages restent accessibles dans la recherche. Les messages d’une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT dispose de réinitialisations restantes, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** réinitialise les limites après votre confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez plus de réinitialisations, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations une fois que Codex est connecté sur votre Machine au même compte ChatGPT. Jusque-là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsqu’une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est suspendu, puis reprend là où il en était. Rien n’est perdu. Si votre forfait ChatGPT dispose de réinitialisations, **Utiliser une réinitialisation** réinitialise les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe, et la première vérification démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur ; la première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail est alors suspendu une demi-heure entre les tentatives.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre ne change rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un court test, atteint sa limite, **Vous attend** affiche le message suivant : « Votre clé IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la rubrique Votre IA, et **Utiliser l’IA incluse** permet de basculer en un seul geste.

Si votre IA ne répond pas à temps à son court test ou si OpenClaw est toujours en cours de démarrage, Tâches affiche : « Votre IA n’a pas encore répondu. Nouvelle tentative dans quelques minutes. » Vous n’avez rien à faire : le test se relance automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre mode de paiement avant votre première vérification, par exemple parce que la clé a été supprimée, la première vérification est mise en attente. **Vous attend** affiche : « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la rubrique Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de basculer en un seul geste. Dès que la nouvelle clé répond à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse pose la question suivante une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse ne prend le relais que pendant la durée de la limite, et le tableau de bord affiche « IA incluse utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre modèle reprend automatiquement. Lorsque l’utilisation mensuelle incluse est épuisée, la limite vous met de nouveau en attente.

Lorsque l’IA incluse est votre modèle principal et que son utilisation mensuelle est épuisée, le travail est suspendu jusqu’au début du mois suivant. Le haut du tableau de bord vous l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. » Pour reprendre avant cette date, choisissez votre propre modèle dans **Paramètres**, **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte, sans suspendre le travail. Le haut du tableau de bord affiche « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, le travail est de nouveau suspendu.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche se poursuit avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est suspendue et de nouvelles tentatives sont effectuées pendant six heures maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, sous Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
