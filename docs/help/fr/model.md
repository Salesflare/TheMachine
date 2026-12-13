---
title: Modèle
area: settings
summary: Quel modèle d’IA vous répond, son niveau de réflexion et la part des limites de votre forfait déjà utilisée.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 56e0b18fb398fe3f
---
Dans **Paramètres**, **Modèle** indique quels modèles d’IA effectuent vos tâches et comment vous êtes connecté, par exemple avec ChatGPT. La ligne de chaque modèle précise à quoi il sert : **Lecture et tâches**, **Brouillons** ou **Lecture, tâches et brouillons** lorsqu’un seul modèle s’occupe de tout.

## IA incluse ou votre propre IA

Lorsque votre compte hébergé le permet, **IA** vous laisse choisir **Inclus** ou **Votre IA**, et changer de choix à tout moment. L’IA incluse ne nécessite aucune connexion et utilise des modèles plus petits, adaptés à un usage quotidien : les brouillons utilisent GPT-6.1 Terra, tout le reste GPT-6 Luna. Votre IA utilise les modèles plus puissants de votre forfait. Pendant que l’IA incluse fonctionne, une barre indique quelle part de l’utilisation du mois est consommée et quand elle est réinitialisée.

La barre est pleine dès que le reste du mois ne suffit plus pour la prochaine demande.

Avec l’IA incluse, moins de tâches sont préparées à l’avance, et leur nombre est réparti sur le mois pour ne jamais l’épuiser.

**Votre IA** utilise votre connexion à ChatGPT, Claude ou un autre service d’IA. **Connecter votre propre modèle** ouvre la section Votre IA de votre compte, où vous pouvez vous connecter. Tant que vous n’avez rien connecté, l’IA incluse continue de fonctionner. Lorsque l’utilisation incluse du mois est épuisée, **Connecter votre propre modèle** s’affiche aussi. Si vous passez à l’IA incluse après avoir atteint la limite de votre forfait, le travail reprend immédiatement : les limites de votre forfait ne bloquent pas l’IA incluse.

Votre IA ne prend le relais qu’après avoir répondu à un message de test. Si elle ne répond pas, l’IA incluse continue de fonctionner et **IA** en indique la raison, par exemple : « Votre IA n’a pas répondu à temps. » ou « Votre IA a atteint sa limite d’utilisation. » **Réessayer** sollicite à nouveau votre IA.

Si une Machine hébergée n’a pas d’IA fonctionnelle, par exemple parce que la connexion à ChatGPT ou Claude n’a pas abouti, la section **Vous attend** l’indique : **Se reconnecter** ouvre Votre IA, et **Utiliser l’IA incluse** permet de reprendre le travail d’une seule pression.

Sur une Machine hébergée connectée à ChatGPT, le modèle principal est GPT-6.2 Sol : il répond plus vite que GPT-6.1 Sol, au même prix.

Si votre connexion à ChatGPT expire, la section **Vous attend** vous le signale. Pendant les heures de travail, votre Machine vous en informe aussi une fois par notification téléphonique, Telegram et e-mail, selon vos paramètres. **Se reconnecter** relance le travail en arrière-plan. Le même avis s’applique aux connexions à d’autres modèles.

Lorsque The Machine renouvelle elle-même votre connexion à ChatGPT, la ligne indique **Session maintenue par The Machine**. Le renouvellement se fait à l’avance, à un moment calme, jamais pendant qu’une tâche est en cours. Si la ligne indique que le renouvellement ne fonctionne pas ou échoue régulièrement, votre connexion reste valide et l’équipe en est informée.

Sur une Machine hébergée, une connexion à Claude dure environ un an. Avec `claude auth login`, elle expire environ quatre semaines après votre connexion. Trois jours à l’avance, la section **Vous attend** vous le signale et vous recevez un e-mail. Une fois la connexion expirée, vous recevez une notification et cet e-mail s’il n’a pas encore été envoyé. Le travail en arrière-plan est en pause jusqu’à ce que vous vous reconnectiez. **Se reconnecter** règle le problème en une étape et le travail reprend aussitôt.

Un forfait personnel ChatGPT ou Claude peut utiliser vos chats pour entraîner ses modèles par défaut : **Désactiver l’entraînement avec vos données** ouvre le paramètre correspondant chez le fournisseur, et **Fait** masque la ligne.

## Modèle et réflexion dans les chats

Dans **Chats**, choisissez le modèle et le niveau de réflexion pour vos chats de tâches et l’Aide. Seuls les modèles et niveaux proposés par votre connexion s’affichent.

Un niveau de réflexion plus élevé améliore les réponses aux questions difficiles, mais elles sont plus lentes et utilisent davantage votre forfait. **Réflexion ultra** fait appel à des assistants pour les questions les plus difficiles et consomme le plus. Une nouvelle Machine commence avec **Réflexion faible** : les résultats sont bons et consomment beaucoup moins de votre forfait. Le changement s’applique à partir du message suivant.

Pour le changer dans un seul chat, touchez le modèle ou le niveau de réflexion sous la zone de saisie. Choisissez à nouveau l’option Paramètres pour suivre le réglage défini dans Paramètres.

Les vérifications, votre profil et les brouillons préparés à l’avance gardent leur propre modèle.

## Limites

Si votre forfait a des limites d’utilisation, comme les limites de 5 heures et hebdomadaires d’un forfait ChatGPT ou Claude, vous pouvez voir la part utilisée et la date de réinitialisation de chaque limite. La consultation n’utilise jamais votre forfait.

## De la marge pour vos propres chats

Le travail en arrière-plan laisse de la marge pour vos propres chats. Il se met en pause à environ 65 % de la limite de 5 heures. Les vérifications des nouveaux messages continuent jusqu’à environ 90 % de la limite hebdomadaire ; les autres tâches utilisent environ un septième de la semaine par jour. Une connexion sans limites, comme une clé API, n’entraîne jamais de pause.

Le travail en arrière-plan n’utilise jamais GPT-6 Astra. Avec une connexion à ChatGPT et une version d’OpenClaw antérieure à 2026.11.10, il utilise GPT-6.1 Sol, même si votre modèle principal est GPT-6.2 Sol : dans ce cas, GPT-6.2 ne réutilise pas ses instructions mises en cache et consomme donc davantage de votre forfait. À partir d’OpenClaw 2026.11.10, le travail en arrière-plan utilise à nouveau votre modèle principal. Vos chats conservent le modèle que vous avez choisi.

Avant une vérification, un petit modèle (GPT-6 Luna avec ChatGPT, Haiku avec Claude) écarte les newsletters, promotions et notifications d’applications qui ne nécessitent clairement aucune action, afin que les vérifications consomment moins de votre forfait. Ces messages restent accessibles dans les résultats de recherche. Les messages écrits par une personne, les factures, les alertes de sécurité et les codes de connexion sont toujours vérifiés.

## Avant d’atteindre une limite

Si votre forfait ChatGPT comprend des réinitialisations restantes, Tâches affiche une courte ligne lorsque le travail en arrière-plan ralentit : vers 65 % de la limite de 5 heures ou 90 % de la limite hebdomadaire. Elle indique la part utilisée et le nombre de réinitialisations restantes. **Utiliser une réinitialisation** relance les limites après confirmation. × masque la ligne jusqu’à la réinitialisation de cette limite. S’il ne vous reste aucune réinitialisation, rien de nouveau ne s’affiche.

Sur une Machine hébergée, votre Machine détecte et utilise les réinitialisations dès que Codex sur votre Machine est connecté au même compte ChatGPT. D’ici là, Tâches et Paramètres affichent **Activer les réinitialisations**. Ce bouton ouvre l’étape Codex de votre page de configuration, où vous vous connectez à l’aide d’un code, comme pour votre connexion à ChatGPT.

## Lorsqu’une limite est atteinte

Le haut du tableau de bord indique la limite atteinte et sa date de réinitialisation. Le travail attend, puis reprend là où il s’était arrêté. Rien n’est perdu. Si votre forfait ChatGPT comprend des réinitialisations, **Utiliser une réinitialisation** relance les limites. Sur une Machine hébergée sans Codex connecté, **Activer les réinitialisations** ouvre plutôt votre page de configuration. Sinon, **Voir les réinitialisations dans ChatGPT** ouvre la page de ChatGPT correspondante.

Si la limite est atteinte avant votre première vérification, Tâches vous l’indique et la première vérification démarre automatiquement à la réinitialisation. Si le compte associé à une clé API n’a plus de crédits, ajoutez-en auprès de votre fournisseur ; la première vérification démarre alors automatiquement en quelques minutes. Une clé API sans limites d’utilisation consultables, comme une clé Gemini gratuite, est considérée comme limitée si le fournisseur la refuse continuellement : le travail attend alors une demi-heure entre chaque tentative.

Les limites des clés gratuites sont trop basses pour votre Machine, et attendre n’y changera rien. Lorsqu’une clé gratuite, ou une clé Gemini qui échoue à un court test, atteint sa limite, la section **Vous attend** indique : « Votre clé IA atteint sans cesse ses limites, comme c’est le cas avec les clés gratuites. » Utilisez une clé avec la facturation activée. Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA, et **Utiliser l’IA incluse** permet de passer à l’IA incluse d’une seule pression.

Si votre fournisseur d’IA refuse votre clé API avant votre première vérification, par exemple parce qu’elle a été supprimée, la vérification attend. La section **Vous attend** indique : « Votre clé API ne fonctionne plus. Ajoutez-en une nouvelle ou utilisez une autre IA. » Sur une Machine hébergée, **Choisir votre IA** ouvre Votre IA, où vous pouvez coller une nouvelle clé, et **Utiliser l’IA incluse** permet de passer à l’IA incluse d’une seule pression. Dès que la nouvelle clé répond à un court test, la première vérification démarre automatiquement.

Pour les autres limites, une Machine hébergée qui propose l’IA incluse vous le demande dès qu’une limite est atteinte : « Votre limite ChatGPT est atteinte. Continuer avec l’IA incluse jusqu’à sa réinitialisation ? » **Utiliser l’IA incluse** permet de reprendre le travail immédiatement. Le même message s’affiche à l’étape IA de votre page de configuration.

Votre propre modèle reste votre modèle principal : l’IA incluse prend le relais uniquement pendant la durée de la limite, et le tableau de bord indique : « Utilisation de l’IA incluse jusqu’à la réinitialisation de votre limite ChatGPT à 18:30. » Après la réinitialisation, votre propre modèle reprend automatiquement le relais. Une fois l’utilisation incluse du mois épuisée, le travail attend comme avant.

Lorsque l’IA incluse est votre modèle principal et que son utilisation mensuelle est épuisée, le travail attend le début du mois suivant. Le haut du tableau de bord l’indique, par exemple : « Limite d’utilisation de l’IA incluse atteinte. Réinitialisation le 1er janvier. » Pour continuer d’ici là, passez à votre propre modèle dans **Paramètres**, sous **Modèle**.

## Avec un modèle de secours

Si votre Machine dispose d’un modèle de secours associé à un autre forfait ou fournisseur, il prend le relais lorsqu’une limite est atteinte et le travail ne s’interrompt pas. Le haut du tableau de bord indique : « Limite ChatGPT atteinte, utilisation de votre modèle de secours. » Si le modèle de secours cesse de fonctionner, les pauses reprennent.

## Changer de modèle principal

Le modèle principal est celui qu’utilise le reste de The Machine. Sur une Machine hébergée, changez-le sur votre page de configuration, dans Votre IA, ou avec **Modifier la connexion** sous **IA**. Sur votre propre ordinateur, consultez [ChatGPT](chatgpt.md), [Mistral](mistral.md) et le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
