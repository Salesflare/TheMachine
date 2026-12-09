---
title: Historial
area: connections
summary: Un año de correo, reuniones, chats y páginas de Notion anteriores, por defecto, o todo el historial, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 87395620bfa90c43
---
## Qué conserva

Tu Machine incorpora aproximadamente un año de correo anterior, reuniones, páginas de [Notion](notion.md) y mensajes de WhatsApp, Slack y Teams, o más si así lo eliges (consulta «Hasta dónde», más abajo). Puedes encontrarlos con una búsqueda, también por significado; los hilos los muestran y el [Calendario](calendar.md) incluye las reuniones pasadas.

En **Conexiones** puedes ver hasta dónde llega cada conexión, por ejemplo, **Historial: hasta** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y quiénes son esas personas y organizaciones. También aparece en la cronología de cada persona u organización, para que siempre puedas ver el último contacto. Las respuestas de tu Fleet a «quién conoce a alguien» usan estos datos de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que el correo nuevo.

Tiene en cuenta aproximadamente los últimos 13 meses. Puedes buscar y leer el historial anterior.

## Lo que nunca hace

Nunca crea tareas ni promesas, nunca cuenta como algo nuevo, nunca inicia una comprobación ni añade nada a un proyecto. El historial personal sigue siendo personal, como el correo personal.

Aparte de las búsquedas por significado, tu modelo de IA solo lo lee en estos cuatro casos:

- lo que encuentra una búsqueda, por ejemplo, para responder a una pregunta tuya o al trabajar en una tarea
- correo con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- una [preparación para reuniones](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos con las personas con las que te reúnes
- una vez por buzón, el correo que hayas escrito tú, para aprender cómo trabajas (consulta «Notas de tu correo anterior», más abajo)

## Cuándo se ejecuta

Empieza después de la primera revisión de tus mensajes. En cada conexión, empieza cuando ya se ha incorporado la primera semana, también si la añades más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una comprobación o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine se queda sin espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha incorporado el historial de un buzón, tu Machine vuelve a leer el correo que conserva para buscar datos de reservas y billetes. Así, las reservas anteriores también aparecen en [viajes y eventos](calendar.md#trips-and-events). El proceso va igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tu correo anterior

Cuando ya se han incorporado el historial y el correo nuevo de un buzón, tu Machine lee una vez el correo que hayas escrito tú y guarda cómo trabajas: tus tarifas y condiciones, cómo prefieres que se hagan las cosas y de qué te encargas. Las notas aparecen en **Aprendizaje**, en **Lo que he aprendido**, junto con el día en que las escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera. Las notas que quites no vuelven a aparecer.

- Solo cuenta lo que hayas escrito tú. Lo que te haya pedido otra persona no indica cómo trabajas.
- Si le dijiste algo a un cliente, la nota se queda en su página de Graph, salvo que lo que escribiste muestre que así trabajas con todo el mundo o que solo se lo hayas dicho a tus propios compañeros. Aunque haya varias personas en una empresa, sigue siendo un solo cliente. Un acuerdo para un cliente sigue siendo suyo aunque se lo hayas contado a un compañero.
- Si un correo tuyo más reciente cambia algo, prevalece el más reciente.
- Se procesa cada buzón por separado, en cualquiera de los idiomas en los que escribas.
- Una misma regla que hayas escrito dos veces, con otras palabras o desde dos perspectivas, o por partes (un objetivo y su meta), se guarda una sola vez.
- Si una nota solo dijera «él» o «ella», identifica a quién se refiere a partir de tu mensaje o se omite.
- Se clasifica como Trabajo o Personal según el motivo: si reservas una tarde para tu coro, es Personal, aunque se lo hayas dicho a un cliente. Las notas personales no se incluyen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya terminó, queda atrás.

Se ejecuta en segundo plano después de la primera revisión, respeta los límites de tu plan como el resto de las tareas en segundo plano y usa como máximo 8 turnos breves por buzón. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde

Aproximadamente un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, entra en **Detalles** y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un período más largo, continúa desde donde se quedó; si eliges uno más corto, conserva lo que ya se incorporó. En tu propio ordenador, `history_days` en el archivo de ajustes establece el período para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no incorporan el historial anterior.

**Todo** llega hasta donde permite la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se haya incorporado el primer año o los dos primeros años de cada una de las demás conexiones. Un buzón con 100,000 correos tarda aproximadamente un día y medio y ocupa entre 0.3 y 1.5 GB en el disco.

Los mensajes de LinkedIn y X se remontan a 90 días y se leen muy despacio: unas pocas consultas pequeñas por hora, solo durante el día y, si el sitio pone límites, se deja de consultar durante un día para proteger tu cuenta (`social_history_days`, 0 lo desactiva).
