---
title: Rankshift
area: connections
summary: Cifras diarias de cuántas veces las respuestas de IA mencionan tu marca, de Rankshift. Solo consulta datos.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## Qué lee

Las cifras que Rankshift registra sobre tu propia marca en respuestas de IA como ChatGPT, Perplexity y Gemini: los últimos 30 días al conectar y, después, los datos de cada nuevo día.

Cada día: tu visibilidad (en cuántas respuestas de IA apareció tu marca), tu cuota de voz, cuántas veces citaron tu sitio web, tu visibilidad por modelo de IA y los competidores que Rankshift registra junto a ti. Además, cada día se actualiza un resumen de 30 días con los sitios que más citan las respuestas de IA.

Pregunta por estas cifras en el chat o encuéntralas en Buscar. Nunca generan tareas.

## Qué puede hacer

Nada en Rankshift. Solo consulta datos y nunca cambia tus prompts, marcas ni ajustes.

## Qué necesita

Un token de API de Rankshift. Cada token permite consultar un proyecto. El acceso a la API está incluido en los planes de pago de Rankshift.

## Conectarlo

1. En Rankshift: **Integraciones**, **API**. Crea un token y cópialo.
2. En el panel: **Conexiones**, **Analítica**, Rankshift. En tu ordenador, `assistant connect rankshift` también te lo pide.
3. Pega el token, deja **Trabajo** (o elige **Personal**) y pulsa **Conectar**.

Comprueba el token al momento y le pone a la conexión el nombre de tu marca. Si el proyecto todavía no tiene ninguna marca marcada como propia, te indica que primero lo hagas en Rankshift. Si más adelante Rankshift rechaza el token, Rankshift en **Conexiones** te pedirá uno nuevo.

## Eliminarlo

En el panel: **Conexiones**, abre Rankshift, **Detalles** y luego **Desconectar**. Los datos que ya haya importado se mantienen.
