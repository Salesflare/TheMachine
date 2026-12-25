---
title: Mistral
area: connections
summary: Usa los modelos de Mistral en tu Machine con una clave de API de Mistral. Le Chat Pro incluye créditos de API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## Para qué sirve

Mistral es un proveedor europeo de IA. Con una clave de API de Mistral, tu Machine lee y redacta con los modelos de Mistral. No entrenamos modelos de IA: las solicitudes van directamente a Mistral, con tu cuenta y según sus condiciones. Si eliges la IA incluida, se ejecuta en Microsoft Azure OpenAI. Las solicitudes también pueden procesarse fuera de la UE.

## Consigue una clave

Mistral no permite iniciar sesión desde otras aplicaciones, así que necesitas una clave de API. En la [consola de Mistral](https://console.mistral.ai/), abre las claves de API y crea una. Le Chat Pro incluye créditos de API mensuales. Cuando se agoten, Mistral te cobrará por uso.

## Conéctala

En una Machine alojada, abre la página de configuración, ve a Tu IA y abre **Otros servicios de IA**. Elige Mistral como proveedor, pega la clave y pulsa **Guardar clave**. Primero se comprueba la clave con Mistral y tu Machine la prueba con una solicitud muy pequeña. Si la clave no es válida, verás un aviso en ese momento y no se guardará.

Mistral Large pasa a ser el modelo principal. También está Mistral Small, una opción más económica para los chats o como alternativa.

Si usas tu propio ordenador, consulta la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Uso

En **Ajustes**, **Modelo** indica «Usa tu clave de API de Mistral». Las claves de API no tienen límites de uso, así que el trabajo en segundo plano nunca se detiene por ese motivo. Consulta [Modelo](model.md).

## Quitarla

En la página de configuración, dentro de Tu IA, pulsa **Quitar** junto a Mistral, en **Claves**. La clave se elimina de tu Machine y, si Mistral ejecutaba tu modelo principal, otro modelo conectado toma el relevo. Para cancelar la clave, elimínala en la consola de Mistral. Hasta que lo hagas, seguirá funcionando, y las copias de seguridad cifradas anteriores de tu Machine pueden conservarla hasta que caduquen.
