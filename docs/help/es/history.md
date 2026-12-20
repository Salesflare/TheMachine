---
title: Historial
area: connections
summary: Un año de correo, reuniones, chats y páginas de Notion anteriores, de forma predeterminada, o todo el historial si lo eliges, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 178f1cc22d06b1fe
---
## Qué incluye

Tu Machine incorpora aproximadamente un año de correo antiguo, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde», más abajo). Puedes encontrarlos con la búsqueda, también por significado; aparecen en los hilos y las reuniones pasadas, en el [Calendario](calendar.md).

En **Conexiones** puedes ver hasta dónde llega el historial de cada conexión, por ejemplo, **Historial: hasta** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) tiene en cuenta esta información: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién, y las personas y organizaciones en sí. También aparece en la cronología de cada persona u organización, así que siempre está ahí su último contacto. Las respuestas de tu Fleet a la pregunta «quién conoce a alguien» usan los datos de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que el correo nuevo.

Tiene en cuenta aproximadamente los últimos 13 meses. El historial anterior está disponible para buscar y leer.

## Qué no hace nunca

El historial por sí solo nunca crea una tarea ni una promesa, nunca cuenta como algo nuevo, nunca inicia una comprobación ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

El correo de hace más de un mes que aparece ahora también cuenta como historial, por ejemplo, mensajes antiguos que archivas o mueves a otra carpeta. Las tareas creadas a partir de esos mensajes antes de esto, que no hayas tocado, se cierran una sola vez como «No hace falta», con la opción de **Deshacer** durante un día.

Aparte de la búsqueda por significado, tu modelo de IA lee el historial en estos casos:

- para mostrar resultados de búsqueda, por ejemplo, cuando haces una pregunta o se está trabajando en una tarea
- para encontrar datos de reservas en el correo, para [viajes y eventos](calendar.md#trips-and-events)
- para preparar una [reunión](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te vas a reunir
- para aprender cómo trabajas a partir de los mensajes que escribiste, incluidas las decisiones duraderas, los motivos, las alternativas y las suposiciones que mencionaste
- si añades **¿Qué cambió?** en [Rutinas](routines.md), para buscar mensajes antiguos de correo y chat que coincidan con mensajes nuevos del mismo ámbito, Trabajo o Personal

## Cuándo se procesa

Empieza después de revisar tus mensajes por primera vez. Para cada conexión, empieza cuando ya se ha cargado su primera semana, también si la añades más adelante. Se procesa lentamente en segundo plano y se pausa mientras se ejecuta una comprobación o una sincronización, cuando un servicio pide que reduzca la velocidad o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha cargado el historial de un buzón, tu Machine vuelve a leer una vez el correo que conserva para buscar datos de reservas y billetes. Así también aparecen las reservas antiguas en [viajes y eventos](calendar.md#trips-and-events). El proceso es igual de lento y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tus propios mensajes

Cuando ya se han cargado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez el correo que escribiste y guarda cómo trabajas: tus tarifas y condiciones, cómo te gusta hacer las cosas y de qué te encargas.

Estamos probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, así como de lo que escribes a medida que llega, aproximadamente una vez al día: `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) activa esta función.

Las notas aparecen en **Aprendizaje**, en **Lo que he aprendido**, cada una con el lugar y la fecha en que la escribiste, y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Si quitas una, no vuelve a aparecer, aunque vuelvas a decirlo.

- Solo cuenta lo que escribes tú. Lo que te pide otra persona no indica cómo trabajas; tampoco una reacción, una cita o un mensaje reenviado.
- Solo lo que perdura: se guarda «Nunca atiendo llamadas antes de las 10», pero no «envíalo mañana».
- Lo que le dices a un cliente se queda con ese cliente. Solo lo que les dices a tus propios compañeros, y a nadie más, se aplica a todo el mundo.
- Lo que dices sobre ti, tu producto o tu hogar se guarda como información tuya, en «Lo que he aprendido», nunca en la página de la persona a quien se lo dijiste. Su página solo incluye información sobre esa persona, como su precio o su pedido, cuando hablas de ella por su nombre.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni ningún otro servicio.
- Lo que le dices a un cliente se queda en la página de Graph de ese cliente. Solo se aplica a todo el mundo cuando se lo dices únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todo el mundo. Varias personas de un mismo cliente siguen contando como un solo cliente. Un acuerdo para un cliente se queda con ese cliente, aunque se lo hayas dicho a un compañero. De otros chats de grupo solo se guarda lo que se refiere a una persona, como quién se encarga de una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el más reciente y lo que sustituye deja de aparecer en «Lo que he aprendido». Puedes **Deshacer** el cambio en **Cambios**. Un mensaje antiguo que llega más tarde nunca sustituye a algo más reciente.
- Cada conexión se procesa por separado, en cualquier idioma que escribas.
- Si escribes dos veces la misma regla, con otras palabras, desde dos perspectivas o por partes (un objetivo y su meta), solo se guarda una vez.
- Si una nota solo dijera «él» o «ella», se indica quién es según tu mensaje o se omite.
- Se clasifica como Trabajo o Personal según el motivo. Reservar una tarde para tu coro es Personal, aunque se lo hayas dicho a un cliente. Las notas personales no aparecen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya ha pasado, queda atrás.

Se procesa en segundo plano después de la primera revisión. Espera mientras se ejecuta una comprobación o se prepara una tarea, respeta los límites de tu plan como el resto de las tareas en segundo plano y usa como máximo 8 turnos breves por pasada. `history_notes: false` en el archivo de ajustes desactiva esta función.

## Hasta dónde

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, pulsa **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo más largo, el proceso continúa desde donde se quedó; si eliges uno más corto, se conserva lo que ya se ha cargado. En tu propio ordenador, `history_days` en el archivo de ajustes configura el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no importan historial antiguo.

**Todo** carga el historial hasta donde llega la fuente, al mismo ritmo lento, después de los mensajes nuevos y del primer año o los dos primeros años de las demás conexiones. Un buzón con 100,000 correos tarda aproximadamente un día y medio y ocupa entre 0.3 y 1.5 GB en el disco.

Los mensajes de LinkedIn y X se remontan a 90 días y se leen muy despacio: unas pocas lecturas breves por hora, solo durante el día, y ninguna durante un día si el sitio pone límites, para mantener tu cuenta a salvo (`social_history_days`, 0 lo desactiva).
