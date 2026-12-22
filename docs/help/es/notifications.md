---
title: Notificaciones
area: settings
summary: Qué te llega, dónde y cuándo: solo suena lo que no puede esperar. Lo demás aparece en un único resumen matutino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 74dfa8bfec3d411e
---
¿Quieres menos notificaciones o recibir otras? En **Ajustes**, **Notificaciones**, elige dónde quieres recibir cada tipo:

- **Tareas nuevas**: solo lo que no puede esperar, como algo que vence hoy o es urgente.
- **Resultados y preguntas**: una respuesta lista para enviar, un inicio de sesión que necesita una tarea o una pregunta del Fleet.
- **Recordatorios**: tareas pospuestas y respuestas que estás esperando, cuando vuelvan.
- **Resumen matutino**: un breve resumen de tu día. Más abajo encontrarás más información.
- **Resumen de la tarde**: lo que has terminado hoy y lo que queda pendiente para mañana. Más abajo encontrarás más información.

Cada tipo tiene un interruptor para **Teléfono** (la app móvil o las notificaciones en el navegador de un móvil), **Ordenador** (la app para ordenador o las notificaciones en el navegador de un ordenador), **Telegram** cuando esté configurado y **Correo** en una Machine alojada o en una Machine de The Machine Network. Todo está activado, excepto los resúmenes en Telegram. Los valores iniciales de Teléfono y Ordenador dependen de cómo estuviera el antiguo interruptor de **Push**.

En las columnas que aún no tienen ningún dispositivo aparece **Ninguno todavía**. Sus interruptores no se activan hasta que algún dispositivo tenga las notificaciones activadas. Debajo de la tabla, cada dispositivo indica si es un teléfono o un ordenador.

Tu **Horario laboral** está en la misma pestaña: los días laborables, cuándo pueden llegar las notificaciones, cuándo vuelven las tareas pospuestas, las horas de los resúmenes y tu zona horaria. Consulta [Horario laboral](work-hours.md).

## Solo lo que no puede esperar

Solo recibirás una notificación Push, un aviso de Telegram o un correo por estos motivos:

- una tarea que vence hoy o está marcada como urgente;
- una respuesta que alguien está esperando, redactada y lista para enviar;
- una tarea que necesita que inicies sesión;
- una tarea pospuesta que vuelve en el momento que elegiste.

Todo lo demás aparece discretamente en el panel (y en silencio en Telegram) y espera al resumen matutino. En los días libres solo suenan las notificaciones de lo urgente o de lo que vence hoy. Recibirás un máximo de 8 notificaciones Push al día. Si pasan 3 días sin que abras el panel, solo recibirás el resumen matutino hasta que vuelvas.

## Cuándo llegan las notificaciones

Se comprueba si estás usando el panel, no solo si está abierto:

- Si lo estás usando (está en primer plano y has hecho clic, escrito o desplazado la página en los últimos 10 minutos), no suena nada. Telegram llega en silencio. Abrir o recargar el panel no cuenta por sí solo.
- Si no estás (está en segundo plano, cerrado o llevas 10 minutos sin actividad), la notificación Push llega un minuto después de que te vayas, salvo que vuelvas y la veas. Se envía a tus teléfonos, a tus ordenadores o a ambos, según indique la fila de ese tipo.
- Si 15 minutos después aún no te ha llegado y no puede esperar, recibirás un correo, como máximo uno por hora. Se excluye lo que ya hayas visto o atendido, y cada tarea aparece una sola vez, tal como esté en ese momento. La mayoría de los días, el resumen matutino es el único correo.
- Se considera que te ha llegado si aparece una notificación en tu teléfono o navegador, o si Telegram recibe el mensaje. No cuenta si el teléfono está apagado, sin conexión o con las notificaciones desactivadas. Tampoco cuenta Telegram mientras estés usando el panel. Si solo aparece en un ordenador, lo urgente o lo que vence hoy se envía igualmente por correo: puede que no estés delante.
- ¿No tienes la app móvil, las notificaciones del navegador ni Telegram? Recibirás un correo por todo lo anterior.
- Si no se puede contactar con Telegram, la notificación Push se envía igualmente una vez y se vuelve a intentar enviar el mensaje por Telegram automáticamente.
- Si un compañero te asigna una tarea y tu Machine no tiene un teléfono ni Telegram para avisarte, recibirás un correo con el título y un enlace 15 minutos después, si aún no la has visto. Desactiva **Correo** en **Resultados y preguntas** para dejar de recibirlo.
- Si termina la sesión de tu IA, recibirás un único aviso durante el horario laboral en los canales que hayas elegido para **Resultados y preguntas**. La notificación Push indica qué se pausa. Si tu Machine tiene una página de configuración o un enlace al panel, el correo incluirá un botón **Volver a iniciar sesión**. Si se conoce la fecha de finalización de tu sesión de Claude, el correo puede llegar hasta 3 días antes.
- Fuera de tu horario laboral no recibirás nada. El resumen matutino incluirá la información.
- Si llega una tarea nueva de trabajo en un día libre, esperará hasta la hora del resumen del siguiente día laborable. La tarea indica cuándo te llegará, por ejemplo: Notificación lun, 2 nov · 08:30.

El progreso y las ediciones no generan notificaciones. Si aparece un resultado nuevo en una tarea que aún no has visto, se actualizará sin enviarte otra notificación. Si llegan varias a la vez, solo sonará una vez. El icono de la app muestra cuántas tareas requieren tu atención.

## Botones de las notificaciones

Cada notificación tiene botones para el siguiente paso. En la app móvil:

- Tarea nueva: **Hazlo**, **Posponer**, **Marcar como hecho**.
- Borrador listo: **Abrir borrador**, **Posponer**, **Marcar como hecho**.
- Resultado listo: **Abrir**, **Marcar como hecho**, **Posponer**.
- Necesita tu respuesta, está bloqueada o requiere que inicies sesión: **Responder**, **Abrir** o **Iniciar sesión**, y después **Posponer** y **Marcar como hecho**.
- Recordatorio: **Marcar como hecho**, **Posponer**, **Abrir**.
- Si alguien aún no ha respondido: **Escribir un recordatorio**, **Posponer**, **Marcar como hecho**. En iPhone, el primero dice **Hazlo**.
- Resumen matutino: tócalo para abrirlo.

En el navegador y en Telegram aparecen dos botones. Las preguntas del Fleet siempre incluyen **Responder** y **Rechazar**.

No se envía, paga ni presenta nada desde una notificación. Los borradores siempre se abren primero para que puedas revisarlos antes de enviarlos. **Abrir borrador** muestra la tarea en tu lista y el borrador completo. **Hazlo** solo inicia el trabajo de una tarea nueva y **Escribir un recordatorio** solo redacta el mensaje.

En la app móvil, **Posponer** y **Marcar como hecho** te piden que desbloquees el dispositivo primero. En el navegador, los botones abren el panel y allí se realiza la acción. Al posponer una tarea, vuelve en dos horas o a la mañana siguiente si es un recordatorio.

Los correos incluyen enlaces para abrir las tareas y, cuando estás esperando algo, para posponerlas. Solo abren el panel.

Al tocar una notificación, o **Abrir** en un correo o en Telegram, se muestra la tarea resaltada en tu lista, esté donde esté: **Recién hecho**, **Hecho**, **Vuelve más tarde** u otra vista. Nunca se abre el chat. Si la página aún no se había actualizado, te llevará a la tarea cuando lo haga.

## El resumen matutino

Llega los días laborables a la hora de **Resumen matutino**, salvo que no haya nada que contar. Si esa hora es anterior a **Lo pospuesto vuelve a las**, espera hasta 5 minutos después, para incluir las tareas que vuelvan esa mañana. **Vista previa** te permite verlo sin enviarlo.

Si no puede contactarte por ningún medio, por ejemplo, porque tu ordenador aún no está conectado, vuelve a intentarlo cada 5 minutos, durante un máximo de 3 horas y dentro de tu horario laboral. El resumen de la tarde hace lo mismo.

De forma predeterminada, llega como notificación Push y por correo, con un texto breve para que puedas leerlo de un vistazo:

- un saludo con lo más importante del día, como «Buenos días, Sam. Hay 2 respuestas listas para enviar» o, si se trata de una tarea, «Buenos días, Sam. Esto está listo para que des tu visto bueno: Envía el formulario de pedido». Solo cuentan como listas las tareas que tienen un borrador o un resultado que aprobar. Las que necesitan primero tu respuesta no cuentan;
- las tareas que se mencionan en el saludo, cada una con un enlace para abrirla, y lo que vence hoy. Si no, aparecen como máximo tres cosas que hacer;
- hasta cinco tareas que hayas añadido tú y estén esperando por ti, independientemente de lo que cuente el saludo;
- cuántas tareas más pueden esperar y cuánto tardarás en hacerlas a tu ritmo, como «Pueden esperar 12 más. Tardarás unos 5 min en terminarlas». No se incluye el tiempo de las tareas que esperan tu respuesta. Una tarea que vence hoy pero está pospuesta hasta más tarde, o en la que The Machine sigue trabajando, no se cuenta hasta que esté esperando por ti. El número coincide con las tareas pendientes de tu lista;
- tus reuniones, en una línea.

**Abrir** muestra la tarea resaltada en tu lista, incluso si ya está hecha o pospuesta. Si una promesa tiene una tarea, se abre esa tarea. Si todavía no tiene ninguna, se abre su propia página.

La notificación Push incluye lo mismo, pero sin enlaces. Tócala, o toca el enlace al final del correo, para volver a leer este resumen en **Tareas**.

## El resumen de la tarde

Llega una vez los días laborables, a la hora indicada en **Horario laboral**. De forma predeterminada, llega 15 minutos antes de **Hasta**, por los canales que hayas elegido en la fila de arriba. Solo llega los días en que hayas estado: si has usado el panel o has tomado una decisión sobre una tarea allí, en Telegram, en el chat o por voz. Si no has terminado ninguna tarea ni has tenido ninguna reunión, no recibirás el resumen.

Empieza con un recuento del día, como «Buenas tardes, Sam. Has terminado 4 tareas hoy». Después incluye una parte de **Trabajo** y otra de **Personal**. Si una parte no tiene nada, no aparece. Los avisos sobre tu Machine no se incluyen en ninguna de las dos. Cada parte incluye:

- **Hecho hoy**: hasta tres tareas que hayáis terminado tú o tu Machine, seguido de «+12 más» y las reuniones del día, como «+3 reuniones: llamada sobre precios y 2 más»;
- **Pendiente para mañana** (o para el siguiente día laborable si es viernes): las primeras reuniones y lo que vence.

Al final, indica cuántas tareas aún requieren tu atención. Toca la notificación Push o el enlace al final del correo para volver a leerlo, con **Copiar Trabajo** y **Copiar Personal**. Para dejar de recibirlo, desactiva su fila.

## Privacidad

Las notificaciones Push van directamente de tu Machine a tu dispositivo y están cifradas para ese dispositivo. El correo pasa por el servidor de correo de The Machine y por tu proveedor de correo. Cuando [Cuidadosa](security-levels.md) oculta el texto de las tareas en las notificaciones, los correos solo incluyen cifras. Desactiva **Correo** para un tipo de notificación si no quieres recibirlo por correo.

Activa las notificaciones Push de un dispositivo en **Este dispositivo** o consulta [Instalar la app](phone-app.md). La [app móvil](mobile-app.md) recibe una línea sin formato a través de Apple o Google y, después, le pide a tu Machine el título y el siguiente paso.
