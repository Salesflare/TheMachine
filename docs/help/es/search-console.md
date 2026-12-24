---
title: Google Search Console
area: connections
summary: Consulta el rendimiento de tus sitios en Google Search desde Google Search Console. Solo lee datos.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## Qué datos lee

De cada sitio que sigues: clics, impresiones, tasa de clics y posición media de cada día. Al conectarlo, lee los últimos 30 días y, después, cada día nuevo. Google tarda dos o tres días en completar los datos de un día, así que los más recientes tienen unos días.

Cada día nuevo también actualiza un resumen de los últimos 28 días: cómo se comparan con los 28 anteriores, tus búsquedas y páginas principales, y las que han ganado o perdido claramente clics. Google omite las búsquedas poco frecuentes, así que la suma de las búsquedas es inferior al total.

Pregunta por estos datos en el chat o búscalos en Search. Nunca generan tareas.

## Qué puede hacer

Nada en Search Console. Solo lee datos y nunca modifica tus sitios, sitemaps ni usuarios.

## Qué permiso solicita

Permiso para ver los datos de Search Console de la cuenta de Google que elijas. El inicio de sesión es independiente: lo que esa cuenta ya hace aquí, como usar el correo y el calendario, no cambia.

Funciona en una Machine en tu propio ordenador cuando Gmail o Google Calendar están conectados ahí con tu propia app de Google. Las Machine que alojamos todavía no lo ofrecen.

## Cómo conectarlo

1. En el panel de control: **Conexiones**, **Analítica**, Google Search Console. En tu propio ordenador, `assistant connect search_console` hace lo mismo.
2. Deja **Trabajo** (o elige **Personal**) y pulsa **Conectar**.
3. Elige la cuenta de Google con la que abres Search Console y permite el acceso en la página de Google.
4. Elige tus sitios. Si Search Console incluye un dominio completo, sus direcciones individuales forman parte de él y no aparecen en la lista.

Si aparece un mensaje que indica que la API de Search Console está desactivada en tu proyecto de Google Cloud, pulsa **Abrir Google Cloud**. Inicia sesión con la cuenta que creó tu app de Google, pulsa **Habilitar**, espera un minuto y luego pulsa **Reintentar**. Si Google cierra la sesión más adelante, Search Console en **Conexiones** te pedirá que vuelvas a iniciar sesión.

Para seguir otros sitios, abre Search Console en **Conexiones**, pulsa **Detalles** y luego **Reconectar**.

## Cómo quitarlo

En el panel de control: **Conexiones**, abre Search Console, pulsa **Detalles** y luego **Desconectar**. Se elimina el inicio de sesión de tu Machine. Los datos que ya había importado se quedan.
