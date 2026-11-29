---
title: Historial
area: connections
summary: Casi un año de correos, reuniones y mensajes antiguos de WhatsApp, Slack y Teams, para buscar, leer y conocer a tu gente. Nunca se convierte en una tarea.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails
translated: d3a8872155938421
---
## Qué conserva

Tu Machine incorpora casi un año de correos, reuniones y mensajes antiguos de WhatsApp, Slack y Teams. Puedes encontrarlos con búsquedas, también por significado; los hilos los muestran y el [Calendario](calendar.md) muestra las reuniones pasadas.

Cada conexión de **Conexiones** indica hasta dónde llega, por ejemplo, **Historial: desde** noviembre de 2025.

## Qué añade a tu Graph

Tu [Graph](graph.md) lo tiene en cuenta: lo cerca que estás de otras personas, cuándo hablaste con ellas por última vez, quién conoce a quién y las propias personas y organizaciones. También aparece en la cronología de cada persona u organización, así que siempre está ahí el último contacto. Las respuestas de tu Fleet a «quién conoce a alguien» usan estos datos de las cuentas de trabajo, con las mismas [reglas para compartir](sharing-rules.md) que los correos nuevos.

## Qué nunca hace

Nunca crea tareas ni promesas, nunca cuenta como contenido nuevo, nunca inicia una comprobación ni añade nada a un proyecto. El historial personal sigue siendo personal, igual que el correo personal.

Aparte de las búsquedas por significado, tu modelo de IA solo lo lee en cuatro casos:

- cuando una búsqueda encuentra algo, por ejemplo, para responder a una pregunta o para trabajar en una tarea
- correos con datos de reservas, para [viajes y eventos](calendar.md#trips-and-events)
- para preparar una [reunión](calendar.md#ready-for-your-meetings): notas de reuniones anteriores y algunos mensajes antiguos de las personas con las que te reúnes
- una vez por buzón, los correos que hayas escrito tú, para aprender cómo trabajas (consulta «Notas de tus correos antiguos» más abajo)

## Cuándo se ejecuta

Empieza después del primer análisis de tus mensajes. En cada conexión, espera a que haya pasado su primera semana; esto también se aplica a las que añadas más adelante. Se ejecuta despacio en segundo plano y se pausa mientras se ejecuta una comprobación o una sincronización, cuando un servicio le pide que vaya más despacio o cuando tu Machine se queda sin espacio. Los mensajes nuevos siempre tienen prioridad.

Cuando ya se ha incorporado el historial de un buzón, tu Machine vuelve a leer los correos que conserva para buscar datos de reservas y entradas. Así, las reservas antiguas también aparecen en [viajes y eventos](calendar.md#trips-and-events). Lo hace igual de despacio y se pausa por los mismos motivos.

Usa los permisos que ya tiene cada conexión. No tienes que aprobar nada nuevo.

## Notas de tus correos antiguos

Cuando ya se han incorporado el historial y los correos nuevos de un buzón, tu Machine lee una vez los correos que hayas escrito tú y guarda información sobre cómo trabajas: tus tarifas y condiciones, cómo te gusta que se hagan las cosas y de qué te encargas. Aparece en **Aprendizaje**, en **Lo que he aprendido**, junto con el día en que lo escribiste y tus propias palabras. Puedes **Editar** o **Quitar** cualquier nota. Las que quites no volverán a aparecer.

- Solo cuentan tus propias palabras. Lo que te haya pedido otra persona no indica cómo trabajas.
- Algo que le hayas dicho a un cliente se queda en su página de Graph, a menos que lo que escribiste indique que así trabajas con todo el mundo o que solo se lo dijeras a tus compañeros. Varias personas de un mismo cliente siguen contando como un solo cliente. Un acuerdo para un cliente sigue siendo suyo, aunque se lo hayas contado a un compañero.
- Si un correo tuyo más reciente cambia algo, prevalece el más reciente.
- Cada buzón se analiza por separado, en cualquier idioma en el que escribas.
- Si una regla aparece dos veces, con otras palabras o desde dos perspectivas, o dividida en partes (un objetivo y su meta), se guarda una sola vez.
- Si una nota solo dijera «él» o «ella», se indica quién es según tu mensaje o se omite.
- Se clasifica como Trabajo o Personal según el motivo. Reservarte una tarde para el coro es Personal, aunque se lo hayas dicho a un cliente. Las notas personales no aparecen en el trabajo.
- Nunca crea tareas ni promesas, ni responde a nadie. Lo que ya terminó, terminó.

Se ejecuta en segundo plano después del primer análisis y respeta los límites de tu plan, como otros procesos en segundo plano. Usa como máximo 8 turnos pequeños por buzón. `history_notes: false` en el archivo de ajustes lo desactiva.

## Hasta dónde llega

Casi un año. En tu propio ordenador, `history_days` en el archivo de ajustes cambia este periodo: 0 lo desactiva y el máximo es 730 días. Telegram y las demás fuentes no incorporan historial antiguo.

Los mensajes de LinkedIn y X abarcan los últimos 90 días. Se leen muy despacio: unas pocas lecturas pequeñas por hora, solo durante el día y, si el sitio pone trabas, no se lee nada durante un día para proteger tu cuenta (`social_history_days`, 0 lo desactiva).
