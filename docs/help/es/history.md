---
title: Historial
area: connections
summary: Por defecto, un año de correos, reuniones, chats y páginas de Notion anteriores, o todo el historial, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 3bf6c3e240485640
---
## Qué conserva

Tu Machine importa aproximadamente un año de correos, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde llega», más abajo). Puedes encontrarlos con la búsqueda, también por significado; los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones anteriores.

En **Conexiones** puedes ver hasta dónde llega cada conexión, por ejemplo, **Historial: hasta** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y quiénes son esas personas y organizaciones. También aparece en la cronología de cada persona u organización, para que siempre puedas ver el último contacto. Las respuestas de tu Fleet a «quién conoce a alguien» usan esta información de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que los correos nuevos.

Tiene en cuenta aproximadamente los últimos 13 meses. Puedes buscar y leer el historial más antiguo.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca cuenta como algo nuevo, nunca inicia una revisión ni añade información a un proyecto. El historial personal sigue siendo personal, como el correo personal.

Los correos de hace más de un mes que aparecen por primera vez ahora también cuentan como historial, por ejemplo, los mensajes antiguos que archivas o mueves a otra carpeta. Las tareas creadas antes a partir de esos correos y que no hayas tocado se cierran una sola vez como No hace falta, con la opción de deshacer durante un día.

Aparte de la búsqueda por significado, tu modelo de IA solo lee ese contenido en cuatro casos:

- cuando aparece en los resultados de una búsqueda, por ejemplo, para responder a una pregunta que haces o para trabajar en una tarea
- los correos con detalles de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- la [preparación de reuniones](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos con las personas con las que te reúnes
- los correos que has escrito, para aprender cómo trabajas (consulta «Notas de tus propios mensajes», más abajo)

## Cuándo se ejecuta

Empieza después del primer análisis de tus mensajes y, para cada conexión, solo cuando ya lleva una semana sincronizada. También se aplica a las conexiones que añadas más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una revisión o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha importado el historial de un buzón, tu Machine vuelve a leer sus correos una vez más para buscar detalles de reservas y billetes. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). Lo hace igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tus propios mensajes

Cuando ya se han importado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez los correos que has escrito y guarda cómo trabajas: tus tarifas y condiciones, cómo prefieres que se hagan las cosas y de qué te encargas.

Se está probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, así como de lo que escribes a medida que llega, aproximadamente una vez al día: `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

Aparecen en **Aprendizaje**, en **Lo que he aprendido**, cada una con dónde y cuándo la escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Si quitas una nota, no vuelve a aparecer, aunque digas lo mismo otra vez.

- Solo cuenta lo que escribes tú. Lo que te pide otra persona no indica cómo trabajas, y tampoco cuentan las reacciones, las citas ni los mensajes reenviados.
- Solo guarda información duradera: conserva «Nunca acepto llamadas antes de las 10», pero no «envíalo mañana».
- Lo que le cuentas a un cliente se queda con ese cliente. Solo se aplica a todo el mundo lo que cuentas a tus propios compañeros y a nadie más.
- Lo que dices sobre ti, tu producto o tu Hogar se guarda como información tuya, en «Lo que he aprendido», nunca en la página de la persona a la que se lo dijiste. En su página solo aparece lo que trata sobre ella, como su precio o su pedido, si la mencionas por su nombre.
- Lee lo que tu Machine ya tiene. No solicita información a Slack, WhatsApp ni a ningún otro servicio.
- Lo que le cuentas a un cliente se queda en su página de Graph. Solo se aplica a todo el mundo lo que cuentas únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todo el mundo. Varias personas de un mismo cliente siguen siendo un solo cliente. Un acuerdo con un cliente sigue siendo suyo aunque se lo hayas contado a un compañero. En los demás chats de grupo, solo se guarda lo que trata sobre una persona, como quién se encarga de una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el más reciente y lo que sustituye deja de aparecer en «Lo que he aprendido». Puedes usar **Deshacer** en **Cambios**. Un mensaje antiguo que llegue más tarde nunca sustituye a uno más reciente.
- Cada conexión se procesa por separado, en cualquier idioma en que escribas.
- Si escribes dos veces la misma regla con otras palabras, desde dos perspectivas o por partes (un objetivo y su meta), se guarda una sola vez.
- Si una nota solo dijera «él» o «ella», identifica a quién se refiere a partir de tu mensaje o la omite.
- Se clasifica como Trabajo o Personal según el motivo: reservar una tarde para tu coro es algo personal, aunque se lo hayas dicho a un cliente. Las notas personales no se incluyen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya ha terminado, terminado está.

Se ejecuta en segundo plano después del primer análisis, espera mientras se prepara una revisión o una tarea, respeta los límites de tu plan igual que otros procesos en segundo plano y usa como máximo 8 turnos pequeños por pasada. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde llega

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, toca **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo más largo, continúa desde donde se quedó; si eliges uno más corto, conserva lo que ya se ha importado. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no importan el historial antiguo.

**Todo** llega hasta donde permita la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya importado el primer año o los dos primeros años de cada una de las demás conexiones. Un buzón con 100,000 correos tarda aproximadamente un día y medio y ocupa entre 0.3 y 1.5 GB en el disco.

Los mensajes de LinkedIn y X se remontan 90 días y se leen muy despacio: unas pocas consultas pequeñas por hora, solo durante el día y ninguna durante un día si el sitio pone límites, para mantener tu cuenta segura (`social_history_days`, 0 lo desactiva).
