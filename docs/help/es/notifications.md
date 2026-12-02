---
title: Notificaciones
area: settings
summary: Qué te llega, dónde y cuándo: solo suena lo que no puede esperar. El resto se incluye en un único resumen matutino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: fd48d09a53f28be6
---
¿Quieres menos notificaciones o recibir otras? En **Ajustes**, **Notificaciones**, elige dónde recibir cada tipo:

- **Tareas nuevas**: solo las que no pueden esperar, como algo que vence hoy o es urgente.
- **Resultados y preguntas**: una respuesta lista para enviar, una tarea que necesita que inicies sesión o una pregunta sobre Fleet.
- **Recordatorios**: tareas pospuestas y respuestas pendientes que vuelven a aparecer.
- **Resumen matutino**: un breve resumen de tu día. Consulta más abajo.
- **Resumen de la tarde**: lo que has hecho hoy y lo que queda pendiente para mañana. Consulta más abajo.

Cada tipo tiene un interruptor para **Teléfono** (la app del móvil o las notificaciones en el navegador del móvil), **Ordenador** (la app para ordenador o las notificaciones en el navegador del ordenador), **Telegram**, cuando lo hayas configurado, y **Correo**, en una Machine alojada o en una Machine de The Machine Network. Están todos activados, excepto los resúmenes en Telegram. Los de Teléfono y Ordenador se activan según cómo estuviera antes el interruptor **Push**.

Las columnas que aún no tienen ningún dispositivo muestran **Ninguno todavía**. Sus interruptores no se activan hasta que un dispositivo reciba notificaciones. Debajo de la tabla, cada dispositivo indica si es un teléfono o un ordenador.

En la misma pestaña encontrarás tu **Horario laboral**: los días laborables, cuándo pueden llegar las notificaciones, cuándo vuelven a aparecer las tareas pospuestas, las horas de los resúmenes y tu zona horaria. Consulta [Horario laboral](work-hours.md).

## Solo lo que no puede esperar

Solo recibirás una notificación push, un aviso de Telegram o un correo electrónico por estos motivos:

- una tarea que vence hoy o está marcada como urgente;
- una respuesta pendiente de alguien, redactada y lista para enviar;
- una tarea que necesita que inicies sesión;
- una tarea pospuesta que vuelve a aparecer a la hora que elegiste.

Todo lo demás aparece sin avisos en el panel (y en silencio en Telegram) y espera al resumen matutino. En un día libre, solo suenan las tareas urgentes o que vencen hoy. Se envían como máximo 8 notificaciones push al día. Si pasan 3 días sin que abras el panel, solo recibirás el resumen matutino hasta que vuelvas.

## Cuándo te avisa

Comprueba si estás usando el panel de verdad, no solo si está abierto:

- Si lo estás usando (está en primer plano y has hecho clic, escrito o desplazado la página en los últimos 10 minutos): no suena nada. Telegram llega en silencio. Abrir o recargar el panel no cuenta por sí solo.
- Si no estás (está en segundo plano, cerrado o llevas 10 minutos sin actividad): la notificación push se envía un minuto después de que te vayas, salvo que vuelvas y la veas. Se envía a tus teléfonos, a tus ordenadores o a ambos, según indique la fila de ese tipo de notificación.
- Si 15 minutos después aún no te ha llegado y no puede esperar: recibirás un correo por ese asunto, como máximo uno por hora. Se excluye lo que hayas visto o gestionado, y cada tarea aparece una sola vez, con la información más reciente. La mayoría de los días, el resumen matutino es el único correo.
- Una notificación se considera recibida si aparece en tu teléfono o navegador, o si Telegram acepta el mensaje. No cuenta si el teléfono está apagado, sin conexión o tiene las notificaciones desactivadas. Tampoco cuenta Telegram mientras usas el panel. Si solo aparece en un ordenador, lo urgente o que vence hoy también se envía por correo: puede que no estés delante.
- Si no tienes la app del móvil, las notificaciones del navegador ni Telegram, recibirás un correo por todo lo anterior.
- Si no se puede contactar con Telegram, la notificación push se envía igualmente una vez y se vuelve a intentar enviar el mensaje por Telegram automáticamente.
- Si un compañero o compañera te asigna una tarea y tu Machine no tiene un teléfono ni Telegram para avisarte: recibirás un correo con el título y un enlace 15 minutos después, si aún no la has visto. Desactiva **Correo** en **Resultados y preguntas** para dejar de recibirlo.
- Si tu sesión de Claude caduca en los próximos 3 días o ya ha caducado: recibirás un correo con **Volver a iniciar sesión**, una vez por sesión. Desactiva **Correo** en **Resultados y preguntas** para dejar de recibirlo.
- Fuera de tu horario laboral: no recibirás nada. Se incluirá en el resumen matutino.
- Si aparece una tarea de trabajo nueva en un día libre, esperará hasta la hora del resumen del siguiente día laborable. La tarea indica cuándo te llegará, por ejemplo: Notificación lun 2 nov · 08:30.

El progreso y las modificaciones no generan notificaciones. Si hay un resultado nuevo en una tarea que aún no has visto, se actualiza sin enviar otra notificación. Si llegan varias a la vez, solo suena una vez. El icono de la app muestra cuántas tareas requieren tu atención.

## Botones de las notificaciones

Cada notificación tiene botones para dar el siguiente paso. En la app del móvil:

- Tarea nueva: **Hazlo**, **Posponer**, **Hecho**.
- Borrador listo: **Abrir borrador**, **Posponer**, **Hecho**.
- Resultado listo: **Abrir**, **Hecho**, **Posponer**.
- Si necesita tu respuesta, se ha bloqueado o requiere iniciar sesión: **Responder**, **Abrir** o **Iniciar sesión**, y después **Posponer** y **Hecho**.
- Recordatorio: **Hecho**, **Posponer**, **Abrir**.
- Resumen matutino: tócalo para abrirlo.

El navegador y Telegram muestran dos de esos botones. En las preguntas sobre Fleet, siempre aparecen **Responder** y **Rechazar**.

No se envía, paga ni presenta nada desde una notificación. Los borradores siempre se abren primero para que puedas revisarlos antes de enviarlos. **Abrir borrador** muestra la tarea en tu lista con el borrador completo. **Hazlo** solo inicia el trabajo en una tarea nueva.

En la app del móvil, **Posponer** y **Hecho** te piden que desbloquees el dispositivo primero. En un navegador, abren el panel, donde se realiza la acción y aparece la opción para deshacerla. **Posponer** hace que la tarea vuelva a aparecer dentro de dos horas o, si es un recordatorio, mañana por la mañana.

Los correos incluyen enlaces para abrir (y para posponer lo que está pendiente). Solo abren el panel.

Al tocar una notificación, o **Abrir** en un correo o en Telegram, la tarea aparece resaltada en tu lista, esté donde esté ahora: **Recién hecho**, **Hecho**, **Vuelve más tarde** u otra vista. Nunca se abre el chat. Si la página aún no se ha actualizado, seguirá la tarea cuando lo haga.

## El resumen matutino

Llega los días laborables a la hora de **Resumen matutino**, salvo que no haya nada que contar. Si esa hora es anterior a **Lo pospuesto vuelve a las**, espera hasta 5 minutos después para incluir las tareas que vuelven a aparecer esa mañana. **Vista previa** te permite verlo sin enviarlo. De forma predeterminada, se envía como notificación push y por correo, y es lo bastante breve como para leerlo de un vistazo:

- un saludo con lo más importante del día, como «Buenos días, Sam. Tienes 2 respuestas listas para enviar» o, si hay una sola tarea, «Buenos días, Sam. Necesitamos tu visto bueno: enviar el formulario de pedido». Solo se consideran listas las tareas que tienen un borrador o un resultado para aprobar. Si primero necesitan tu respuesta, no cuentan;
- las tareas que se mencionan en el saludo, cada una con un enlace para abrirla, y lo que vence hoy. Si no hay nada de eso, incluye como máximo tres tareas;
- hasta cinco tareas que hayas añadido tú y que estén pendientes de ti, independientemente de lo que se mencione en el saludo;
- cuántas tareas más pueden esperar y cuánto tardarás en resolverlas a tu ritmo, por ejemplo: «Pueden esperar 12 tareas más. Tardarás unos 5 min en resolverlas». El tiempo no incluye las tareas pendientes de tu respuesta. Tampoco se cuenta una tarea que vence hoy pero has pospuesto hasta más tarde, ni una en la que The Machine siga trabajando, hasta que quede pendiente de ti. El total coincide con las tareas pendientes de tu lista.
- tus reuniones en una sola línea.

**Abrir** muestra la tarea resaltada en tu lista, incluso si ya está hecha o pospuesta. Una promesa abre su tarea o, si aún no tiene ninguna, su propia página.

La notificación push muestra lo mismo, sin enlaces. Tócala o usa el enlace al final del correo para volver a leer este resumen en **Tareas**.

## El resumen de la tarde

Llega una vez en los días laborables, a la hora indicada en **Horario laboral**. De forma predeterminada, se envía 15 minutos antes de **Hasta**, por los canales que hayas elegido en la fila de arriba. Solo llega los días en que hayas estado presente: has usado el panel o has elegido qué hacer con una tarea desde allí, en Telegram, en el chat o por voz. No recibirás ninguno en un día sin tareas completadas ni reuniones celebradas.

Empieza con un recuento del día, como «Buenas tardes, Sam. Hoy has completado 4 tareas», seguido de una sección de **Trabajo** y otra de **Personal**. Si una sección está vacía, no aparece. Los avisos sobre tu Machine no se incluyen en ninguna de las dos. Cada sección contiene:

- **Hecho hoy**: hasta tres tareas que hayáis completado tú o tu Machine, seguidas de «+12 más» y las reuniones del día, como «+3 reuniones: llamada sobre precios y 2 más»;
- **Pendiente para mañana** (o para el siguiente día laborable si es viernes): las primeras reuniones y lo que vence.

Termina indicando cuántas tareas siguen pendientes de ti. Toca la notificación push o el enlace al final del correo para volver a leerlo, con las opciones **Copiar Trabajo** y **Copiar Personal**. Para dejar de recibirlo, desactiva su fila.

## Privacidad

Las notificaciones push van directamente desde tu Machine a tu dispositivo y están cifradas para ese dispositivo. El correo pasa por el servidor de correo de The Machine y por tu proveedor de correo. Cuando [Con cuidado](security-levels.md) oculta el texto de las tareas en las notificaciones, los correos solo incluyen recuentos. Desactiva **Correo** para un tipo de notificación si no quieres recibirlo por correo.

Activa las notificaciones push para un dispositivo en **Este dispositivo** o consulta [Instala la app](phone-app.md). La [app móvil](mobile-app.md) envía una línea de texto sin formato a través de Apple o Google y, después, pide a tu Machine el título y el siguiente paso.
