---
title: Notificaciones
area: settings
summary: Qué te llega, dónde y cuándo: solo te avisamos de lo que no puede esperar; lo demás va en un único resumen matutino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 265fe75dbec57f0d
---
¿Quieres recibir menos notificaciones o cambiar cuáles recibes? En **Ajustes**, **Notificaciones**, elige dónde quieres recibir cada tipo:

- **Tareas nuevas**: solo lo que no puede esperar, como algo que vence hoy o es urgente.
- **Resultados y preguntas**: una respuesta lista para enviar, una tarea que necesita que inicies sesión o una pregunta del Fleet.
- **Recordatorios**: tareas pospuestas y respuestas que estás esperando cuando vuelvan a estar listas.
- **Resumen matutino**: un resumen breve de tu día. Más abajo encontrarás más información.
- **Resumen de la tarde**: lo que has hecho hoy y lo que queda pendiente para mañana. Más abajo encontrarás más información.

Cada tipo tiene un interruptor para **Teléfono** (la app del móvil o las notificaciones en el navegador del móvil), **Ordenador** (la app para ordenador o las notificaciones en el navegador del ordenador), **Telegram**, cuando esté configurado, y **Correo**, en una Machine alojada o conectada a The Machine Network. Todo está activado, excepto los resúmenes en Telegram. Los ajustes de Teléfono y Ordenador se corresponden con el interruptor **Push** que tenías antes.

Las columnas sin dispositivos muestran **Ninguno todavía** y sus interruptores no se activan hasta que algún dispositivo tenga las notificaciones activadas. Debajo de la tabla, cada dispositivo indica si es un móvil o un ordenador.

En la misma pestaña encontrarás tu **Horario laboral**: los días laborables, cuándo pueden enviarse notificaciones, cuándo vuelven las tareas pospuestas, las horas de los resúmenes y tu zona horaria. Consulta [Horario laboral](work-hours.md).

## Solo lo que no puede esperar

Recibirás una notificación push, un aviso de Telegram o un correo solo si ocurre algo de esto:

- una tarea vence hoy o está marcada como urgente;
- alguien está esperando una respuesta que ya está redactada y lista para enviar;
- una tarea necesita que inicies sesión;
- una tarea pospuesta vuelve cuando tú elegiste.

Todo lo demás aparece sin avisos en el panel (y en silencio en Telegram) y espera al resumen matutino. En un día libre, solo avisan las tareas urgentes o que vencen hoy. Recibirás un máximo de 8 notificaciones push al día. Si pasan 3 días sin que abras el panel, solo recibirás el resumen matutino hasta que vuelvas.

## Cuándo te avisamos

Comprobamos si estás usando el panel, no solo si está abierto:

- Si lo estás usando (está en primer plano y has hecho clic, escrito o desplazado la página en los últimos 10 minutos), no recibirás avisos. Los mensajes de Telegram llegarán en silencio. Abrir o recargar el panel no cuenta.
- Si no estás (el panel está en segundo plano, cerrado o llevas 10 minutos sin actividad), recibirás una notificación push un minuto después de salir, salvo que vuelvas y la veas. Se enviará a tus móviles, ordenadores o ambos, según indique la fila de ese tipo.
- Si 15 minutos después no te ha llegado nada y no puede esperar, recibirás un correo. Como máximo, uno cada hora. Se omite lo que ya hayas visto o atendido, y cada tarea aparece una sola vez, tal como esté en ese momento. La mayoría de los días, el resumen matutino es el único correo.
- Consideramos que una notificación ha llegado si aparece en tu móvil o navegador, o si Telegram recibe el mensaje. No cuenta si el móvil está apagado, sin conexión o con las notificaciones desactivadas. Tampoco cuenta Telegram mientras usas el panel. Si solo aparece en un ordenador, lo urgente o que vence hoy también se envía por correo: puede que no estés delante.
- Si no tienes la app del móvil, las notificaciones del navegador ni Telegram, recibirás por correo todo lo anterior.
- Si no se puede contactar con Telegram, se envía la notificación push igualmente, una sola vez, y se vuelve a intentar enviar el mensaje por Telegram automáticamente.
- Si un compañero te asigna una tarea y tu Machine no tiene un móvil o Telegram donde avisarte, recibirás un correo con el título y un enlace 15 minutos después, si todavía no la has visto. Desactiva **Correo** en **Resultados y preguntas** para dejar de recibirlo.
- Si termina tu sesión de IA, recibirás un aviso durante el horario laboral en los canales que hayas elegido para **Resultados y preguntas**. La notificación push indica qué se pausa. Si tu Machine tiene una página de configuración o un enlace al panel, el correo incluirá el botón **Volver a iniciar sesión**. Si se conoce la fecha en que termina tu sesión de Claude, puedes recibir ese único correo hasta 3 días antes.
- Fuera de tu horario laboral, no recibirás avisos. La información aparecerá en el resumen matutino.
- Si se crea una tarea nueva de trabajo en un día libre, esperará hasta la hora del resumen del siguiente día laborable. La tarea indica cuándo te llegará, por ejemplo: Notificación lun, 2 nov · 08:30.

Los cambios de progreso y las ediciones nunca generan notificaciones. Si aparece un resultado nuevo en una tarea que todavía no has visto, se actualizará sin enviarte otra notificación. Si llegan varias a la vez, recibirás un solo aviso. El icono de la app muestra cuántas tareas necesitan tu atención.

## Botones de las notificaciones

Cada notificación tiene botones para el siguiente paso. En la app del móvil:

- Tarea nueva: **Hazlo**, **Posponer**, **Marcar como hecho**.
- Borrador listo: **Abrir borrador**, **Posponer**, **Marcar como hecho**.
- Resultado listo: **Abrir**, **Marcar como hecho**, **Posponer**.
- Necesita tu respuesta, está bloqueada o requiere que inicies sesión: **Responder**, **Abrir** o **Iniciar sesión**, y luego **Posponer** y **Marcar como hecho**.
- Recordatorio: **Marcar como hecho**, **Posponer**, **Abrir**.
- Resumen matutino: tócalo para abrirlo.

El navegador y Telegram muestran dos de ellos. En las preguntas del Fleet, se mantienen **Responder** y **Rechazar**.

No se envía, paga ni presenta nada desde una notificación. Los borradores siempre se abren primero para que los veas antes de enviarlos. **Abrir borrador** muestra la tarea en tu lista y el borrador completo. **Hazlo** solo inicia el trabajo en una tarea nueva.

En la app del móvil, **Posponer** y **Marcar como hecho** te piden que desbloquees el móvil primero. En un navegador, abren el panel, donde se realiza la acción y aparece la opción para deshacerla. Al posponer una tarea, volverá dentro de dos horas o mañana por la mañana si es un recordatorio.

Los correos incluyen enlaces para abrir las tareas y, si hay algo pendiente, para posponerlo. Solo abren el panel.

Al tocar una notificación, o **Abrir** en un correo o en Telegram, verás la tarea resaltada en tu lista, esté donde esté ahora: **Recién hecho**, **Hecho**, **Vuelve más tarde** u otra vista. Nunca se abre el chat. Si la página todavía no se ha actualizado, seguirá la tarea cuando lo haga.

## El resumen matutino

Llega los días laborables a la hora de **Resumen matutino**, salvo que no haya nada que contar. Si esa hora es anterior a **Lo pospuesto vuelve a las**, esperará hasta 5 minutos después, para incluir las tareas que vuelvan esa mañana. **Vista previa** te permite verlo sin enviarlo. De forma predeterminada, se envía como notificación push y por correo, y es breve para que puedas leerlo de un vistazo:

- un saludo con lo más importante del día, como «Buenos días, Sam: tienes 2 respuestas listas para enviar» o, si hay una sola tarea, «Buenos días, Sam: tienes algo listo para dar el visto bueno: Envía el formulario del pedido». Solo cuentan como listas las tareas con un borrador o un resultado que aprobar. Las que necesitan primero tu respuesta no cuentan;
- las tareas que se mencionan en el saludo, cada una con un enlace para abrirla, y lo que vence hoy; si no, como máximo tres cosas que hacer;
- hasta cinco tareas que hayas añadido tú y estén pendientes de ti, independientemente de lo que cuente el saludo;
- cuántas tareas más pueden esperar y cuánto tardarás en resolverlas a tu ritmo, por ejemplo: «Puedes dejar 12 tareas para después; tardarás unos 5 min en resolverlas». Las tareas que esperan tu respuesta no se incluyen en ese tiempo. Tampoco se cuenta una tarea que venza hoy pero esté pospuesta hasta más tarde, ni una en la que The Machine siga trabajando, hasta que vuelva a necesitarte. El recuento coincide con las tareas pendientes de tu lista.
- tus reuniones, en una sola línea.

**Abrir** muestra esa tarea resaltada en tu lista, aunque esté hecha o pospuesta. Una promesa abre su tarea o, si todavía no tiene una, su propia página.

La notificación push incluye lo mismo, sin enlaces. Tócala, o usa el enlace al final del correo, para volver a leer este resumen en **Tareas**.

## El resumen de la tarde

Llega una vez en los días laborables, a la hora indicada en **Horario laboral**. De forma predeterminada, se envía 15 minutos antes de **Hasta**, por los canales que hayas elegido en la fila de arriba. Solo se envía los días que hayas estado presente: has usado el panel o has tomado una decisión sobre una tarea, ya sea allí, en Telegram, en el chat o por voz. Si no has completado ninguna tarea ni has asistido a ninguna reunión, no recibirás el resumen.

Empieza con un recuento del día, como «Buenas tardes, Sam: has completado 4 tareas hoy», y después incluye una sección de **Trabajo** y otra de **Personal**. Si una sección está vacía, no aparece. Las alertas sobre tu Machine no se incluyen en ninguna de las dos. Cada sección tiene:

- **Hecho hoy**: hasta tres tareas que hayas completado tú o tu Machine, seguidas de «+12 más» y las reuniones del día, por ejemplo: «+3 reuniones: llamada sobre precios y 2 más»;
- **Pendiente para mañana** (o para el siguiente día laborable si es viernes): las primeras reuniones y lo que vence.

Al final indica cuántas tareas siguen necesitando tu atención. Toca la notificación push o el enlace al final del correo para volver a leerlo, con **Copiar Trabajo** y **Copiar Personal**. Para dejar de recibirlo, desactiva su fila.

## Privacidad

La notificación push va directamente desde tu Machine hasta tu dispositivo, cifrada para ese dispositivo. El correo pasa por el servidor de correo de The Machine y por tu proveedor de correo. Cuando [Cauteloso](security-levels.md) oculta el texto de las tareas en las notificaciones, los correos solo muestran recuentos. Desactiva **Correo** en un tipo de notificación para que no se envíe por correo.

Activa las notificaciones push de un dispositivo en **Este dispositivo** o consulta [Instalar la app](phone-app.md). La [app móvil](mobile-app.md) envía una línea de texto sin formato a través de Apple o Google y luego le pide a tu Machine el título y el siguiente paso.
