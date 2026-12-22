---
title: Historial
area: connections
summary: Por defecto, conserva un año de correos, reuniones, chats y páginas de Notion anteriores, o todo el historial si lo eliges, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 0c5e663896b16554
---
## Qué conserva

Tu Machine incorpora aproximadamente un año de correos, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde», más abajo). Puedes encontrarlos con la búsqueda, también por significado. Los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones pasadas.

Cada conexión de **Conexiones** indica hasta dónde llega, por ejemplo, **Historial: desde** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: lo cerca que estás de cada persona, cuándo hablaste con ella por última vez, quién conoce a quién y quiénes son las personas y organizaciones. También aparece en la cronología de cada persona u organización, para que siempre conste el último contacto. Las respuestas de «quién conoce a quién» de tu Fleet usan estos datos de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que el correo nuevo.

Tiene en cuenta aproximadamente los últimos 13 meses. El historial anterior está disponible para buscar y leer.

## Qué nunca hace

El historial por sí solo nunca crea una tarea ni una promesa, nunca cuenta como algo nuevo, nunca inicia una revisión ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Los mensajes de más de un mes que aparecen por primera vez ahora también cuentan como historial. Por ejemplo, correos antiguos que archivas o mueves a otra carpeta. Las tareas creadas anteriormente a partir de esos correos que no hayas tocado se cierran una vez como «No hace falta», y puedes deshacerlo durante un día.

Además de la búsqueda por significado, tu modelo de IA lo lee en estos casos:

- Para mostrar lo que encuentra una búsqueda, por ejemplo, al responder a una pregunta que haces o mientras se trabaja en una tarea
- Correos con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- Una [preparación para tus reuniones](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te reúnes
- Los mensajes que escribiste tú, para aprender cómo trabajas, incluidas las decisiones que se mantienen, sus motivos, las alternativas y las suposiciones que mencionaste
- Si añades **¿Qué cambió?** en [Rutinas](routines.md), los correos y mensajes de chat antiguos que coinciden con los nuevos en el mismo ámbito, Trabajo o Personal

## Cuándo se ejecuta

Empieza después de revisar tus mensajes por primera vez. Para cada conexión, comienza cuando ya lleva una semana conectada, también si la añades más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una revisión o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha incorporado el historial de un buzón, tu Machine vuelve a leer una vez los correos que conserva para buscar datos de reservas y entradas. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). El proceso avanza igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Después de una pausa

Si no se pudo leer una conexión durante más de una semana, por ejemplo, porque el ordenador estuvo apagado durante las vacaciones, primero se incorpora la última semana. Después, tu Machine vuelve hasta donde se quedó, hasta un máximo de 90 días, poco a poco. Los mensajes de menos de un mes todavía pueden convertirse en tareas; los más antiguos se conservan como historial.

## Notas de tus propios mensajes

Cuando ya se han incorporado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez los correos que escribiste tú y conserva información sobre cómo trabajas: tus tarifas y condiciones, cómo te gusta que se hagan las cosas y de qué te encargas.

Estamos probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, además de lo que escribes a medida que llega, aproximadamente una vez al día. `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la activa.

Las notas aparecen en **Aprendizaje**, **Lo que he aprendido**, cada una con el lugar y la fecha en que la escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Una nota eliminada no vuelve a aparecer, aunque repitas lo que decía.

- Solo cuenta lo que escribiste tú. Lo que te pidió otra persona no indica cómo trabajas, y tampoco cuentan las reacciones, las citas ni los mensajes reenviados.
- Solo conserva lo que perdura: guarda «Nunca atiendo llamadas antes de las 10», pero no «envíalo mañana».
- Lo que le dijiste a un cliente se queda con ese cliente. Solo lo que dijiste a tus propios compañeros y a nadie más se aplica a todo el mundo.
- Lo que dices sobre ti, tu producto o tu Hogar se conserva como información tuya, en lo que he aprendido, nunca en la página de la persona a la que se lo dijiste. En la página de esa persona solo aparece lo que trata sobre ella, como su precio o su pedido, y que se haya dicho mencionándola por su nombre.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni ningún otro servicio.
- Lo que le dijiste a un cliente se queda con ese cliente, en su página de Graph. Solo se aplica a todo el mundo cuando se lo dijiste únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca crean una regla para todo el mundo. Varias personas de un mismo cliente siguen contando como un solo cliente. Un acuerdo para un cliente sigue siendo suyo, aunque se lo hayas contado a un compañero. De otros chats de grupo solo se conserva lo que trata sobre una persona, como quién hace una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el más reciente y lo que reemplaza se quita de lo que he aprendido. Puedes usar **Deshacer** en **Cambios**. Un mensaje antiguo que llega más tarde nunca reemplaza algo más reciente.
- Cada conexión se procesa por separado, en cualquiera de los idiomas en que escribas.
- Si escribiste dos veces la misma regla con otras palabras, desde dos perspectivas o por partes, como un objetivo y su meta, solo se conserva una vez.
- Si una nota solo dijera «él» o «ella», se identifica a la persona a partir de tu mensaje o se omite.
- Se clasifica como Trabajo o Personal según el motivo. Reservar una tarde para tu coro es algo Personal, aunque se lo hayas dicho a un cliente. Las notas personales no aparecen en el trabajo.
- Nunca crea una tarea, una promesa ni una respuesta. Lo que ya pasó, ya pasó.

Se ejecuta en segundo plano después de la primera revisión, espera mientras se prepara una revisión o una tarea y respeta los límites de tu plan, como otros procesos en segundo plano. Usa como máximo 8 turnos pequeños por ejecución. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, pulsa **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si amplías el periodo, continúa desde donde se quedó; si lo acortas, conserva lo que ya se incorporó. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no incorporan historial antiguo.

**Todo** llega hasta donde permita la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya incorporado el primer año o los dos primeros años de cada una de las demás conexiones. Un buzón con 100,000 correos tarda aproximadamente un día y medio y ocupa entre 0.3 y 1.5 GB en el disco.

Los mensajes de LinkedIn y X se remontan 90 días y se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día, y ninguna durante un día si el sitio pone límites. Así tu cuenta se mantiene segura (`social_history_days`, 0 lo desactiva).
