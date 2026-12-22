---
title: Trakkr
area: connections
summary: Puntuaciones diarias sobre cómo las respuestas de IA mencionan tu marca, de Trakkr. Solo lee datos.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## Qué lee

Las puntuaciones que Trakkr guarda para tus marcas en respuestas de IA como ChatGPT, Claude, Perplexity y Gemini: los últimos 30 días al conectarlo y, después, cada día nuevo.

Para cada día: tu puntuación de visibilidad (de 0 a 100; cuanto antes te mencionen las respuestas de IA, más alta será), tu presencia (cuántas respuestas te mencionan), tu posición media y las menciones, además de las puntuaciones de la competencia. Cada día también se actualiza un resumen de 30 días con tu puntuación por modelo de IA y los sitios que más citan las respuestas de IA.

[Páginas](pages.md) y el chat pueden usar estos datos y enlazarlos como fuentes. Nunca crean tareas.

## Qué puede hacer

Nada en Trakkr. Solo lee datos y nunca cambia tus marcas, instrucciones ni ajustes.

## Qué necesita

Una clave de API de Trakkr. La API de Trakkr está incluida en su plan Scale. Lee hasta cinco marcas activas a las que la clave tenga acceso.

## Conectarla

1. En Trakkr: **Exports**, **API keys**. Crea una clave y cópiala.
2. En el panel: **Conexiones**, **+ Añadir**, Trakkr. En tu propio ordenador, `assistant connect trakkr` también te la pedirá.
3. Pega la clave, deja **Trabajo** (o elige **Personal**) y pulsa **Conectar**.

La clave se comprueba al momento y la conexión recibe el nombre de tu marca. Si más adelante Trakkr rechaza la clave, Trakkr en **Conexiones** te pedirá una nueva.

Primero se está probando Trakkr en unas pocas Machines, así que puede que aún no aparezca en **+ Añadir**.

## Desconectarla

En el panel: **Conexiones**, abre Trakkr y selecciona **Detalles** y, después, **Desconectar**. Se conserva lo que ya haya importado.
