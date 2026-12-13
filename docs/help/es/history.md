---
title: Historial
area: connections
summary: Un año de correos, reuniones, chats y páginas de Notion anteriores, o todo el historial, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: feadb24218b6c38a
---
## Qué conserva

Tu Machine incorpora aproximadamente un año de correos, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde se remonta», más abajo). Puedes encontrarlos en las búsquedas, también por significado; aparecen en los hilos y en el [Calendario](calendar.md) se muestran las reuniones pasadas.

Cada conexión de **Conexiones** indica hasta dónde llega, por ejemplo, **Historial: hasta** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) tiene en cuenta el historial: lo cercana que es tu relación con otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién, y las propias personas y organizaciones. También aparece en la cronología de cada persona u organización, para que siempre esté visible el último contacto. Las respuestas de tu Fleet sobre «quién conoce a alguien» usan el historial de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que los correos nuevos.

Tiene en cuenta aproximadamente los últimos 13 meses. Puedes buscar y leer el historial anterior.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca lo cuenta como contenido nuevo, nunca inicia una revisión ni lo añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Aparte de las búsquedas por significado, tu modelo de IA solo lo lee en estos cuatro casos:

- Para encontrar resultados de búsqueda, por ejemplo, para responder a una pregunta o trabajar en una tarea
- Correos con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- Un [resumen de reunión](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos con las personas con las que te reúnes
- Los correos que escribiste, para aprender cómo trabajas (consulta «Notas de tus propios mensajes», más abajo)

## Cuándo se ejecuta

Empieza después de la primera revisión de tus mensajes y, para cada conexión, cuando ya lleva una semana incorporada. También se aplica a las conexiones que añadas más adelante. Se ejecuta despacio en segundo plano y se pausa mientras se realiza una revisión o sincronización, cuando un servicio le pide que reduzca la velocidad o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha incorporado el historial de un buzón, tu Machine vuelve a leer los correos que conserva para buscar datos de reservas y billetes. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). El proceso va igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada más.

## Notas de tus propios mensajes

Cuando ya se han incorporado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez los correos que escribiste y conserva información sobre cómo trabajas: tus tarifas y condiciones, cómo prefieres que se hagan las cosas y de qué te encargas.

Se está probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, así como de lo que escribas, a medida que llega, aproximadamente una vez al día: `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) lo activa.

Las notas aparecen en **Aprendizaje**, en **Lo que he aprendido**, y cada una incluye dónde y cuándo la escribiste, además de tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Las notas eliminadas no vuelven a aparecer, aunque repitas lo mismo.

- Solo cuentan tus propias palabras. Lo que te haya pedido otra persona no describe cómo trabajas, y lo mismo ocurre con una reacción, una cita o un mensaje reenviado.
- Solo se conserva lo que perdura: «Nunca acepto llamadas antes de las 10» se guarda; «envíalo mañana», no.
- Lo que le dijiste a un cliente se queda con ese cliente. Solo se aplica a todo el mundo lo que les dijiste a tus propios compañeros, y a nadie más.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni a ningún otro servicio.
- Lo que le dijiste a un cliente se queda en su página de Graph. Solo se aplica a todo el mundo si se lo dijiste únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todo el mundo. Varias personas de un mismo cliente siguen contando como un solo cliente. Un acuerdo con un cliente sigue siendo suyo aunque se lo hayas contado a un compañero. En los demás chats de grupo, solo se conserva lo que se refiere a una persona, como quién hace una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el más reciente y lo que sustituye deja de aparecer en «Lo que he aprendido». Puedes **Deshacer** el cambio en **Cambios**. Un mensaje antiguo que llega más tarde nunca sustituye a algo más reciente.
- Cada conexión se procesa por separado, en cualquiera de los idiomas en los que escribas.
- Si una misma regla aparece dos veces con otras palabras, desde dos perspectivas o por partes, como un objetivo y su meta, se conserva una sola vez.
- Si una nota solo dijera «él» o «ella», se identifica a quién se refiere a partir de tu mensaje o se omite.
- Se clasifica como trabajo o personal según el motivo: reservar una tarde para tu coro es personal, aunque se lo hayas dicho a un cliente. Las notas personales no se incluyen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya ha pasado queda atrás.

Se ejecuta en segundo plano después de la primera revisión, espera mientras se prepara una revisión o una tarea, respeta los límites de tu plan como el resto de los procesos en segundo plano y usa como máximo 8 turnos pequeños por ejecución. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde se remonta

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones** y luego **Detalles**. Después, elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo más largo, continúa desde donde se había quedado; si eliges uno más corto, conserva lo que ya se había incorporado. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no incorporan el historial anterior.

**Todo** llega hasta donde alcanza la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya incorporado el primer año o los dos primeros años del historial de las demás conexiones. Un buzón con 100 000 correos tarda aproximadamente un día y medio y ocupa entre 0,3 y 1,5 GB de disco.

Los mensajes de LinkedIn y X se remontan 90 días y se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día. Si el sitio pone trabas, no se hace ninguna lectura durante un día, para mantener tu cuenta a salvo (`social_history_days`; 0 lo desactiva).
