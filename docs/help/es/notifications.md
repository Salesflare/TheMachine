---
title: Notificaciones
area: settings
summary: Qué recibes, dónde y cuándo: solo te avisamos de lo urgente; lo demás llega en un resumen matutino.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 981a8611f5e02b17
---
¿Quieres recibir menos notificaciones o cambiar cuáles recibes? En **Ajustes**, **Notificaciones**, elige dónde recibir cada tipo:

- **Tareas nuevas**: solo lo que no puede esperar, como algo que vence hoy o es urgente.
- **Resultados y preguntas**: una respuesta lista para enviar, una tarea que necesita que inicies sesión o una pregunta del Fleet.
- **Recordatorios**: tareas pospuestas y respuestas que estás esperando cuando vuelven a aparecer.
- **Resumen matutino**: un breve resumen del día. Más abajo tienes los detalles.
- **Resumen de la tarde**: lo que has hecho hoy y lo que queda pendiente para mañana. Más abajo tienes los detalles.

Cada tipo tiene un interruptor para **Teléfono** (la app para móvil o las notificaciones en el navegador del móvil), **Ordenador** (la app para ordenador o las notificaciones en el navegador del ordenador), **Telegram** cuando lo hayas configurado y **Correo** en una Machine alojada o conectada a The Machine Network. Todo está activado, excepto los resúmenes en Telegram. Los ajustes de Teléfono y Ordenador se corresponden con el estado que tenía el antiguo interruptor **Push**.

Si todavía no hay ningún dispositivo en una columna, aparece **Ninguno todavía**. Sus interruptores no estarán disponibles hasta que uno de los dispositivos tenga las notificaciones activadas. Debajo de la tabla, cada dispositivo indica si es un móvil o un ordenador.

En la misma pestaña también puedes configurar tu **Horario laboral**: los días laborables, cuándo se pueden enviar notificaciones, cuándo vuelven a aparecer las tareas pospuestas, los horarios de los resúmenes y tu zona horaria. Consulta [Horario laboral](work-hours.md).

## Solo lo que no puede esperar

Solo recibirás una notificación push, un aviso de Telegram o un correo si ocurre algo de esto:

- una tarea vence hoy o está marcada como urgente;
- alguien está esperando una respuesta que ya está redactada y lista para enviar;
- una tarea necesita que inicies sesión;
- una tarea pospuesta vuelve a aparecer a la hora que elegiste.

Todo lo demás aparece discretamente en el panel (y sin sonido en Telegram) y espera al resumen matutino. En un día libre, solo recibirás un aviso por lo urgente o lo que vence hoy. Recibirás como máximo 8 notificaciones push al día. Si pasan 3 días sin que abras el panel, solo recibirás el resumen matutino hasta que vuelvas.

## Cuándo recibes notificaciones

La app comprueba si estás usando el panel, no solo si está abierto:

- Si lo estás usando (está en primer plano y has hecho clic, escrito o desplazado la página en los últimos 10 minutos), no recibirás avisos. Telegram te enviará los mensajes sin sonido. Abrir o recargar el panel sin más no cuenta.
- Si no estás (el panel está en segundo plano, cerrado o llevas 10 minutos sin actividad), recibirás una notificación push un minuto después de salir, salvo que vuelvas y la veas. Se enviará a tus móviles, ordenadores o a ambos, según lo que indique la fila de ese tipo de notificación.
- Si 15 minutos después todavía no te ha llegado nada y no puede esperar, recibirás un correo. Como máximo, uno por hora. No se incluyen las tareas que ya hayas visto o gestionado, y cada tarea aparece una sola vez, con su estado actual. La mayoría de los días, el resumen matutino será el único correo.
- Se considera que te ha llegado una notificación cuando aparece en tu móvil o navegador, o cuando Telegram recibe el mensaje. No cuenta si el móvil está apagado o sin conexión, o si tiene las notificaciones desactivadas. Tampoco cuenta Telegram mientras usas el panel. Si la notificación solo aparece en un ordenador, recibirás igualmente un correo por lo urgente o lo que vence hoy, por si no estás delante.
- Si no tienes la app para móvil, las notificaciones del navegador ni Telegram, recibirás un correo por todo lo anterior.
- Si no se puede contactar con Telegram, recibirás la notificación push igualmente, una sola vez, y se volverá a intentar enviar el mensaje por Telegram automáticamente.
- Si un compañero te asigna una tarea y tu Machine no tiene forma de avisarte por móvil o Telegram, recibirás un correo con el título y un enlace 15 minutos después, si todavía no la has visto. Desactiva **Correo** para **Resultados y preguntas** si no quieres recibirlo.
- Cuando caduque tu inicio de sesión de IA, recibirás un aviso durante tu horario laboral, por los canales que hayas elegido para **Resultados y preguntas**. La notificación push te dirá qué se pausará. Si tu Machine tiene una página de configuración o un enlace al panel, el correo incluirá un botón **Volver a iniciar sesión**. Si se conoce la fecha de caducidad de tu inicio de sesión de Claude, podrías recibir el correo hasta 3 días antes.
- Fuera de tu horario laboral, no recibirás nada. Se incluirá en el resumen matutino.
- Si recibes una tarea de trabajo nueva en un día libre, esperará hasta la hora del resumen de tu siguiente día laborable. La tarea te indica cuándo recibirás el aviso, por ejemplo: Aviso lun 2 nov · 08:30.

Los cambios de progreso y las ediciones no generan notificaciones. Si aparece un resultado nuevo para una tarea que todavía no has visto, se actualizará sin enviar otra notificación. Si se producen varias notificaciones seguidas, recibirás un solo aviso. El icono de la app muestra cuántas tareas requieren tu atención.

## Botones de las notificaciones

Cada notificación tiene botones para el siguiente paso. En la app para móvil:

- Tarea nueva: **Hazlo**, **Posponer**, **Marcar como hecho**.
- Borrador listo: **Abrir borrador**, **Posponer**, **Marcar como hecho**.
- Resultado listo: **Abrir**, **Marcar como hecho**, **Posponer**.
- Necesita tu respuesta, está bloqueada o requiere iniciar sesión: **Responder**, **Abrir** o **Iniciar sesión**; después, **Posponer** y **Marcar como hecho**.
- Recordatorio: **Marcar como hecho**, **Posponer**, **Abrir**.
- Alguien sigue sin responder: **Escribir un recordatorio**, **Posponer**, **Marcar como hecho**. En iPhone, el primer botón dice **Hazlo**.
- Resumen matutino: tócalo para abrirlo.

En el navegador y en Telegram aparecen dos de esos botones. En las preguntas sobre el Fleet, siempre aparecen **Responder** y **Rechazar**.

No se envía, paga ni presenta nada desde una notificación. Los borradores siempre se abren primero para que puedas revisarlos antes de enviarlos. **Abrir borrador** muestra la tarea en tu lista con el borrador completo. **Hazlo** solo inicia el trabajo de una tarea nueva y **Escribir un recordatorio** solo prepara un borrador.

En la app para móvil, **Posponer** y **Marcar como hecho** te piden que desbloquees el móvil primero. En un navegador, los botones abren el panel, donde puedes hacerlo. Al posponer una tarea, volverá a aparecer dentro de dos horas o, si es un recordatorio, mañana por la mañana.

Los correos incluyen enlaces para abrir las tareas y, si estás esperando algo, para posponerlas. Solo abren el panel.

Al tocar una notificación, o **Abrir** en un correo o en Telegram, verás la tarea resaltada en tu lista, esté donde esté ahora: **Recién hecho**, **Hecho**, **Vuelve más tarde** u otra vista. Nunca se abre el chat. Si la página todavía no se había actualizado, seguirá la tarea cuando se actualice.

## El resumen matutino

Lo recibirás los días laborables a la hora de **Resumen matutino**, salvo que no haya nada que contar. Si esa hora es anterior a **Lo pospuesto vuelve a las**, esperará hasta 5 minutos después para incluir las tareas que vuelven a aparecer esa mañana. **Vista previa** te permite verlo sin enviarlo.

Si no puede contactar contigo por ningún medio, por ejemplo, porque el ordenador todavía no está conectado, volverá a intentarlo cada 5 minutos durante un máximo de 3 horas y dentro de tu horario laboral. El resumen de la tarde hace lo mismo.

De forma predeterminada, recibirás una notificación push y un correo. Será lo bastante breve para leerlo de un vistazo e incluirá:

- un saludo con lo importante del día, como «Buenos días, Sam. Hay 2 respuestas listas para enviar» o, si solo hay una tarea, «Buenos días, Sam. Está listo para que des tu visto bueno: Enviar el formulario de pedido». Solo cuentan como listas las tareas que tienen un borrador o un resultado pendiente de aprobar. Las que primero necesitan tu respuesta no cuentan;
- las tareas que menciona el saludo, cada una con un enlace para abrirla, y lo que vence hoy; si no hay nada de eso, como máximo tres tareas;
- hasta cinco tareas que hayas añadido tú y que requieran tu atención, independientemente de las que cuente el saludo;
- cuántas tareas más pueden esperar y cuánto tardarás en gestionarlas a tu ritmo, por ejemplo: «Quedan 12 tareas para más tarde. Tardarás unos 5 min en revisarlas». El tiempo no incluye las tareas que esperan tu respuesta ni las que vencen hoy pero están pospuestas hasta más tarde, o en las que The Machine sigue trabajando. Estas se cuentan cuando requieren tu atención. El número coincide con las tareas que esperan en tu lista;
- tus reuniones, en una sola línea.

**Abrir** muestra la tarea resaltada en tu lista, incluso si ya está hecha o pospuesta. Una promesa abre su tarea o, si todavía no tiene ninguna, su propia página.

La notificación push incluye lo mismo, pero sin enlaces. Tócala o usa el enlace al final del correo para volver a leer el resumen en **Tareas**.

## El resumen de la tarde

Lo recibirás una vez los días laborables, a la hora configurada en **Horario laboral**. De forma predeterminada, se envía 15 minutos antes de **Hasta** y por los medios que hayas elegido en su fila de arriba. Solo lo recibirás los días que hayas estado presente: has usado el panel o has tomado una decisión sobre una tarea desde allí, desde Telegram, en un chat o por voz. No recibirás el resumen si ese día no has completado ninguna tarea ni has tenido reuniones.

Empieza con el recuento del día, por ejemplo: «Buenas tardes, Sam. Hoy has completado 4 tareas». Después incluye una sección de **Trabajo** y otra de **Personal**. Si alguna no tiene contenido, no aparece. Los avisos sobre tu Machine no se incluyen en ninguna de las dos. Cada sección contiene:

- **Hecho hoy**: hasta tres tareas que hayáis completado tú o tu Machine, seguidas de «+12 más» y las reuniones del día, por ejemplo: «+3 reuniones: Llamada sobre precios y 2 más»;
- **Pendiente para mañana** (o para el siguiente día laborable, si es viernes): las primeras reuniones y lo que vence.

Al final, indica cuántas tareas todavía requieren tu atención. Toca la notificación push o el enlace al final del correo para volver a leerlo, con **Copiar Trabajo** y **Copiar Personal**. Para dejar de recibirlo, desactiva su fila.

## Privacidad

Las notificaciones push van directamente desde tu Machine hasta tu dispositivo y están cifradas para ese dispositivo. El correo pasa por el servidor de correo de The Machine y por tu proveedor de correo. Si [Con cuidado](security-levels.md) oculta el texto de las tareas en las notificaciones, los correos solo muestran recuentos. Desactiva **Correo** para un tipo de notificación si no quieres recibirlo por correo.

Activa las notificaciones push para un dispositivo en **Este dispositivo** o consulta [Instalar la app](phone-app.md). La [app para móvil](mobile-app.md) muestra una línea sencilla a través de Apple o Google y, después, le pide a tu Machine el título y el siguiente paso.
