---
title: Historial
area: connections
summary: Un año de correos, reuniones y mensajes antiguos de WhatsApp, Slack y Teams de forma predeterminada, o todo el historial, para buscar, leer y conocer a tu gente. Nunca crea tareas.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 5629d9da33b3629c
---
## Qué conserva

Tu Machine incorpora alrededor de un año de correos, reuniones y mensajes antiguos de WhatsApp, Slack y Teams, o más si lo eliges (consulta «Hasta dónde», más abajo). Puedes encontrarlos con la búsqueda, también por significado; aparecen en los hilos, y el [Calendario](calendar.md) muestra las reuniones pasadas.

En **Conexiones** puedes ver hasta dónde llega cada conexión, por ejemplo, **Historial: desde** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién, y las propias personas y organizaciones. También aparece en la cronología de cada persona u organización, para que siempre puedas ver el último contacto. Las respuestas de tu Fleet a «quién conoce a quién» usan los datos de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que se aplican a los correos nuevos.

Tiene en cuenta aproximadamente los últimos 13 meses. El historial anterior está disponible para buscar y leer.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca cuenta como algo nuevo, nunca inicia una comprobación ni se añade a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Además de la búsqueda por significado, tu modelo de IA solo lo lee en estos cuatro casos:

- Lo que encuentra una búsqueda, por ejemplo, al buscar una respuesta a una pregunta o una tarea en curso
- Correos con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- Una [preparación para tus reuniones](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos con las personas con las que te reúnes
- Una sola vez por buzón, los correos que escribiste tú, para aprender cómo trabajas (consulta «Notas de tus correos antiguos», más abajo)

## Cuándo se ejecuta

Empieza después de la primera revisión de tus mensajes. En cada conexión, espera a que pase su primera semana, también si la añades más adelante. Se ejecuta lentamente en segundo plano y se pausa mientras se ejecuta una comprobación o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine tiene poco espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando termina de incorporar el historial de un buzón, tu Machine vuelve a leer los correos que conserva para buscar datos de reservas y billetes, así las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). Va igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tus correos antiguos

Cuando tu Machine ha incorporado el historial y los correos nuevos de un buzón, lee una vez los correos que escribiste tú y guarda cómo trabajas: tus tarifas y condiciones, cómo te gusta que se hagan las cosas y de qué te encargas. Aparecen en **Aprendizaje**, en **Lo que he aprendido**, junto con el día en que escribiste cada nota y tus propias palabras. Puedes **Editar** o **Quitar** cualquiera; si quitas una, no volverá a aparecer.

- Solo cuentan tus propias palabras. Lo que te pidió otra persona no indica cómo trabajas.
- Algo que le dijiste a un cliente se queda en la página de su Graph, a menos que lo que escribiste indique que así trabajas con todo el mundo o que solo se lo dijeras a tus propios compañeros. Varias personas de un mismo cliente siguen contando como un solo cliente. Un acuerdo para un cliente también sigue siendo suyo aunque se lo contaras a un compañero.
- Si un correo tuyo más reciente cambia algo, prevalece el más reciente.
- Cada buzón se analiza por separado, en todos los idiomas en que escribas.
- Una regla que hayas escrito dos veces, con otras palabras o desde dos perspectivas, o en varias partes (un objetivo y su meta), se guarda una sola vez.
- Si una nota solo dijera «él» o «ella», se identifica a la persona a partir de tu mensaje o se omite.
- Se clasifica como trabajo o personal según el motivo: reservar una tarde para tu coro es algo personal, aunque se lo hayas dicho a un cliente. Las notas personales no aparecen en el trabajo.
- Nunca crea tareas, promesas ni respuestas. Lo que ya pasó, ya pasó.

Se ejecuta en segundo plano después de la primera revisión, respeta los límites de tu plan igual que otras tareas en segundo plano y usa como máximo 8 turnos pequeños por buzón. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde

Alrededor de un año. Para cambiarlo en una conexión, abre su tarjeta en **Conexiones**, luego **Detalles**, y elige **Historial**: **Desactivado**, **1 año**, **2 años** o **Todo**. Si eliges un periodo mayor, continúa desde donde se quedó; si eliges uno menor, conserva lo que ya se incorporó. En tu propio ordenador, `history_days` en el archivo de ajustes establece el periodo para todas las conexiones (0 lo desactiva, o `"all"`). Telegram y otras fuentes no incorporan el historial antiguo.

**Todo** llega hasta donde permita la fuente, al mismo ritmo lento, después de los mensajes nuevos y de que se incorpore el primer año o los dos primeros años de las demás conexiones. Un buzón con 100,000 correos tarda alrededor de un día y medio y ocupa entre 0.3 y 1.5 GB en disco.

Los mensajes de LinkedIn y X se remontan 90 días y se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día. Si el sitio pone trabas, no se hacen lecturas durante un día para mantener tu cuenta segura (`social_history_days`, 0 lo desactiva).
