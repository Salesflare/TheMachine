---
title: Mistral
area: connections
summary: Utilisez les modèles de Mistral sur votre Machine avec une clé API Mistral. Le Chat Pro inclut des crédits API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## À quoi ça sert

Mistral est un fournisseur européen d’IA. Avec une clé API Mistral, votre Machine lit et rédige avec les modèles de Mistral. The Machine n’a pas sa propre IA : les requêtes sont envoyées directement à Mistral, avec votre compte et selon ses conditions.

## Obtenir une clé

Mistral ne propose pas de connexion pour les autres applications. Il faut donc une clé API. Dans la [console Mistral](https://console.mistral.ai/), ouvrez la section des clés API et créez-en une. Le Chat Pro inclut des crédits API mensuels. Une fois ces crédits utilisés, Mistral facture chaque utilisation.

## Connecter Mistral

Sur une Machine hébergée, ouvrez votre page de configuration, accédez à Votre IA, puis à **Autres services d’IA**. Choisissez Mistral comme fournisseur, collez la clé et appuyez sur **Enregistrer la clé**. La clé est d’abord vérifiée auprès de Mistral, puis votre Machine la teste avec une toute petite requête. Si la clé est incorrecte, un message s’affiche à cet endroit et rien n’est enregistré.

Mistral Large devient le modèle principal. Mistral Small est également disponible, à moindre coût, pour les chats ou comme solution de secours.

Sur votre propre ordinateur, consultez le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Utilisation

Dans **Paramètres**, **Modèle** indique « Utilise votre clé API Mistral ». Une clé API n’a pas de limite d’utilisation, donc les tâches en arrière-plan ne sont jamais mises en pause pour cette raison. Consultez [Modèle](model.md).

## Supprimer Mistral

Sur votre page de configuration, dans Votre IA, appuyez sur **Retirer** à côté de Mistral dans **Clés**. La clé est supprimée de votre Machine. Si Mistral exécutait le modèle principal, un autre modèle connecté prend le relais. Pour révoquer la clé elle-même, supprimez-la dans la console Mistral.
