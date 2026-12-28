---
title: Historial
area: connections
summary: Un año de correo, reuniones, chats y páginas de Notion anteriores, o todo el historial, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: b6e949f4a44a7452
---
## Qué conserva

Tu Machine importa aproximadamente un año de correo anterior, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si así lo eliges (consulta «Hasta dónde llega», más abajo). Puedes encontrarlos con Buscar, también por significado. Los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones pasadas.

En **Conexiones** puedes ver hasta dónde llega cada conexión, por ejemplo, **Historial: desde** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: cuánto conoces a cada persona, cuándo hablaste con ella por última vez, quién conoce a quién, y las personas y organizaciones en sí. También aparece en la cronología de cada persona u organización, para que siempre esté ahí su último contacto. Las respuestas de tu Fleet a «quién conoce a alguien» usan el historial de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que el correo nuevo.

Tiene en cuenta aproximadamente los últimos 13 meses. El historial más antiguo está disponible para buscar y leer.

## Qué nunca hace

El historial por sí solo nunca crea una tarea ni una promesa, nunca cuenta como algo nuevo, nunca inicia una revisión ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Un mensaje de hace más de un mes que aparece por primera vez ahora también cuenta como historial. Por ejemplo, un correo antiguo que archivas o mueves a otra carpeta. Las tareas creadas antes a partir de esos correos, que no hayas tocado, se cierran una sola vez como No hace falta. Puedes deshacerlo durante un día.

Aparte de Buscar por significado, tu modelo de IA lee este contenido en estos casos:

- cuando aparece en los resultados de una búsqueda, por ejemplo, para responder a una pregunta o trabajar en una tarea
- en correos con detalles de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- en el [resumen previo de una reunión](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te vas a reunir
- en los mensajes que escribiste, para aprender cómo trabajas, incluidas las decisiones duraderas, sus motivos y las alternativas y suposiciones que compartiste
- si añades **¿Qué cambió?** en [Rutinas](routines.md), en correos y mensajes de chat antiguos que coincidan con los nuevos del mismo lado, Trabajo o Personal

## Cuándo se ejecuta

Empieza después de revisar tus mensajes por primera vez. Para cada conexión, solo comienza cuando ya se ha importado su primera semana, también si la añades más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una revisión o una sincronización, si un servicio le pide que vaya más despacio o si tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha importado el historial de un buzón, tu Machine vuelve a leer una vez el correo que conserva para buscar detalles de reservas y entradas. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). Va igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada más.

## Después de un tiempo sin conexión

Si no se pudo leer una conexión durante más de una semana, por ejemplo, porque el ordenador estuvo apagado durante las vacaciones, primero se importa la última semana. Después, tu Machine retrocede hasta donde se quedó, hasta un máximo de 90 días, poco a poco. Lo que tenga menos de un mes aún puede convertirse en una tarea; los mensajes más antiguos se conservan como historial.

## Notas de tus propios mensajes

Cuando ya se han importado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez el correo que escribiste y conserva información sobre cómo trabajas: tus tarifas y condiciones, cómo te gusta que se hagan las cosas y de qué te encargas.

Estamos probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, además de lo que escribes cuando llega, aproximadamente una vez al día. `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) activa esta función.

Las notas aparecen en **Aprendizaje**, en **Lo que he aprendido**, cada una con el lugar y la fecha en que la escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Si quitas una, no volverá a aparecer, aunque vuelvas a decir lo mismo.

- Solo cuenta lo que escribiste tú. Lo que te pidió otra persona no refleja cómo trabajas, y tampoco cuentan las reacciones, las citas ni los mensajes reenviados.
- Solo se conserva lo que perdura. Se guarda «Nunca cojo llamadas antes de las 10», pero no «mándalo mañana».
- Lo que le dijiste a un cliente se queda con ese cliente. Solo lo que les dijiste a tus propios compañeros, y a nadie más, se aplica a todo el mundo.
- Lo que dices de ti, de tu producto o de tu hogar se conserva como información tuya, en Lo que he aprendido, nunca en la página de la persona a quien se lo dijiste. En la página de esa persona solo aparece lo que trata sobre ella, como su precio o su pedido, si la mencionaste por su nombre.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni ningún otro servicio.
- Lo que le dijiste a un cliente se queda con ese cliente, en su página del Graph. Solo se aplica a todo el mundo si se lo dijiste únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todo el mundo. Varias personas de un mismo cliente siguen contando como un solo cliente. Un acuerdo para un cliente sigue siendo suyo aunque se lo hayas contado a un compañero. De los demás chats de grupo, solo se conserva lo que trata sobre una persona, como quién hace una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el nuevo y lo que sustituye deja de aparecer en Lo que he aprendido. Puedes **Deshacer** el cambio en **Cambios**. Un mensaje antiguo que llegue más tarde nunca sustituye a uno más reciente.
- Cada conexión se procesa por separado, en cualquier idioma que escribas.
- Si escribes dos veces la misma regla con otras palabras, desde dos perspectivas o por partes, como un objetivo y su meta, solo se conserva una vez.
- Si una nota solo dijera «él» o «ella», se identifica a la persona a partir de tu mensaje o se omite la nota.
- Se clasifica como Trabajo o Personal según el motivo. Reservar una tarde para tu coro es algo Personal, aunque se lo hayas dicho a un cliente. Las notas personales no aparecen en el trabajo.
- Nunca se conserva información privada: salud, vida amorosa, religión, política, sueldo, ahorros o deudas, contraseñas y códigos, ni nada que se haya dicho en confianza. Si ya se había conservado alguna de estas cosas, se elimina una vez. **Cambios** indica cuántas, y puedes **Deshacer** la eliminación.
- Nunca crea una tarea, una promesa ni una respuesta. Lo que ya terminó, queda atrás.

Se ejecuta en segundo plano después de la primera revisión, espera mientras se prepara una revisión o una tarea, respeta los límites de tu plan como los demás procesos en segundo plano y usa como máximo 9 turnos pequeños por pasada. `history_notes: false` en el archivo de ajustes la desactiva.

## Hasta dónde llega

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, luego **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un período más largo, continúa desde donde se quedó; si eliges uno más corto, conserva lo que ya se importó. En tu propio ordenador, `history_days` en el archivo de ajustes establece el período para todas las conexiones (0 lo desactiva o `"all"`). Telegram y otras fuentes no importan historial antiguo.

**Todo** llega hasta donde permita la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya importado el primer año o los dos primeros años de cada una de las demás conexiones. Un buzón con 100.000 correos tarda aproximadamente un día y medio y ocupa entre 0,3 y 1,5 GB en disco.

Los mensajes de LinkedIn y X se remontan 90 días y se leen muy despacio: unas pocas consultas pequeñas por hora, solo durante el día, y ninguna durante un día si el sitio pone límites, para mantener tu cuenta segura (`social_history_days`; 0 lo desactiva).
