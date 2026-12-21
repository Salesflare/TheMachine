---
title: Rankshift
area: connections
summary: Datos diarios sobre la frecuencia con la que las respuestas de IA mencionan tu marca, de Rankshift. Solo lectura.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## Qué lee

Los datos que Rankshift registra sobre tu propia marca en respuestas de IA, como las de ChatGPT, Perplexity y Gemini: los últimos 30 días al conectarla y, después, cada nuevo día.

Cada día: tu visibilidad (en cuántas respuestas de IA aparece tu marca), tu cuota de voz, cuántas veces se citó tu sitio web, la visibilidad en cada modelo de IA y los competidores que Rankshift sigue junto a ti. También se actualiza cada día un resumen de 30 días con los sitios web más citados en las respuestas de IA.

[Páginas](pages.md) y el chat pueden usar estos datos y enlazarlos como fuentes. Nunca crean tareas.

## Qué puede hacer

Nada en Rankshift. Solo lee y nunca cambia tus instrucciones, marcas ni ajustes.

## Qué necesita

Un token de API de Rankshift. Cada token permite leer un proyecto. El acceso a la API está incluido en los planes de pago de Rankshift.

## Conectarla

1. En Rankshift: **Integraciones**, **API**. Crea un token y cópialo.
2. En el panel: **Conexiones**, **+ Añadir**, Rankshift. En tu propio ordenador, `assistant connect rankshift` también te lo pide.
3. Pega el token, deja **Trabajo** (o elige **Personal**) y pulsa **Conectar**.

Comprueba el token al momento y pone a la conexión el nombre de tu marca. Si el proyecto todavía no tiene ninguna marca marcada como propia, te indica que primero lo hagas en Rankshift. Si más adelante Rankshift rechaza el token, Rankshift te pedirá uno nuevo en **Conexiones**.

Rankshift se está probando primero en unas pocas Machines, así que puede que todavía no aparezca en **+ Añadir**.

## Desconectarla

En el panel: **Conexiones**, abre Rankshift, **Detalles** y luego **Desconectar**. Lo que ya haya importado se conserva.
