---
title: Mistral
area: connections
summary: Utilisez les modèles de Mistral sur votre Machine avec une clé API Mistral. Le Chat Pro inclut des crédits API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## À quoi ça sert

Mistral est un fournisseur européen d’IA. Avec une clé API Mistral, votre Machine lit et rédige avec les modèles de Mistral. Nous n’entraînons pas de modèles d’IA : les requêtes sont envoyées directement à Mistral, sous votre compte et selon ses conditions. Si vous choisissez l’IA incluse, elle fonctionne sur Microsoft Azure OpenAI. Les requêtes peuvent aussi être traitées hors de l’UE.

## Obtenir une clé

Mistral ne permet pas de se connecter à partir d’autres applications. Vous avez donc besoin d’une clé API. Dans la [console Mistral](https://console.mistral.ai/), ouvrez la section des clés API et créez-en une. Le Chat Pro inclut des crédits API mensuels. Une fois ceux-ci épuisés, Mistral facture chaque utilisation.

## Connecter Mistral

Sur une Machine hébergée, ouvrez votre page de configuration, accédez à Votre IA, puis ouvrez **Autres services d’IA**. Choisissez Mistral comme fournisseur, collez la clé et appuyez sur **Enregistrer la clé**. La clé est d’abord vérifiée auprès de Mistral, puis votre Machine l’essaie avec une toute petite requête. Si elle est incorrecte, un message s’affiche immédiatement et rien n’est enregistré.

Mistral Large devient le modèle principal. Mistral Small est également disponible, à moindre coût, pour les chats ou comme modèle de secours.

Sur votre propre ordinateur, consultez le [guide des modèles](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Utilisation

Dans **Paramètres**, **Modèle** indique « Utilise votre clé API Mistral ». Une clé API n’a pas de limite d’utilisation, donc les tâches en arrière-plan ne sont jamais interrompues. Consultez [Modèle](model.md).

## Retirer Mistral

Sur votre page de configuration, sous Votre IA, appuyez sur **Retirer** à côté de Mistral dans Clés. La clé est supprimée de votre Machine. Si Mistral exécutait votre modèle principal, un autre modèle connecté prend le relais. Pour annuler la clé elle-même, supprimez-la dans la console Mistral.
