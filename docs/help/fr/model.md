---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part de votre forfait qu’il a utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c357b2e294980c62
---
**Paramètres**, **Modèle** indique quels modèles d’IA s’occupent de vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. Chaque ligne précise à quoi sert le modèle : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** si un seul modèle s’occupe de tout. Si votre forfait ChatGPT ou Claude ne comprend pas le modèle choisi, le modèle inférieur disponible avec votre forfait s’en charge. La ligne indique lequel.

Claude Opus 5.6 nécessite qu’Anthropic conserve vos données [pendant au moins 30 jours](https://support.claude.com/en/articles/15425695). Si votre organisation ne l’autorise pas, Claude Opus 5.5 s’en charge.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont distinctes. En ajouter, en changer ou en supprimer ne modifie rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## Choisir votre IA

Sur une Machine hébergée, vous choisissez votre IA dans une seule fenêtre. **Choisir votre IA**, **Changer d’IA** et **Connecter votre propre modèle** l’ouvrent.

- **IA incluse** : des modèles plus petits, sans connexion. Appuyez sur **L’utiliser**.
- **ChatGPT** ou **Claude** : appuyez sur **Se connecter**, puis suivez les étapes. Vous êtes déjà connecté ? Appuyez sur **L’utiliser**.
- **Utiliser une clé API** : choisissez le service, collez la clé, puis appuyez sur **Connecter**.

Votre Machine pose d’abord une courte question à la nouvelle IA. Votre IA actuelle continue de fonctionner jusqu’à ce que la nouvelle réponde. Elle ne répond pas ? Rien ne change et la fenêtre vous en indique la raison. Vous pouvez la fermer en attendant : le changement se fait automatiquement.

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, et tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. **IA** indique quel modèle s’occupe des tâches. Lorsque l’IA incluse est utilisée, une barre indique la part utilisée ce mois-ci et la date de réinitialisation.

La barre est pleine lorsqu’il ne reste pas assez d’utilisation pour la prochaine demande du mois.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui permet de ne jamais épuiser l’utilisation du mois.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou une autre IA. **Connecter votre propre modèle** vous permet de vous connecter directement ou de coller une clé API. Tant que vous n’avez pas connecté votre propre IA, **IA** l’indique et l’IA incluse continue de fonctionner. Lorsque l’utilisation mensuelle de l’IA incluse est épuisée et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** s’affiche également.

Passer à l’IA incluse une fois la limite de votre propre forfait atteinte permet de reprendre le travail immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA prend le relais uniquement après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une tentative avec votre IA.

Si une Machine hébergée ne dispose d’aucune IA fonctionnelle, par exemple après une connexion à ChatGPT ou Claude qui n’a pas abouti, un message s’affiche en haut de **Tâches** : **Se reconnecter** vous connecte directement, et **Utiliser l’IA incluse** permet de reprendre le travail en une seule action.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol au même prix.

Si votre connexion à ChatGPT expire, **Vous attend** vous en informe. Si vous avez déjà utilisé l’IA incluse sur cette Machine, elle s’occupe des tâches jusqu’à ce que vous vous reconnectiez.

Pendant vos heures de travail, votre Machine vous prévient aussi une fois par notification sur votre téléphone, Telegram et e-mail, selon vos paramètres. Vous n’êtes toujours pas connecté trois jours plus tard ? Vous recevez un autre e-mail qui indique le nombre de messages en attente. **Se reconnecter** ouvre le tableau de bord avec la connexion prête, puis relance le travail en arrière-plan. Le même avis s’applique aux connexions aux autres modèles.

Lorsque The Machine renouvelle votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue sans cesse, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan attend que vous vous reconnectiez.

**Se reconnecter** se fait en deux étapes : **Ouvrir Claude**, puis coller le code affiché. Votre Machine pose une courte question à Claude et vous indique si tout fonctionne. Si vous vous arrêtez en cours de route ou si le code est refusé, votre connexion précédente reste inchangée.

Un forfait ChatGPT ou Claude personnel peut utiliser vos discussions pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Quand OpenClaw s’occupe d’une partie du travail

Cette fonction est en test sur certaines Machines hébergées par leur propriétaire. Votre Machine ne la propose donc peut-être pas encore. Lorsque OpenClaw est activé, The Machine continue de faire son travail et OpenClaw lui prête main-forte. Si un type de tâche, comme les routines ou la lecture des nouveaux messages, échoue deux fois de suite, OpenClaw s’en charge pendant une journée. **Paramètres**, **Modèle** indique alors les tâches concernées et quand The Machine réessaiera de s’en charger elle-même : après une journée ou à sa prochaine mise à jour.

Une limite d’utilisation, une connexion expirée, l’absence d’accès à Internet ou votre propre action **Arrêter** ne sont pas considérés comme des échecs. Si vous avez activé ou désactivé `own_loop` vous-même dans `config.json`, ce choix reste en vigueur. Consultez [Travailler sans OpenClaw](without-openclaw.md).

## Directement dans ChatGPT

Avec un forfait ChatGPT, vous pouvez vous connecter pour The Machine elle-même dans **Paramètres**, **Modèle**. Vos demandes sont alors envoyées directement à ChatGPT, pour obtenir des réponses plus vite : réponses, questions dans Recherche et Aide, modifications d’un brouillon. Elles sont toujours déduites de votre forfait ChatGPT. Cette option est disponible uniquement avec ChatGPT Go, Plus, Pro ou Business, pas avec un forfait gratuit.

Si votre Machine utilise déjà votre forfait ChatGPT, une carte dans **Tâches** peut vous demander de vous connecter à nouveau. En attendant, tout continue de fonctionner comme avant. **Plus tard** masque la carte pendant une semaine, quelques fois. Le bouton reste disponible dans **Paramètres**, **Modèle**.

Une fois connecté, votre Machine bascule automatiquement. Si votre forfait ne comprend pas le modèle choisi ou si votre famille pose des questions à votre Machine, elle conserve son fonctionnement actuel et **Paramètres**, **Modèle** en indique la raison.

Si ChatGPT met fin à la connexion, votre Machine reprend son fonctionnement précédent et vous demande de vous reconnecter.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI, ainsi que les contenus que The Machine lit pour les vérifications, les briefs et les brouillons lorsque **Aussi pour les tâches qu’elle effectue seule** est activé. Les questions posées à votre Machine par une personne de votre famille n’utilisent jamais cette connexion.

La connexion se fait sur la page de ChatGPT. Dans l’app The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur où fonctionne votre Machine, la session s’ouvre automatiquement à votre retour.

Dans un autre navigateur, appuyez sur **Ouvrir dans l’app The Machine**, puis connectez-vous. Sans l’app, connectez-vous directement dans ce navigateur : après avoir confirmé, une page s’affiche, mais ne s’ouvre pas. Copiez son adresse et collez-la dans la fenêtre en attente, dans les 30 minutes. Passé ce délai, reconnectez-vous pour obtenir un nouveau lien. Si l’app ne s’ouvre pas, la fenêtre affiche automatiquement ces étapes.

Vous l’avez fermée ? **Afficher**, dans **Paramètres**, **Modèle**, permet de la rouvrir.

La connexion est conservée uniquement sur l’ordinateur ou le serveur qui héberge votre Machine. Une fois connecté, vous pouvez consulter la connexion et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un paramètre : un administrateur global doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. Jusque-là, ChatGPT indique que votre organisation restreint l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** contient le texte à transmettre. Reconnectez-vous ensuite.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée jusqu’à ce que vous l’activiez : elle concerne les comptes rendus, les synthèses et les brouillons que votre Machine prépare. Les messages nécessaires à ces tâches sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT, où vous pouvez consulter l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses sont en attente jusqu’à ce que ChatGPT soit de nouveau disponible.

**Se déconnecter** met fin à la connexion ici et sur votre ordinateur. Vos autres connexions à ChatGPT restent inchangées.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats liés aux tâches et à l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle déjà dans votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Votre modèle actuel reste sélectionné et tout modèle que vous supprimez reste supprimé. L’IA incluse conserve ses propres modèles.

Une réflexion plus poussée améliore les réponses aux questions difficiles, mais prend plus de temps et utilise davantage votre forfait. **Réflexion ultra** fait appel à des modèles auxiliaires pour les questions les plus difficiles et utilise le plus de ressources. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et votre forfait est beaucoup moins sollicité. Toute modification s’applique à partir du message suivant.

Pour modifier ces paramètres dans un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de message. Choisissez à nouveau l’option des paramètres pour reprendre les réglages définis dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait impose des limites d’utilisation, comme les limites de cinq heures et hebdomadaires des forfaits ChatGPT ou Claude, la quantité utilisée et la date de chaque réinitialisation s’affichent. Consulter ces informations ne consomme pas votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il s’interrompt lorsque la limite de cinq heures atteint environ 65 %. La vérification des nouveaux messages continue jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de la limite hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’est jamais mise en pause.

Si GPT Astra est votre modèle principal, le travail en arrière-plan utilise le modèle Sol admissible le plus récent de votre liste, auprès du même fournisseur. Si la liste ne contient aucun modèle Sol, votre Machine en ajoute un dès qu’elle en trouve un qui convient. D’ici là, ou si vous supprimez le seul modèle Sol, le travail en arrière-plan continue d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle que vous avez choisi.

Si vous êtes connecté à ChatGPT et utilisez une version d’OpenClaw antérieure à 2026.11.10, le travail en arrière-plan utilise GPT-6.1 Sol au lieu de GPT-6.2 Sol, si cette option est autorisée. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune action. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent consultables. Les messages envoyés par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations disponibles, Tâches affiche un court message lorsque le travail en arrière-plan ralentit : à environ 65 % de la limite de cinq heures ou à 90 % de la limite hebdomadaire. Le message indique la quantité utilisée et le nombre de réinitialisations disponibles. **Utiliser une réinitialisation** relance les limites après confirmation. × masque le message jusqu’à la réinitialisation de cette limite. Si vous n’avez pas de réinitialisations disponibles, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine peut consulter et utiliser les réinitialisations dès que Codex est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option vous connecte à Codex à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsque vous atteignez une limite

Le haut du tableau de bord indique la limite atteinte et sa date de réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans connexion à Codex, **Activer les réinitialisations** vous connecte d’abord à Codex. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première vérification, Tâches vous en informe et la première vérification démarre automatiquement lorsque la limite est réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, par exemple une clé Gemini gratuite, est considérée comme limitée si le fournisseur continue de la refuser : le travail est alors mis en attente pendant une demi-heure entre chaque tentative.

Les limites d’une clé gratuite sont trop basses pour votre Machine, et attendre n’y change rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas réussir un court test, atteint sa limite, **Vous attend** affiche « Votre clé IA atteint sans cesse ses limites, comme les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** vous permet d’en choisir une autre, et **Utiliser l’IA incluse** permet de basculer en une seule action.

Si votre IA ne répond pas à temps à son court test, ou si elle est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Elle réessaiera dans quelques minutes. » Aucune action n’est nécessaire : le test se relance automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre moyen de paiement avant votre première vérification, par exemple parce que la clé a été supprimée, la vérification est mise en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Si votre clé fonctionne, mais ne permet pas d’utiliser le modèle principal, The Machine essaie d’abord un autre modèle compatible avec votre clé. La première vérification démarre avec ce modèle. Si aucun autre modèle n’est disponible, **Vous attend** indique lequel autoriser, par exemple : « Votre clé OpenAI ne permet pas d’utiliser GPT-6.1 Sol. Autorisez-le dans votre projet OpenAI ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** vous permet de coller une nouvelle clé, et **Utiliser l’IA incluse** permet de basculer en une seule action. Dès que la nouvelle clé répond à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande quoi faire une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Dans **IA**, vous pouvez également lire « Votre connexion fonctionne. La limite sera réinitialisée à 16:30. » Vous n’avez pas besoin de vous reconnecter en cas de limite.

Après vous être reconnecté à ChatGPT ou Claude, **IA** teste la connexion avec une courte question. Si tout fonctionne, la fenêtre se ferme automatiquement et une courte phrase indique quelle IA s’occupe désormais du travail. Sinon, la fenêtre reste ouverte et indique le problème. Après une connexion à ChatGPT, votre Machine redémarre d’abord, ce qui prend environ une minute.

Votre propre modèle reste votre modèle principal : l’IA incluse ne le remplace que pendant la durée de la limite, et le tableau de bord indique « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement. Une fois l’utilisation mensuelle de l’IA incluse épuisée, la limite s’applique à nouveau comme avant.

Lorsque l’utilisation mensuelle de l’IA incluse est épuisée et que vous êtes également connecté à ChatGPT ou Claude, ce modèle s’occupe des tâches jusqu’au début du mois suivant. Le haut du tableau de bord l’indique, par exemple : « L’utilisation de l’IA incluse est épuisée jusqu’au 1er janvier. ChatGPT s’occupe des tâches d’ici là. » L’IA incluse est ensuite réactivée automatiquement. Une clé API ne prend le relais que si elle était déjà utilisée pour votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette utilisation, et ce choix reste en vigueur les mois suivants. Réactivez-la dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA, ou si elle a également atteint sa limite, le travail est mis en attente. Le haut du tableau de bord l’indique, par exemple : « La limite d’utilisation de l’IA incluse est atteinte. Réinitialisation le 1er janvier. » Ce message peut s’afficher une ou deux minutes plus tard.

ChatGPT n’indique pas à votre Machine quand votre forfait est de nouveau disponible. Le message ne précise donc pas l’heure de réinitialisation. Votre demande reste en attente et la tâche correspondante indique : « Votre IA a atteint sa limite. Je reprendrai dès que ce sera possible. » Votre Machine vérifie environ toutes les demi-heures et reprend automatiquement.

Besoin de récupérer de la marge plus tôt ? Appuyez sur **Faire** pour une tâche, ou écrivez dans son chat : elle sera relancée immédiatement, au maximum une fois par minute. Dès qu’elle fonctionne, le reste reprend aussi.

Si votre connexion à ChatGPT ou Claude expire, une tâche est mise en attente de la même façon et affiche, par exemple : « ChatGPT est déconnecté. Reconnectez-vous et je reprendrai. » Aucune de vos demandes n’est abandonnée.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est mis en attente. Le haut du tableau de bord indique « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est surchargé ou cesse brièvement de répondre, la tâche continue avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est mise en attente et réessaie pendant six heures au maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, **Changer d’IA**, sous le modèle, permet d’en choisir une autre. Pour choisir un autre modèle de la même IA, rendez-vous sur votre page de configuration, dans Votre IA. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
