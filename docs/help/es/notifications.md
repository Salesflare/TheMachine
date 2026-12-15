---
title: Notificaciones
area: settings
summary: Qué recibes, dónde y cuándo: solo te avisamos de lo que no puede esperar. El resto llega en un único resumen matutino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: dd1a06fd9ac02a0a
---
¿Quieres recibir menos notificaciones o cambiar cuáles recibes? En **Ajustes**, **Notificaciones**, elige dónde recibes cada tipo:

- **Tareas nuevas**: solo lo que no puede esperar, como algo que vence hoy o es urgente.
- **Resultados y preguntas**: una respuesta lista para enviar, una tarea que necesita que inicies sesión o una pregunta sobre Fleet.
- **Recordatorios**: tareas pospuestas y respuestas que estás esperando cuando vuelven.
- **Resumen matutino**: un breve resumen del día. Más abajo tienes más información.
- **Resumen de la tarde**: lo que has terminado hoy y lo que queda pendiente para mañana. Más abajo tienes más información.

Cada tipo tiene un interruptor para **Teléfono** (la app para móvil o las notificaciones en el navegador del móvil), **Ordenador** (la app para ordenador o las notificaciones en el navegador del ordenador), **Telegram** cuando lo hayas configurado y **Correo** en una Machine alojada o conectada a The Machine Network. Todo está activado, excepto los resúmenes en Telegram. Los ajustes iniciales de Teléfono y Ordenador dependen de cómo estuviera el interruptor **Push** anterior.

Si todavía no hay ningún dispositivo conectado a una columna, verás **Ninguno todavía**. Sus interruptores estarán desactivados hasta que actives las notificaciones en algún dispositivo. Debajo de la tabla, cada dispositivo indica si es un móvil o un ordenador.

También encontrarás tu **Horario laboral** en esta pestaña: los días laborables, cuándo pueden llegar las notificaciones, cuándo vuelven las tareas pospuestas, las horas de los resúmenes y tu zona horaria. Consulta [Horario laboral](work-hours.md).

## Solo lo que no puede esperar

Solo recibirás una notificación push, un aviso de Telegram o un correo electrónico si se da alguna de estas situaciones:

- una tarea vence hoy o está marcada como urgente;
- alguien espera una respuesta tuya que ya está redactada y lista para enviar;
- una tarea necesita que inicies sesión;
- una tarea pospuesta vuelve a la hora que elegiste.

Todo lo demás aparece en el panel sin avisarte (y en Telegram sin sonido) y espera al resumen matutino. En tus días libres, solo recibirás avisos de lo urgente o de lo que vence hoy. Recibirás un máximo de 8 notificaciones push al día. Si pasan 3 días sin que abras el panel, solo recibirás el resumen matutino hasta que vuelvas.

## Cuándo llegan las notificaciones

La app comprueba si estás usando el panel, no solo si está abierto:

- Si lo estás usando (está en primer plano y has hecho clic, escrito o desplazado la página en los últimos 10 minutos), no recibirás avisos. Los mensajes de Telegram llegarán en silencio. Abrir o recargar el panel no cuenta por sí solo.
- Si no estás (el panel está en segundo plano, cerrado o llevas 10 minutos sin actividad), recibirás una notificación push un minuto después de irte, salvo que hayas vuelto y la hayas visto. Llegará a tus móviles, tus ordenadores o ambos, según lo que indique la fila de ese tipo.
- Si 15 minutos después aún no te ha llegado y no puede esperar, recibirás un correo electrónico, como máximo uno por hora. Se excluye lo que ya hayas visto o atendido, y cada tarea aparece una sola vez, tal como esté en ese momento. La mayoría de los días, el resumen matutino es el único correo que recibes.
- Se considera que te ha llegado si aparece una notificación en el móvil o el navegador, o si Telegram recibe el mensaje. No cuenta si el móvil está apagado, sin conexión o tiene las notificaciones desactivadas. Tampoco cuenta Telegram mientras usas el panel. Si solo aparece en un ordenador, lo urgente o lo que vence hoy se envía igualmente por correo, porque puede que no estés ahí.
- Si no tienes la app para móvil, las notificaciones del navegador ni Telegram, recibirás un correo electrónico con todo lo anterior.
- Si no se puede contactar con Telegram, recibirás igualmente la notificación push una vez y se volverá a intentar enviar el mensaje por Telegram automáticamente.
- Si un compañero te asigna una tarea y tu Machine no tiene ningún móvil ni Telegram donde avisarte, recibirás un correo con el título y un enlace 15 minutos después, si aún no la has visto. Desactiva **Correo** en **Resultados y preguntas** para dejar de recibirlo.
- Si termina tu sesión de IA, recibirás un aviso durante el horario laboral por los canales que hayas elegido en **Resultados y preguntas**. La notificación push indica qué se pausa. Si tu Machine tiene una página de configuración o un enlace al panel, el correo incluirá el botón **Volver a iniciar sesión**. Si se conoce la fecha de finalización de tu sesión de Claude, podrías recibir su único correo hasta 3 días antes.
- Fuera de tu horario laboral no recibirás nada. El resumen matutino lo incluirá.
- Una tarea nueva de trabajo en un día libre esperará hasta la hora del resumen del siguiente día laborable. La tarea indica cuándo te llegará, por ejemplo: Notificación lun, 2 nov · 08:30.

Los avances y las ediciones no generan notificaciones. Si hay un resultado nuevo en una tarea que aún no has visto, se actualizará sin generar otra notificación. Si llegan varias a la vez, solo recibirás un aviso. El icono de la app indica cuántas tareas necesitan tu atención.

## Botones de las notificaciones

Cada notificación tiene botones para el siguiente paso. En la app para móvil:

- Tarea nueva: **Hazlo**, **Posponer**, **Marcar como hecho**.
- Borrador listo: **Abrir borrador**, **Posponer**, **Marcar como hecho**.
- Resultado listo: **Abrir**, **Marcar como hecho**, **Posponer**.
- Necesita tu respuesta, está bloqueada o requiere que inicies sesión: **Responder**, **Abrir** o **Iniciar sesión**, además de **Posponer** y **Marcar como hecho**.
- Recordatorio: **Marcar como hecho**, **Posponer**, **Abrir**.
- Alguien aún no ha respondido: **Redactar un recordatorio**, **Posponer**, **Marcar como hecho**. En iPhone, el primero dice **Hazlo**.
- Resumen matutino: tócalo para abrirlo.

En el navegador y en Telegram aparecen dos botones. En las preguntas sobre Fleet, siguen apareciendo **Responder** y **Rechazar**.

No se envía, paga ni presenta nada desde una notificación. Los borradores siempre se abren primero para que puedas revisarlos antes de enviarlos. **Abrir borrador** muestra la tarea en tu lista, con el borrador completo. **Hazlo** solo inicia el trabajo en una tarea nueva y **Redactar un recordatorio** solo prepara el texto.

En la app para móvil, tendrás que desbloquear el móvil antes de usar **Posponer** o **Marcar como hecho**. En un navegador, los botones abren el panel, donde se realiza la acción. Al posponer una tarea, volverá en dos horas o, si es un recordatorio, mañana por la mañana.

Los correos tienen enlaces para abrir la tarea y, cuando está pendiente, posponerla. Esos enlaces solo abren el panel.

Al tocar una notificación, o **Abrir** en un correo o en Telegram, verás la tarea resaltada en tu lista, esté donde esté ahora: **Recién hecho**, **Hecho**, **Vuelve más tarde** u otra vista. Nunca se abre el chat. Si la página aún no se había actualizado, seguirá la tarea cuando lo haga.

## El resumen matutino

Lo recibirás los días laborables a la hora de **Resumen matutino**, salvo que no haya nada que contar. Si esa hora es anterior a **Lo pospuesto vuelve a las**, esperará hasta 5 minutos después para incluir las tareas que vuelven esa mañana. **Vista previa** te permite verlo sin enviarlo. De forma predeterminada, llega como notificación push y por correo electrónico. Es breve, para que puedas leerlo de un vistazo:

- un saludo con lo importante del día, como «Buenos días, Sam. Hay 2 respuestas listas para enviar» o, si solo hay una tarea, «Buenos días, Sam. Necesita tu visto bueno: Enviar el formulario del pedido». Solo cuentan como listas las tareas con un borrador o resultado que aprobar. Las que esperan primero tu respuesta no cuentan;
- las tareas que menciona el saludo, cada una con un enlace para abrirla, y lo que vence hoy. Si no hay nada que vence hoy, aparecen como máximo tres tareas;
- hasta cinco tareas que hayas añadido tú y que estén pendientes de ti, independientemente de lo que mencione el saludo;
- cuántas tareas más pueden esperar y cuánto tardarás en terminarlas a tu ritmo, por ejemplo: «Pueden esperar 12 más, unos 5 min para terminar». Las tareas que esperan tu respuesta no se incluyen en ese tiempo. Tampoco se cuentan hasta que vuelvan a estar pendientes de ti las tareas que vencen hoy pero están pospuestas para más tarde, ni aquellas en las que The Machine sigue trabajando. El total coincide con las tareas pendientes de tu lista;
- tus reuniones, en una sola línea.

**Abrir** muestra la tarea resaltada en tu lista, aunque esté terminada o pospuesta. Una promesa abre su tarea o, si todavía no tiene ninguna, su propia página.

La notificación push incluye lo mismo, pero sin enlaces. Tócala o usa el enlace al final del correo para volver a leer el resumen en **Tareas**.

## El resumen de la tarde

Lo recibirás una vez cada día laborable, a la hora indicada en **Horario laboral**. De forma predeterminada, llega 15 minutos antes de **Hasta** y por los medios que hayas elegido en la fila correspondiente de arriba. Solo lo recibirás los días que hayas estado presente: si has usado el panel o has elegido qué hacer con una tarea allí, en Telegram, en el chat o por voz. Si ese día no has terminado ninguna tarea ni has tenido reuniones, no recibirás el resumen.

Empieza con un recuento del día, como «Buenas tardes, Sam. Has terminado 4 tareas hoy», y luego incluye una sección de **Trabajo** y otra de **Personal**. Si una sección está vacía, no aparece. Los avisos sobre tu Machine no se incluyen en ninguna de las dos. Cada sección incluye:

- **Hecho hoy**: hasta tres tareas que tú o tu Machine hayáis terminado, seguidas de «+12 más» y las reuniones del día, por ejemplo: «+3 reuniones: llamada sobre precios y 2 más»;
- **Pendiente para mañana** (o para el siguiente día laborable si es viernes): las primeras reuniones y lo que vence.

Al final indica cuántas tareas siguen necesitando tu atención. Toca la notificación push o el enlace al final del correo para volver a leerlo, con las opciones **Copiar Trabajo** y **Copiar Personal**. Para dejar de recibirlo, desactiva su fila.

## Privacidad

Las notificaciones push se envían directamente desde tu Machine a tu dispositivo y se cifran para ese dispositivo. El correo pasa por el servidor de correo de The Machine y por tu proveedor de correo. Cuando [Precavido](security-levels.md) oculta el texto de las tareas en las notificaciones, los correos solo incluyen recuentos. Desactiva **Correo** para un tipo de notificación si no quieres recibirlo por correo.

Activa las notificaciones push de un dispositivo en **Este dispositivo** o consulta [Instala la app](phone-app.md). La [app para móvil](mobile-app.md) recibe una línea sin formato a través de Apple o Google y luego le pide a tu Machine el título y el siguiente paso.
