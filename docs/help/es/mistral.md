---
title: Mistral
area: connections
summary: Usa los modelos de Mistral en tu Machine con una clave de API de Mistral. Le Chat Pro incluye créditos de API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## Para qué sirve

Mistral es un proveedor europeo de IA. Con una clave de API de Mistral, tu Machine lee y redacta con sus modelos. The Machine no tiene una IA propia: las solicitudes van directamente a Mistral, con tu cuenta y según sus condiciones.

## Consigue una clave

Mistral no permite iniciar sesión desde otras aplicaciones, así que necesitas una clave de API. En la [consola de Mistral](https://console.mistral.ai/), abre API keys y crea una. Le Chat Pro incluye créditos de API mensuales; cuando se agoten, Mistral cobra por uso.

## Conéctalo

En una Machine alojada, abre la página de configuración, ve a Tu IA y abre **Otros servicios de IA**. Elige Mistral como proveedor, pega la clave y pulsa **Guardar clave**. Primero se comprueba la clave con Mistral y tu Machine la prueba con una solicitud mínima. Si la clave no es válida, se indica ahí mismo y no se guarda nada.

Mistral Large pasa a ser el modelo principal. También está Mistral Small, una opción más barata para los chats o como alternativa si el modelo principal no está disponible.

Si usas tu propio ordenador, consulta la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Uso

En **Ajustes**, **Modelo** indica «Usa tu clave de API de Mistral». Las claves de API no tienen límites de uso, así que el trabajo en segundo plano nunca se detiene por eso. Consulta [Modelo](model.md).

## Elimínalo

En la página de configuración, en Tu IA, pulsa **Quitar** junto a Mistral, en **Claves**. La clave se elimina de tu Machine y, si Mistral ejecutaba el modelo principal, otro modelo conectado lo sustituye. Para cancelar la propia clave, elimínala en la consola de Mistral.
