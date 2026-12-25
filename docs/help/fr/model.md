---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5d858ea7e6019ec2
---
Dans **Paramètres**, **Modèle** vous indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple à ChatGPT. La ligne de chaque modèle précise son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont séparées : en ajouter une, en changer ou en supprimer une ne change rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de passer de l’un à l’autre à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés aux tâches quotidiennes : GPT-6.1 Terra pour les brouillons et GPT-6 Luna pour tout le reste. Votre IA utilise les modèles plus puissants de votre forfait. **IA** indique quel modèle effectue le travail. Lorsque l’IA incluse fonctionne, une barre indique quelle part de l’utilisation du mois est consommée et quand elle est réinitialisée.

La barre est pleine lorsque le reste de l’utilisation du mois ne suffit plus pour la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, et leur rythme est adapté pour qu’elles ne consomment jamais toute l’utilisation du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou une autre IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucun de vos modèles n’est connecté, **IA** l’indique et l’IA incluse continue de fonctionner. Lorsque l’utilisation mensuelle incluse est épuisée et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche également.

Passer à l’IA incluse une fois la limite de votre propre forfait atteinte permet au travail de reprendre immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre modèle ne prend le relais qu’après avoir répondu à un message de test. Si ce n’est pas le cas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une demande à votre modèle.

Si une Machine hébergée n’a aucune IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** ouvre la section Votre IA, et **Utiliser l’IA incluse** relance le travail en une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous l’indique. Si vous avez déjà utilisé l’IA incluse sur cette Machine, elle effectue le travail jusqu’à ce que vous vous reconnectiez.

Pendant vos heures de travail, votre Machine vous en informe une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail, qui indique le nombre de messages en attente. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions aux autres modèles.

Si The Machine renouvelle votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Elle est renouvelée à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à plusieurs reprises, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous l’indique et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et l’e-mail si vous ne l’avez pas déjà reçu. Le travail en arrière-plan est en pause jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend immédiatement.

Un forfait personnel ChatGPT ou Claude peut utiliser vos conversations pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque cette ligne.

## Accès direct à ChatGPT

Avec un forfait ChatGPT, vous pouvez vous connecter à The Machine elle-même, dans **Paramètres**, **Modèle**. Vos demandes sont alors envoyées directement à ChatGPT, pour obtenir des réponses plus rapidement : réponses, questions dans Recherche et Aide, modifications d’un brouillon. Elles sont toujours comptabilisées dans votre forfait ChatGPT. Cette option est uniquement disponible avec ChatGPT Go, Plus, Pro ou Business.

Si votre Machine utilise déjà votre forfait ChatGPT, une carte dans **Tâches** peut vous proposer de vous connecter à nouveau. En attendant, tout fonctionne comme d’habitude. **Plus tard** masque la carte pendant une semaine, et vous pouvez le faire plusieurs fois. Le bouton reste disponible dans **Paramètres**, **Modèle**.

Une fois connecté, votre Machine bascule automatiquement. Si votre forfait ne comprend pas le modèle que vous avez choisi, ou si un membre de votre famille pose des questions à votre Machine, elle garde son fonctionnement actuel et **Paramètres**, **Modèle** vous en indique la raison.

Si votre connexion à ChatGPT expire, votre Machine reprend son fonctionnement précédent et vous demande de vous reconnecter.

Dans **Aussi pour les tâches qu’elle effectue seule**, vous pouvez choisir si cette connexion est également utilisée pour les vérifications, les résumés et les brouillons.

Votre demande et les messages nécessaires pour y répondre sont envoyés à OpenAI. Si cette option est activée, les messages lus pour les vérifications, les résumés et les brouillons le sont aussi. Une demande d’un membre de votre famille n’utilise jamais cette connexion.

La connexion se fait sur la page de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où fonctionne votre Machine, la session est rétablie automatiquement. Dans un autre navigateur, vous devez copier une adresse à la fin : après avoir accepté, une page qui ne s’ouvre pas s’affiche. Copiez son adresse et collez-la dans **Paramètres**, **Modèle**.

La connexion est conservée sur l’ordinateur ou le serveur où fonctionne votre Machine, et nulle part ailleurs. Une fois connecté, vous pouvez voir la connexion et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un paramètre : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. Jusque-là, ChatGPT indique que votre organisation limite l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** fournit le texte à leur transmettre. Reconnectez-vous ensuite.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez : elle concerne les vérifications, les résumés et les brouillons préparés par votre Machine. Les messages correspondants sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez consulter l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont en attente jusqu’à ce que ChatGPT soit de nouveau disponible.

**Se déconnecter** met fin à la connexion ici et sur votre ordinateur. Votre autre connexion à ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et pour Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle que vous utilisez reste sélectionné, et un modèle que vous supprimez reste supprimé. L’IA incluse garde ses propres modèles.

Un niveau de réflexion plus élevé permet de mieux répondre aux questions difficiles, mais les réponses sont plus lentes et consomment davantage de votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et la consommation de votre forfait est bien moindre. Le changement s’applique à partir du message suivant.

Pour le changer dans un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Pour suivre les paramètres, choisissez de nouveau l’option Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait comporte des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, leur niveau d’utilisation et l’heure de leur réinitialisation s’affichent. La consultation ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause lorsque la limite de 5 heures est utilisée à environ 65 %. La vérification des nouveaux messages se poursuit jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches consomment environ un septième de la limite hebdomadaire par jour. Une connexion sans limite, comme une clé API, n’interrompt jamais le travail.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol éligible le plus récent de votre liste, chez le même fournisseur. Si votre liste ne contient aucun Sol, votre Machine en ajoute un lorsqu’elle trouve un modèle éligible. D’ici là, ou si vous supprimez le seul Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

S’il vous reste des réinitialisations pour votre forfait ChatGPT, Tâches affiche un bref message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique le niveau d’utilisation et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez aucune réinitialisation, rien ne s’affiche.

Sur une Machine hébergée, votre Machine peut voir et utiliser les réinitialisations une fois que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration. Vous pouvez vous y connecter avec un code, comme pour votre connexion à ChatGPT.

## Lorsqu’une limite est atteinte

En haut du tableau de bord, un message indique la limite atteinte et l’heure de sa réinitialisation. Le travail est en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous l’indique et cette première vérification démarre automatiquement une fois la limite réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en chez votre fournisseur. La première vérification démarrera alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée lorsque le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre n’y change rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas répondre à un court test, atteint sa limite, **Vous attend** affiche « Votre clé IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA et **Utiliser l’IA incluse** permet de basculer en une seule pression.

Si votre IA ne répond pas à son court test à temps ou est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Vous n’avez rien à faire : le test se relance automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou son mode de facturation avant votre première vérification, par exemple parce que la clé a été supprimée, la vérification est en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la section Votre IA, où vous pouvez coller une nouvelle clé. **Utiliser l’IA incluse** permet de basculer en une seule pression. Une fois que la nouvelle clé a répondu à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande quoi faire une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet au travail de reprendre immédiatement. Sous **IA**, vous voyez également le message « Votre connexion fonctionne. La limite sera réinitialisée à 16:30. » Vous n’avez pas besoin de vous reconnecter lorsque vous atteignez une limite.

Une fois reconnecté à ChatGPT ou à Claude, **IA** vérifie que tout fonctionne avec une courte question. Le message indique « Ça marche » ou explique ce qui ne va pas. Après une connexion à ChatGPT, votre Machine doit d’abord redémarrer, ce qui prend environ une minute.

Votre modèle reste le modèle principal : l’IA incluse ne le remplace que tant que la limite est atteinte. Le tableau de bord affiche alors « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Une fois la limite réinitialisée, votre modèle reprend automatiquement. Lorsque l’utilisation mensuelle incluse est épuisée, la limite s’applique de nouveau comme avant.

Lorsque l’utilisation mensuelle de l’IA incluse est épuisée et que vous êtes également connecté à ChatGPT ou Claude, ce dernier prend le relais jusqu’au début du mois suivant. Le tableau de bord l’indique, par exemple : « L’utilisation de l’IA incluse est épuisée jusqu’au 1er janv. Votre ChatGPT effectue le travail jusque-là. » L’IA incluse est ensuite réactivée automatiquement. Une clé API ne prend le relais que si elle faisait déjà fonctionner votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette option, y compris pour les mois suivants. Vous pouvez la réactiver dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA, ou si elle a également atteint sa limite, le travail est en attente. Le tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. »

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail se poursuit sans attendre. Le tableau de bord indique « Limite ChatGPT atteinte. Utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est mise en attente et réessaie pendant six heures maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer sur votre page de configuration, dans Votre IA, ou avec **Changer d’IA** sous le modèle. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
