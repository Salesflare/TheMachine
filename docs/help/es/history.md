---
title: Historial
area: connections
summary: Por defecto, un año de correos, reuniones, chats y páginas de Notion anteriores, o todo el historial si lo eliges, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: c246491e3006d55d
---
## Qué incluye

Tu Machine incorpora aproximadamente un año de correos, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde retroceder», más abajo). Puedes encontrarlos con la búsqueda, también por significado. Los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones anteriores.

Cada conexión en **Conexiones** indica hasta dónde llega, por ejemplo, **Historial: hasta** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y quiénes son las personas y organizaciones. También aparece en la cronología de cada persona u organización, así siempre está ahí el último contacto. Las respuestas de tu Fleet a «quién conoce a alguien» usan el historial de las cuentas de trabajo y siguen las mismas [reglas para compartir](sharing-rules.md) que los correos nuevos.

Tiene en cuenta aproximadamente los últimos 13 meses. Puedes buscar y leer el historial anterior.

## Qué nunca hace

El historial, por sí solo, nunca crea una tarea ni una promesa, nunca se considera nuevo, nunca inicia una comprobación ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Los correos de más de un mes que aparecen por primera vez ahora también cuentan como historial, por ejemplo, mensajes antiguos que archives o muevas a otra carpeta. Las tareas creadas a partir de esos correos antes de este cambio, que no hayas tocado, se cierran una sola vez como No hace falta. Durante un día puedes usar **Deshacer**.

Además de la búsqueda por significado, tu modelo de IA lo lee en estos casos:

- en los resultados de búsqueda, por ejemplo, para responder a una pregunta que hagas o para trabajar en una tarea
- en correos con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- en la [preparación de reuniones](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te reúnes
- en los mensajes que escribiste, para aprender cómo trabajas, incluidas las decisiones duraderas, sus motivos, las alternativas y las suposiciones que mencionaste
- si añades **¿Qué cambió?** en [Rutinas](routines.md), en los correos antiguos que coincidan con los nuevos de la misma cuenta

## Cuándo se ejecuta

Empieza después de revisar tus mensajes por primera vez. Para cada conexión, solo empieza cuando ya haya pasado su primera semana, también si la añades más tarde. Se ejecuta poco a poco en segundo plano y se pausa mientras se ejecuta una comprobación o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha incorporado el historial de una cuenta, tu Machine vuelve a leer una vez los correos que conserva para buscar datos de reservas y entradas. Así, las reservas anteriores también aparecen en [viajes y eventos](calendar.md#trips-and-events). Se ejecuta igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada más.

## Notas de tus propios mensajes

Cuando ya se han incorporado el historial y los mensajes nuevos de una cuenta de Gmail, tu Machine lee una vez los correos que escribiste y guarda cómo trabajas: tus tarifas y condiciones, cómo te gusta hacer las cosas y de qué te encargas.

Estamos probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, además de lo que escribas a medida que llega, aproximadamente una vez al día. Para activarla, usa `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Las notas aparecen en **Aprendizaje**, **Lo que he aprendido**, cada una con el lugar y la fecha en que escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Las notas eliminadas no vuelven a aparecer, aunque repitas lo que dijiste.

- Solo cuentan tus propias palabras. Lo que te pidió otra persona no refleja cómo trabajas, y tampoco una reacción, una cita o un mensaje reenviado.
- Solo se guarda lo que perdura: se guarda «Nunca atiendo llamadas antes de las 10», pero no «mándalo mañana».
- Lo que le dijiste a un cliente se queda con ese cliente. Solo lo que les dijiste a tus propios compañeros, y a nadie más, se aplica a todos.
- Lo que dices sobre ti, tu producto o tu hogar se guarda como información tuya, en «Lo que he aprendido», nunca bajo la persona a quien se lo dijiste. En la página de esa persona solo aparece lo que trata sobre ella, como su precio o su pedido, si la mencionaste por su nombre.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni a ningún otro servicio.
- Lo que le dijiste a un cliente se queda con ese cliente, en su página de Graph. Solo se aplica a todos cuando se lo dijiste únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todos. Varias personas de un mismo cliente siguen siendo un solo cliente. Un acuerdo para un cliente se queda con ese cliente, aunque se lo hayas contado a un compañero. De los demás chats de grupo, solo se guarda lo que trata sobre una persona, como quién se encarga de una tarea.
- Si un mensaje más reciente tuyo cambia algo, prevalece el más reciente y lo que sustituye deja de aparecer en «Lo que he aprendido». Puedes usar **Deshacer** en **Cambios**. Un mensaje antiguo que llegue más tarde nunca sustituye a uno más reciente.
- Cada conexión se procesa por separado, en cualquiera de los idiomas en los que escribas.
- Si escribiste dos veces la misma regla con otras palabras o desde distintos puntos de vista, o por partes (un objetivo y su meta), solo se guarda una vez.
- Si una nota solo dijera «él» o «ella», identifica a la persona a partir de tu mensaje o no se incluye.
- Se determina si algo es de trabajo o personal según el motivo: reservar una tarde para tu coro es algo personal, aunque se lo hayas dicho a un cliente. Las notas personales no aparecen en el trabajo.
- Nunca crea una tarea, una promesa ni una respuesta. Lo que ya terminó, queda atrás.

Se ejecuta en segundo plano después de la primera revisión. Espera mientras se ejecuta una comprobación o se prepara una tarea, respeta los límites de tu plan como el resto de tareas en segundo plano y usa como máximo 8 turnos pequeños por pasada. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde retroceder

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, toca **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un período más largo, continúa desde donde se quedó. Si eliges uno más corto, conserva lo que ya se incorporó. En tu propio ordenador, `history_days` en el archivo de ajustes lo configura para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no incorporan el historial anterior.

**Todo** llega tan atrás como lo permita la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya incorporado el primer año o los dos primeros años de las demás conexiones. Una cuenta con 100,000 correos tarda aproximadamente un día y medio y ocupa entre 0.3 y 1.5 GB en el disco.

Los mensajes de LinkedIn y X se remontan a 90 días y se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día y, si el sitio pone límites, ninguna durante un día, para mantener tu cuenta segura (`social_history_days`, 0 lo desactiva).
