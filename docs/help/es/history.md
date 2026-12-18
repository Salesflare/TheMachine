---
title: Historial
area: connections
summary: Por defecto, conserva un año de correos, reuniones, chats y páginas de Notion anteriores, o todo el historial si lo eliges, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 18f25c02a31809b0
---
## Qué conserva

Tu Machine importa alrededor de un año de correos antiguos, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta cuándo», más abajo). Puedes encontrarlos con la búsqueda, también por significado. Los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones anteriores.

En **Conexiones**, cada conexión indica hasta dónde llega el historial, por ejemplo, **Historial: hasta** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) tiene en cuenta el historial: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y las personas y organizaciones. También aparece en la cronología de cada persona u organización, así que siempre puedes ver cuándo fue el último contacto. Las respuestas de tu Fleet a «quién conoce a quién» usan el historial de las cuentas de trabajo y siguen las mismas [reglas para compartir](sharing-rules.md) que los correos nuevos.

Tiene en cuenta aproximadamente los últimos 13 meses. El historial anterior está disponible para buscar y leer.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca cuenta como algo nuevo, nunca inicia una revisión ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

El correo de hace más de un mes que aparece solo ahora también cuenta como historial. Por ejemplo, mensajes antiguos que archives o muevas a otra carpeta.

Aparte de la búsqueda por significado, tu modelo de IA solo lo lee en estos cuatro casos:

- Para mostrar lo que encuentra una búsqueda, por ejemplo, al responder a una pregunta o mientras se trabaja en una tarea
- Para consultar correos con detalles de reservas, en [viajes y eventos](calendar.md#trips-and-events)
- Para preparar una [reunión](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos con las personas con las que te reúnes
- Para aprender cómo trabajas a partir de los correos que escribiste (consulta «Notas de tus propios mensajes», más abajo)

## Cuándo se ejecuta

Empieza después de revisar tus mensajes por primera vez y, en cada conexión, cuando ya ha pasado su primera semana. También se aplica a las conexiones que añadas más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una revisión o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando termina de importar el historial de un buzón, tu Machine vuelve a leer una vez los correos que conserva para buscar detalles de reservas y entradas. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). El proceso va igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tus propios mensajes

Cuando ya se han importado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez los correos que escribiste y guarda cómo trabajas: tus tarifas y condiciones, cómo te gusta hacer las cosas y de qué te encargas.

Se está probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, además de lo que escribes a medida que llega, aproximadamente una vez al día. Para activarla, añade `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Las notas aparecen en **Aprendizaje**, **Lo que he aprendido**, cada una con el lugar y la fecha en que la escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Si quitas una nota, no vuelve a aparecer, aunque repitas lo que decía.

- Solo cuentan tus propias palabras. Lo que otra persona te pidió no indica cómo trabajas, y tampoco cuentan las reacciones, las citas ni los mensajes reenviados.
- Solo se guarda lo que perdura: «Nunca cojo llamadas antes de las 10» se guarda; «envíalo mañana», no.
- Lo que le dices a un cliente se queda con ese cliente. Lo que les dices solo a tus compañeros, y a nadie más, se aplica a todos.
- Lo que dices sobre ti, tu producto o tu Hogar se guarda como información tuya, en «Lo que he aprendido», nunca en la página de la persona a la que se lo dijiste. En su página solo aparece lo que tiene que ver con esa persona, como su precio o su pedido, cuando hablas de ella por su nombre.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni ningún otro servicio.
- Lo que le dices a un cliente se queda en su página de Graph. Solo se aplica a todos si se lo has dicho únicamente a tus compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todos. Varias personas de un cliente siguen siendo un solo cliente. Un acuerdo para un cliente se queda con ese cliente, aunque se lo hayas contado a un compañero. De otros chats de grupo solo se guarda lo que se refiere a una persona, como quién hace una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el nuevo y lo que sustituye deja de aparecer en «Lo que he aprendido». Puedes recuperarlo con **Deshacer**, en **Cambios**. Un mensaje antiguo que llega más tarde nunca sustituye a uno más reciente.
- Cada conexión se procesa por separado, en cualquier idioma que escribas.
- Si escribes dos veces la misma regla con otras palabras o desde dos perspectivas, o en partes (un objetivo y su meta), solo se guarda una vez.
- Si una nota solo dijera «él» o «ella», se identifica a la persona a partir de tu mensaje o se omite.
- Se determina si algo es de trabajo o personal según el motivo: reservar una tarde para tu coro es algo personal, aunque se lo hayas dicho a un cliente. Las notas personales no se incluyen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya ha pasado, queda atrás.

Se ejecuta en segundo plano después de la primera revisión, espera mientras se prepara una revisión o una tarea, respeta los límites de tu plan igual que otros procesos en segundo plano y usa como máximo 8 turnos pequeños por pasada. Añade `history_notes: false` al archivo de ajustes para desactivarlo.

## Hasta cuándo

Aproximadamente un año. Para cambiarlo en una conexión, abre su ficha en **Conexiones**, toca **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo más largo, continúa desde donde se quedó; si eliges uno más corto, conserva lo que ya se importó. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no importan historial anterior.

**Todo** importa tanto historial como tenga la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya importado el primer año o los dos primeros años de las demás conexiones. Un buzón con 100,000 correos tarda alrededor de un día y medio y ocupa entre 0.3 y 1.5 GB en disco.

Los mensajes de LinkedIn y X se remontan 90 días y se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día, y ninguna durante un día entero si el sitio pone límites, para mantener tu cuenta a salvo (`social_history_days`, 0 lo desactiva).
