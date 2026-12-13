---
title: Historial
area: connections
summary: Por defecto, un año de correos, reuniones, chats y páginas de Notion anteriores, o todo el historial. Búscalo, léelo y conoce mejor a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: cfea7be482398132
---
## Qué conserva

Tu Machine importa alrededor de un año de correos, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde llegar», más abajo). Puedes encontrarlos en las búsquedas, también por significado. Los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones pasadas.

Cada conexión en **Conexiones** indica hasta dónde llega, por ejemplo, **Historial: desde** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) tiene en cuenta esta información: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y las propias personas y organizaciones. También aparece en la cronología de cada persona u organización, para que siempre tengas a mano el último contacto. Las respuestas de tu Fleet a «quién conoce a alguien» usan esta información de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que se aplican a los correos nuevos.

Tiene en cuenta aproximadamente los últimos 13 meses. El historial anterior está disponible para buscar y leer.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca cuenta como algo nuevo, nunca inicia una revisión ni añade información a un proyecto. El historial personal sigue siendo personal, como el correo personal.

Aparte de la búsqueda por significado, tu modelo de IA solo lo lee en cuatro casos:

- cuando una búsqueda encuentra algo, por ejemplo, para responder a una pregunta que haces o para trabajar en una tarea
- en correos con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- en la [preparación de reuniones](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te reúnes
- en los mensajes que escribes, por correo o en chats, para aprender cómo trabajas (consulta «Notas de tus propios mensajes», más abajo)

## Cuándo se ejecuta

Empieza después de la primera revisión de tus mensajes y, para cada conexión, solo cuando ya se ha importado su primera semana. También se aplica a las conexiones que añadas más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una revisión o una sincronización, cuando un servicio le pide que reduzca el ritmo o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha importado el historial de un buzón, tu Machine vuelve a leer los correos que conserva para buscar datos de reservas y billetes. Así, también aparecen las reservas antiguas en [viajes y eventos](calendar.md#trips-and-events). Lo hace igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada más.

## Notas de tus propios mensajes

Cuando ya se han importado el historial y los mensajes nuevos de un buzón de Gmail, tu Machine lee una vez los correos que has escrito y guarda cómo trabajas: tus tarifas y condiciones, cómo te gusta que se hagan las cosas y de qué te ocupas.

Estamos probando la lectura de Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X y otros correos, así como de lo que escribes a medida que llega, aproximadamente una vez al día. Para activarla, usa `history_notes_channels` en la [guía de configuración](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Aparecen en **Aprendizaje**, en **Lo que he aprendido**, junto con dónde y cuándo lo escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Si quitas una nota, no vuelve a aparecer, aunque repitas lo mismo.

- Solo cuenta lo que escribes tú. Lo que otra persona te pide no refleja cómo trabajas. Tampoco cuentan las reacciones, las citas ni los mensajes reenviados.
- Solo se conserva lo que perdura: «Nunca cojo llamadas antes de las 10» se guarda; «envíalo mañana», no.
- Lo que le cuentas a un cliente se queda con ese cliente. Lo que le cuentas solo a tus propios compañeros, y a nadie más, se aplica a todo el mundo.
- Lee lo que tu Machine ya tiene. No solicita nada a Slack, WhatsApp ni a ningún otro servicio.
- Lo que le cuentas a un cliente se queda en su página de Graph. Solo se aplica a todo el mundo si se lo cuentas únicamente a tus propios compañeros, por correo o en un mensaje directo. Los chats de grupo y los canales de Slack nunca establecen una regla para todo el mundo. Si hay varias personas en un mismo cliente, sigue siendo un solo cliente. Una operación de un cliente sigue siendo suya aunque se la cuentes a un compañero. En otros chats de grupo, solo se conserva lo que se refiere a una persona, por ejemplo, quién hace una tarea.
- Si un mensaje tuyo más reciente cambia algo, prevalece el nuevo y lo sustituido deja de aparecer en lo que he aprendido. Puedes **Deshacer** el cambio en **Cambios**. Un mensaje antiguo que llegue más tarde nunca sustituye a uno más reciente.
- Cada conexión se procesa por separado, en todos los idiomas en los que escribas.
- Si escribes dos veces la misma regla con otras palabras, desde dos perspectivas o por partes (un objetivo y su meta), solo se guarda una vez.
- Si una nota solo dice «él» o «ella», se identifica a quién se refiere a partir de tu mensaje o se descarta.
- Se determina si algo es laboral o personal según el motivo: reservar una tarde para tu coro es algo personal, aunque se lo hayas dicho a un cliente. Las notas personales no se incluyen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya ha terminado, queda atrás.

Se ejecuta en segundo plano después de la primera revisión, espera mientras se realiza una revisión o se prepara una tarea, respeta los límites de tu plan como el resto del trabajo en segundo plano y usa como máximo 8 turnos pequeños por pasada. `history_notes: false` en el archivo de ajustes la desactiva.

## Hasta dónde llegar

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, toca **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo más largo, la importación continúa desde donde se quedó. Si eliges uno más corto, se conserva lo que ya se ha importado. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no importan historial anterior.

**Todo** llega hasta donde permita la fuente, al mismo ritmo lento, después de los mensajes nuevos y del primer año o dos de las demás conexiones. Un buzón con 100,000 correos tarda alrededor de un día y medio y ocupa entre 0.3 y 1.5 GB en el disco.

Los mensajes de LinkedIn y X se remontan a 90 días y se leen muy despacio: unas pocas consultas pequeñas por hora, solo durante el día. Si el sitio pone límites, se deja de consultar durante un día para mantener tu cuenta a salvo (`social_history_days`; 0 lo desactiva).
