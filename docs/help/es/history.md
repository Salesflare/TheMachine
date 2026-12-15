---
title: Historial
area: connections
summary: Un año de correo, reuniones, chats y páginas de Notion anteriores, por defecto, o todo el historial si lo eliges, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 84c4557052fc89d5
---
## Qué conserva

Tu Machine importa aproximadamente un año de correo, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde», más abajo). Puedes encontrarlos con la búsqueda, también por significado. Los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones pasadas.

En **Conexiones** puedes ver hasta dónde llega cada conexión, por ejemplo, **Historial: desde** noviembre de 2025.

## Qué aporta a tu Graph

Tu [Graph](graph.md) tiene en cuenta esta información: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y quiénes son esas personas y organizaciones. También aparece en la cronología de cada persona u organización, así que siempre puedes ver cuándo fue el último contacto. Las respuestas de tu Fleet a «quién conoce a quién» usan esta información de las cuentas de trabajo y siguen las mismas [reglas para compartir](sharing-rules.md) que el correo nuevo.

Tiene en cuenta aproximadamente los últimos 13 meses. Puedes buscar y leer el historial anterior.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca cuenta como algo nuevo, nunca inicia una revisión ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Aparte de la búsqueda por significado, tu modelo de IA solo lo lee en estos cuatro casos:

- Para mostrar lo que encuentra una búsqueda, por ejemplo, al responder a una pregunta tuya o al trabajar en una tarea
- Para encontrar datos de reservas en el correo y añadirlos a [viajes y eventos](calendar.md#trips-and-events)
- Para preparar una [reunión](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te reúnes
- Para aprender cómo trabajas a partir del correo que has escrito tú (consulta «Notas de tus propios mensajes», más abajo)

## Cuándo se ejecuta

Empieza después de la primera revisión de tus mensajes. Para cada conexión, espera a que se haya incorporado su primera semana. También lo hace con las conexiones que añades más tarde. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una revisión o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre van primero.

Cuando ya se ha incorporado el historial de un buzón, tu Machine vuelve a leer el correo que conserva para buscar datos de reservas y billetes. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). Lo hace igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tus propios mensajes

Cuando ya se han incorporado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez el correo que has escrito tú y guarda información sobre cómo trabajas: tus tarifas y condiciones, cómo te gusta hacer las cosas y de qué te ocupas.

Se está probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, además de lo que escribes a medida que llega, aproximadamente una vez al día. Para activarla, usa `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Las notas aparecen en **Aprendizaje**, **Lo que he aprendido**, con el lugar y el momento en que escribiste cada una, además de tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Una nota eliminada no vuelve a aparecer, aunque la repitas.

- Solo cuenta lo que escribes tú. Lo que te ha pedido otra persona no indica cómo trabajas, y tampoco cuentan las reacciones, las citas ni los mensajes reenviados.
- Solo guarda lo que se mantiene en el tiempo: se conserva «Nunca cojo llamadas antes de las 10», pero no «Envíalo mañana».
- Lo que le cuentas a un cliente se queda con ese cliente. Solo lo que cuentas a tus propios compañeros, y a nadie más, se aplica a todo el mundo.
- Lo que cuentas sobre ti, tu producto o tu hogar se guarda como información tuya, en «Lo que he aprendido», nunca bajo el nombre de la persona a quien se lo dijiste. En la página de esa persona solo aparece lo que habla de ella, como su precio o su pedido, y que la menciona por su nombre.
- Lee lo que tu Machine ya tiene. No pide nada a Slack, WhatsApp ni a ningún otro servicio.
- Algo que le cuentas a un cliente se queda con ese cliente, en su página de Graph. Solo se aplica a todo el mundo si se lo has contado únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todo el mundo. Varias personas de un mismo cliente siguen siendo un solo cliente. Un trato de un cliente se queda con ese cliente aunque se lo hayas contado a un compañero. En otros chats de grupo, solo guarda lo que trata sobre una persona, como quién se ocupa de una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el más reciente y lo que sustituye deja de aparecer en «Lo que he aprendido». Puedes usar **Deshacer** en **Cambios**. Si un mensaje antiguo llega más tarde, nunca sustituye a algo más reciente.
- Cada conexión se procesa por separado, en cualquiera de los idiomas que escribas.
- Si escribes la misma regla dos veces con otras palabras o desde dos perspectivas, o la divides en varias partes (un objetivo y su meta), solo se guarda una vez.
- Si una nota solo dijera «él» o «ella», identifica a la persona a partir de tu mensaje o no se guarda.
- Se clasifica como Trabajo o Personal según el motivo: reservar una tarde para tu coro es Personal, aunque se lo hayas contado a un cliente. Las notas Personales no aparecen en el trabajo.
- Nunca crea una tarea, una promesa ni una respuesta. Lo que ya ha pasado, pasado está.

Se ejecuta en segundo plano después de la primera revisión y espera mientras se prepara una revisión o una tarea. También respeta los límites de tu plan, como el resto del trabajo en segundo plano, y usa como máximo 8 ciclos cortos por pasada. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, toca **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo más largo, continúa desde donde se detuvo. Si eliges uno más corto, conserva lo que ya se ha incorporado. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no importan el historial anterior.

**Todo** llega hasta donde permite la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya incorporado el primer año o los dos primeros años de cada una de las demás conexiones. Un buzón con 100,000 correos tarda aproximadamente un día y medio y ocupa entre 0.3 y 1.5 GB en disco.

Los mensajes de LinkedIn y X se remontan a 90 días y se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día, y ninguna durante un día si el sitio pone límites, para mantener tu cuenta segura (`social_history_days`, 0 lo desactiva).
