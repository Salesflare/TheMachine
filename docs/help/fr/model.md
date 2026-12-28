---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, à quel niveau de réflexion et quelle part des limites de votre forfait a été utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: db27d315713fcd0d
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA travaillent pour vous et comment vous êtes connecté, par exemple à ChatGPT. La ligne de chaque modèle indique son usage : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** quand un seul modèle s’occupe de tout. Si votre forfait ChatGPT ou Claude ne comprend pas le modèle choisi, le modèle inférieur disponible avec votre forfait s’en charge, et la ligne indique lequel.

Les IA avec lesquelles vous discutez, comme Claude ou ChatGPT connecté à votre Machine, sont séparées : en ajouter une, en changer ou en supprimer une ne change rien ici. Consultez [Changer d’IA ou en ajouter une](ai-connections.md#switch-or-add-an-ai).

## IA incluse ou votre propre IA

Si votre compte hébergé le permet, **IA** vous permet de choisir **Inclus** ou **Votre IA**, et de changer d’option à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, tout le reste GPT-6 Luna. Votre IA utilise les modèles plus performants de votre forfait. **IA** indique laquelle travaille. Lorsque l’IA incluse est utilisée, une barre indique la part de votre utilisation mensuelle déjà consommée et la date de réinitialisation.

La barre est pleine lorsque le reste de votre quota mensuel ne suffit plus pour la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, à un rythme qui évite d’épuiser votre quota du mois.

**Votre IA** utilise votre connexion ChatGPT, Claude ou à une autre IA. **Connecter votre propre modèle** ouvre la rubrique Votre IA de votre compte, où vous pouvez vous connecter. Tant qu’aucune IA personnelle n’est connectée, **IA** l’indique et l’IA incluse continue de fonctionner. Lorsque le quota mensuel de l’IA incluse est épuisé et que vous n’avez pas encore votre propre IA, **Connecter votre propre modèle** apparaît également.

Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait personnel, le travail reprend immédiatement : les limites de votre forfait ne s’appliquent pas à l’IA incluse.

Votre IA prend le relais uniquement après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** indique pourquoi, par exemple « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** relance une demande à votre IA.

Si une Machine hébergée n’a aucune IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, un message apparaît en haut de **Tâches** : **Se reconnecter** vous permet de vous connecter directement, et **Utiliser l’IA incluse** relance le travail en une seule pression.

Sur une Machine hébergée avec une connexion ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol au même prix.

Si votre connexion ChatGPT prend fin, **Vous attend** vous en informe. Si vous avez déjà utilisé l’IA incluse sur cette Machine, elle s’occupe du travail jusqu’à ce que vous vous reconnectiez.

Pendant vos heures de travail, votre Machine vous prévient également une fois par notification sur votre téléphone, par Telegram et par e-mail, selon vos paramètres. Vous êtes toujours déconnecté trois jours plus tard ? Vous recevez un autre e-mail indiquant le nombre de messages en attente. **Se reconnecter** ouvre le tableau de bord, où vous pouvez vous connecter directement, et relance les tâches en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement a lieu à l’avance, à un moment calme, jamais pendant l’exécution d’une tâche. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue à répétition, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion Claude dure environ un an. Avec `claude auth login`, elle prend fin environ quatre semaines après votre connexion. Trois jours avant, **Vous attend** vous en informe et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. Les tâches en arrière-plan attendent que vous vous reconnectiez.

**Se reconnecter** se fait en deux étapes : **Ouvrir Claude**, puis coller le code affiché. Votre Machine pose une courte question à Claude et vous indique si tout fonctionne. Si vous vous arrêtez en cours de route ou si le code est refusé, votre connexion précédente reste inchangée.

Un forfait ChatGPT ou Claude personnel peut utiliser vos conversations pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre ce paramètre chez le fournisseur, et **Fait** masque la ligne.

## Quand OpenClaw effectue une partie du travail

Sur une Machine que vous gérez vous-même, lorsque OpenClaw est activé, The Machine effectue ses propres tâches et OpenClaw lui donne un coup de main. Si un type de tâche, comme les routines ou la lecture de nouveaux messages, échoue deux fois de suite, OpenClaw s’en charge pendant une journée. **Paramètres**, **Modèle** indique les tâches concernées et quand The Machine réessaiera de s’en charger : après une journée ou lors de sa prochaine mise à jour.

Une limite d’utilisation, une connexion expirée, l’absence d’accès à Internet ou le fait que vous appuyiez sur **Arrêter** ne comptent pas comme des échecs. Si vous avez activé ou désactivé `own_loop` vous-même dans `config.json`, ce réglage reste inchangé. Consultez [Travailler sans OpenClaw](without-openclaw.md).

## Directement dans ChatGPT

Avec un forfait ChatGPT, vous pouvez vous connecter à ChatGPT pour The Machine dans **Paramètres**, **Modèle**. Vos demandes sont alors envoyées directement à ChatGPT, pour obtenir des réponses plus rapidement : réponses, questions dans Recherche et Aide, modifications d’un brouillon. Elles sont toujours prises en compte dans votre forfait ChatGPT. Cette option est disponible avec ChatGPT Go, Plus, Pro ou Business, mais pas avec un forfait gratuit.

Si votre Machine utilise déjà votre forfait ChatGPT, une carte dans **Tâches** peut vous proposer de vous connecter une nouvelle fois. En attendant, tout fonctionne comme avant. **Plus tard** masque la carte pendant une semaine, et ce plusieurs fois. Le bouton reste disponible dans **Paramètres**, **Modèle**.

Une fois connecté, votre Machine bascule automatiquement. Si votre forfait ne comprend pas le modèle choisi, ou si votre famille pose des questions à votre Machine, elle reste dans sa configuration actuelle et **Paramètres**, **Modèle** vous explique pourquoi.

Si ChatGPT met fin à la connexion, votre Machine reprend son fonctionnement précédent et vous demande de vous reconnecter.

Dans **Aussi pour les tâches qu’elle effectue seule**, vous choisissez si cette connexion sert aussi aux évaluations, aux synthèses et aux brouillons.

Votre question et les messages nécessaires pour y répondre sont envoyés à OpenAI. Lorsque l’option est activée, les contenus lus pour les évaluations, les synthèses et les brouillons le sont aussi. Une question posée par un membre de votre Fleet Famille n’utilise jamais cette connexion.

La connexion se fait sur le site de ChatGPT. Dans l’application The Machine, sur votre téléphone ou votre ordinateur, ainsi que sur l’ordinateur utilisé par votre Machine, vous revenez automatiquement avec une session ouverte. Dans un autre navigateur, vous devez copier une adresse à la fin de la procédure : après avoir accepté, une page s’affiche sans s’ouvrir. Copiez son adresse et collez-la dans la fenêtre qui l’attend. Vous l’avez fermée ? **Afficher**, dans **Paramètres**, **Modèle**, l’ouvre de nouveau.

La connexion est conservée uniquement sur l’ordinateur ou le serveur utilisé par votre Machine. Une fois connecté, vous pouvez consulter votre session et vous déconnecter depuis n’importe quel appareil.

Un forfait ChatGPT Business nécessite d’abord un réglage : un administrateur général doit ouvrir [cette page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) et définir **Utiliser le forfait ChatGPT** sur **Autorisé**. Tant que ce n’est pas fait, ChatGPT indique que votre organisation restreint l’accès. Vous n’êtes pas administrateur ? **Copier une note à leur envoyer** vous fournit un texte à leur transmettre. Reconnectez-vous ensuite.

Une fois connecté, **Aussi pour les tâches qu’elle effectue seule** est une deuxième option, désactivée tant que vous ne l’activez pas. Elle concerne les évaluations, les synthèses et les brouillons préparés par votre Machine. Les messages nécessaires sont également envoyés à OpenAI.

**Gérer l’utilisation** ouvre les paramètres de ChatGPT. Vous pouvez y voir l’utilisation de vos applications et définir une limite pour chacune. Lorsque le message **Limite d’utilisation atteinte** s’affiche, les réponses attendent que ChatGPT puisse de nouveau les traiter.

**Se déconnecter** met fin à la session sur ChatGPT et sur votre ordinateur. Votre autre connexion ChatGPT reste inchangée.

## Modèle et réflexion pour les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats liés aux tâches et à l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Lorsqu’une nouvelle version d’un modèle de votre liste est disponible, votre Machine peut l’ajouter au sélecteur. Elle vérifie chaque jour, ainsi qu’après une mise à jour ou une connexion. Le modèle sélectionné ne change pas, et un modèle supprimé reste supprimé. L’IA incluse conserve ses propres modèles.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais les rend plus lentes et utilise davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus de ressources. Une nouvelle Machine commence avec **Réflexion faible** : de bons résultats tout en consommant beaucoup moins de votre forfait. Tout changement s’applique à partir du message suivant.

Pour le modifier uniquement dans un chat, touchez le modèle ou le niveau de réflexion sous la zone de saisie. Sélectionnez de nouveau l’option Paramètres pour suivre les réglages définis dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance conservent leur propre modèle.

## Limites

Si votre forfait impose des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, les informations indiquent la quantité utilisée et la date de chaque réinitialisation. Le fait de consulter ces informations ne consomme pas votre forfait.

## De la marge pour vos propres chats

Les tâches en arrière-plan laissent de la marge pour vos propres chats. Elles se mettent en pause lorsque la limite de 5 heures atteint environ 65 %. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire. Les autres tâches utilisent environ un septième du quota hebdomadaire par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Si GPT Astra est votre modèle principal, les tâches en arrière-plan utilisent le modèle Sol admissible le plus récent de votre liste, auprès du même fournisseur. Si votre liste ne contient aucun modèle Sol, votre Machine en ajoute un lorsqu’elle en trouve un qui convient. En attendant, ou si vous supprimez le seul modèle Sol, les tâches en arrière-plan continuent d’utiliser votre modèle principal. Astra n’est pas utilisé comme modèle de secours en arrière-plan. Vos chats conservent le modèle choisi.

Avec une connexion ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, les tâches en arrière-plan utilisent GPT-6.1 Sol à la place de GPT-6.2 Sol lorsque c’est possible. Dans cette version, GPT-6.2 Sol ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) met de côté les newsletters, les promotions et les notifications d’applications qui ne nécessitent clairement aucune intervention. Les vérifications consomment ainsi moins de votre forfait. Ces messages restent accessibles dans la recherche. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comporte des réinitialisations disponibles, Tâches affiche brièvement un message lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Il indique la quantité utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** remet les limites à zéro après confirmation. Le bouton × masque le message jusqu’à la réinitialisation de cette limite. S’il ne vous reste aucune réinitialisation, aucun nouveau message ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex est connecté sur votre Machine au même compte ChatGPT. En attendant, Tâches et Paramètres affichent **Activer les réinitialisations**. Cette option vous connecte à Codex à l’aide d’un code, comme pour votre connexion ChatGPT.

## Lorsque vous atteignez une limite

En haut du tableau de bord, un message indique la limite atteinte et sa date de réinitialisation. Le travail est mis en attente, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comporte des réinitialisations, **Utiliser une réinitialisation** remet les limites à zéro. Sur une Machine hébergée sans connexion Codex, **Activer les réinitialisations** vous connecte d’abord à Codex. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT.

Si la limite est atteinte avant votre première consultation, Tâches vous en informe et la première consultation démarre automatiquement dès que la limite est réinitialisée. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur. La première consultation démarre alors automatiquement en quelques minutes. Une clé API sans limite d’utilisation consultable, comme une clé Gemini gratuite, est considérée comme limitée lorsque le fournisseur continue de la refuser : le travail attend alors une demi-heure entre chaque tentative.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui ne peut pas effectuer un court test, atteint sa limite, **Vous attend** affiche le message « Votre clé IA atteint sans cesse ses limites, comme les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre la rubrique Votre IA, et **Utiliser l’IA incluse** permet de basculer en une seule pression.

Si votre IA ne répond pas à son court test à temps ou est encore en cours de démarrage, Tâches affiche « Votre IA n’a pas encore répondu. Nouvelle tentative dans quelques minutes. » Vous n’avez rien à faire : le test se relance automatiquement.

Si votre fournisseur d’IA refuse votre clé API ou votre facturation avant votre première consultation, par exemple parce que la clé a été supprimée, la première consultation est mise en attente. **Vous attend** affiche « Votre clé API ne fonctionne plus. Vérifiez vos crédits, ajoutez une nouvelle clé ou utilisez une autre IA. »

Sur une Machine hébergée, **Choisir votre IA** ouvre la rubrique Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de basculer en une seule pression. Dès que la nouvelle clé répond à un court test, la première consultation démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous demande quoi faire une fois la limite atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet à votre travail de reprendre immédiatement. Sous **IA**, vous pouvez également lire « Votre connexion fonctionne. La limite sera réinitialisée à 16:30. » Vous n’avez pas besoin de vous reconnecter pour une limite.

Une fois reconnecté à ChatGPT ou Claude, **IA** teste la connexion avec une courte question. Le message indique « Tout fonctionne » ou précise le problème. Après une connexion ChatGPT, votre Machine doit d’abord redémarrer, ce qui prend environ une minute.

Votre propre modèle reste votre modèle principal : l’IA incluse ne le remplace que pendant la durée de la limite, et le tableau de bord affiche « L’IA incluse est utilisée jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement. Une fois le quota mensuel de l’IA incluse épuisé, la limite s’applique de nouveau comme avant.

Lorsque le quota mensuel de l’IA incluse est épuisé et que vous êtes également connecté à ChatGPT ou Claude, ce dernier prend le relais jusqu’au début du nouveau mois. Le tableau de bord l’indique, par exemple : « Le quota de l’IA incluse est épuisé jusqu’au 1er janv. ChatGPT s’occupe du travail jusque-là. » L’IA incluse reprend ensuite automatiquement. Une clé API ne prend le relais que si elle gérait déjà votre modèle principal.

**Arrêter d’utiliser ChatGPT** met fin à cette utilisation, y compris les mois suivants. Réactivez-la dans **Paramètres**, **Modèle**.

Si vous n’avez pas votre propre IA, ou si elle a elle aussi atteint sa limite, le travail est mis en attente. En haut du tableau de bord, un message l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janv. » Il peut s’afficher avec une ou deux minutes de retard.

ChatGPT n’indique pas à votre Machine quand votre forfait est de nouveau disponible. Le message n’affiche donc pas d’heure de réinitialisation. Votre demande reste en attente et la tâche indique : « Votre IA a atteint sa limite. Je reprendrai dès que ce sera possible. » Votre Machine vérifie de nouveau environ toutes les demi-heures et reprend automatiquement.

Lorsque votre connexion ChatGPT ou Claude prend fin, une tâche est mise en attente de la même façon et affiche, par exemple : « Vous êtes déconnecté de ChatGPT. Reconnectez-vous et je reprendrai. » Rien de ce que vous avez demandé n’est abandonné.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et rien n’est mis en attente. En haut du tableau de bord, un message indique : « Limite ChatGPT atteinte, utilisation du modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

Si le service d’IA d’une tâche est saturé ou cesse brièvement de répondre, la tâche se poursuit avec un modèle de secours fonctionnel que vous avez configuré, même si elle a déjà commencé à utiliser des outils. Sans modèle de secours fonctionnel, elle est mise en attente et de nouvelles tentatives sont effectuées pendant six heures au maximum. Les nouvelles tâches démarrent toujours avec votre modèle habituel.

## Changer le modèle principal

Le modèle principal est utilisé par le reste de The Machine. Sur une Machine hébergée, vous pouvez le changer dans votre page de configuration, sous Votre IA, ou avec **Changer d’IA** sous le modèle. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
