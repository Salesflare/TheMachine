---
title: Trakkr
area: connections
summary: Puntuaciones diarias de Trakkr sobre cómo mencionan tu marca las respuestas de IA. Solo lee datos.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: 67eae9f38603ee96
---
## Qué lee

Las puntuaciones que Trakkr registra para tus marcas en respuestas de IA como ChatGPT, Claude, Perplexity y Gemini: los últimos 30 días al conectarlo y, después, cada día nuevo.

Por cada día: tu puntuación de visibilidad (de 0 a 100; cuanto antes te mencionen las respuestas de IA, más alta será), tu presencia (cuántas respuestas te mencionan), tu posición media y tus menciones, y las puntuaciones de tus competidores. Cada día también se actualiza un resumen de 30 días con tu puntuación en cada modelo de IA y los sitios que más citan las respuestas de IA.

Pregunta por estas cifras en el chat o encuéntralas en Buscar. Nunca generan tareas.

## Qué puede hacer

Nada en Trakkr. Solo lee y nunca cambia tus marcas, prompts ni ajustes.

## Qué necesita

Tu autorización en Trakkr, con cualquiera de sus planes de pago. Si no tienes el plan Scale, no necesitas una clave de API. Lee hasta cinco marcas activas que puedas ver allí.

Si tu plan no incluye competidores o sitios citados, aquí tampoco aparecerán. Con el plan Scale puedes usar una clave de API en su lugar.

## Conectarlo

1. En el panel: **Conexiones**, **Analítica**, Trakkr. Si usas una clave de API, también sirve `assistant connect trakkr`.
2. Mantén **Trabajo** (o elige **Personal**) y pulsa **Iniciar sesión con Trakkr**.
3. Pulsa **Abrir Trakkr** y autoriza el acceso allí. La conexión se completa automáticamente.

Para usar una clave, pulsa **Usar una clave de API en su lugar**. Crea una en Trakkr, en **Exportaciones**, **Claves de API**. Pégala y pulsa **Conectar**.

Lee tus marcas enseguida y pone a la conexión el nombre de esas marcas. Si Trakkr cierra la sesión o rechaza la clave, Trakkr, en **Conexiones**, te pedirá que vuelvas a conectarte. Cada espacio de trabajo de Trakkr tiene su propia conexión: vuelve a elegir Trakkr en **Añadir otro**.

¿Ya te has conectado con una clave? Inicia sesión de la misma forma. La conexión conserva el historial y no se importa nada dos veces.

## Desconectarlo

En el panel: **Conexiones**, abre Trakkr y pulsa **Detalles** y después **Desconectar**. Se conservará lo que ya haya importado. La sesión se elimina de tu Machine. También puedes cerrarla en Trakkr, en **Ajustes**, **API y MCP**.
