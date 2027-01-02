---
title: Notificaciones
area: settings
summary: Qué recibes, dónde y cuándo: solo te avisa lo que no puede esperar. Lo demás llega en un resumen matutino.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: f07255d7a30493de
---
¿Quieres recibir menos notificaciones o cambiar cuáles recibes? En **Ajustes**, **Notificaciones**, elige dónde recibes cada tipo:

- **Tareas nuevas**: solo lo que no puede esperar, como algo que vence hoy o es urgente.
- **Resultados y preguntas**: una respuesta lista para enviar, una tarea que necesita que inicies sesión o una pregunta sobre el Fleet.
- **Recordatorios**: tareas pospuestas y respuestas que estás esperando cuando vuelven a estar disponibles.
- **Resumen matutino**: un resumen breve de tu día. Más abajo encontrarás más información.
- **Resumen de la tarde**: lo que has hecho hoy y lo que queda pendiente para mañana. Más abajo encontrarás más información.

Cada tipo tiene un interruptor para **Teléfono** (la app para móvil o las notificaciones en el navegador del móvil), **Ordenador** (la app para ordenador o las notificaciones en el navegador del ordenador), **Telegram**, cuando esté configurado, y **Correo** en una Machine alojada o en una que esté en The Machine Network. Todas las opciones están activadas, excepto los resúmenes en Telegram. Los ajustes de Teléfono y Ordenador se configuran inicialmente según cómo estuviera el antiguo interruptor de **Push**.

Si una columna aún no tiene ningún dispositivo, muestra **Ninguno todavía** y sus interruptores no estarán disponibles hasta que actives las notificaciones en uno. Debajo de la tabla, cada dispositivo indica si es un móvil o un ordenador.

En la misma pestaña encontrarás tu **Horario laboral**: los días laborables, cuándo pueden llegar las notificaciones, cuándo vuelven las tareas pospuestas, a qué hora recibes los resúmenes y tu zona horaria. Consulta [Horario laboral](work-hours.md).

## Solo lo que no puede esperar

Solo recibirás una notificación push, un aviso de Telegram o un correo por estos motivos:

- una tarea que vence hoy o está marcada como urgente;
- una respuesta que alguien está esperando, lista para enviar;
- una tarea que necesita que inicies sesión;
- una tarea pospuesta que vuelve a la hora que elegiste.

La primera tarea también genera una notificación, una sola vez y sin sonido, si la primera revisión de tu Machine no encuentra nada para ti.

Todo lo demás aparece en el panel sin avisarte (y en Telegram sin sonido) y espera al resumen matutino. En un día libre, solo te avisa lo que es urgente o vence hoy. Recibirás un máximo de 8 notificaciones push al día. Si pasan 3 días sin que abras el panel, solo recibirás el resumen matutino hasta que vuelvas.

## Cuándo recibirás una notificación

La app comprueba si estás usando el panel, no solo si está abierto:

- Si lo estás usando (está en primer plano y has hecho clic, escrito o desplazado la página en los últimos 10 minutos), no recibirás ningún aviso. Los mensajes de Telegram llegarán sin sonido. Abrir o volver a cargar el panel no cuenta.
- Si no estás (el panel está en segundo plano, cerrado o llevas 10 minutos sin actividad), recibirás una notificación push un minuto después de irte, a menos que hayas vuelto y la hayas visto. Se enviará a tus móviles, tus ordenadores o ambos, según lo que indique la fila de ese tipo de notificación.
- Si 15 minutos después no has recibido nada y no puede esperar, recibirás un correo, como máximo uno por hora. No se incluirá lo que ya hayas visto o atendido, y cada tarea aparecerá una sola vez, con su estado actual. La mayoría de los días, el resumen matutino será el único correo.
- Se considera que has recibido una notificación si aparece en el móvil o en el navegador, o si Telegram ha recibido el mensaje. No cuenta si el móvil está apagado, sin conexión o con las notificaciones desactivadas. Tampoco cuenta Telegram mientras estés usando el panel. Si solo se ha mostrado en un ordenador, recibirás igualmente un correo por lo que sea urgente o venza hoy, porque puede que no estés delante.
- Si no tienes la app para móvil, las notificaciones del navegador ni Telegram, recibirás un correo por todo lo anterior.
- Si no se puede contactar con Telegram, recibirás igualmente la notificación push una vez y se volverá a intentar enviar el mensaje por Telegram automáticamente.
- Si un compañero te asigna una tarea y tu Machine no puede avisarte por móvil ni por Telegram, recibirás un correo con el título y un enlace 15 minutos después, si aún no la has visto. Desactiva **Correo** en **Resultados y preguntas** para dejar de recibirlo.
- Si caduca tu inicio de sesión de IA, recibirás un aviso durante el horario laboral en los canales que hayas elegido para **Resultados y preguntas**. La notificación push te dirá qué se pausa. Si tu Machine tiene una página de configuración o un enlace al panel, el correo incluirá un botón **Volver a iniciar sesión**. Si se conoce la fecha de caducidad de tu inicio de sesión de Claude, el correo puede llegar hasta 3 días antes.
- Si una fuente se detiene hasta que vuelvas a iniciar sesión o se revoca su acceso, recibirás un aviso una hora después, en los mismos canales, con información sobre desde cuándo no llegan novedades. Tres días después recibirás un recordatorio. Consulta [Conexiones](connections.md).
- Una secuencia de LinkedIn se detiene automáticamente: recibirás un aviso que abre su tarea y un recordatorio tres días laborables después. Consulta [LinkedIn](linkedin.md).
- Otra cosa que se detiene por sí sola: conexiones de LinkedIn o mensajes antiguos sin leer durante más de dos días, una habilidad aprendida que se desactiva sola, o un móvil o Mac que recibía mensajes y lleva tres días sin actividad. Recibirás un aviso un día laborable y un recordatorio tres días laborables después.
- Una rutina cuyo último día ya ha pasado aparece en una línea del siguiente resumen matutino.

Si las notificaciones de un móvil dejan de funcionar solas, **Ajustes**, **Notificaciones** lo mantiene en la lista e indica desde cuándo no funcionan y cómo volver a activarlas.
- Fuera de tu horario laboral: no recibirás nada. Se incluirá en el resumen matutino.
- Una tarea nueva de Trabajo en un día libre esperará hasta la hora del resumen del siguiente día laborable. La tarea indica cuándo te llegará, por ejemplo: Notificación lun, 2 nov · 08:30.

Los avances y las modificaciones no generan notificaciones. Si aparece un resultado más reciente en una tarea que aún no has visto, se actualizará sin enviarte otra notificación. Si llegan varias notificaciones de golpe, recibirás un solo aviso. El icono de la app muestra cuántas tareas necesitan tu atención.

## El robot levanta la mano

Estamos probando esta función y todavía no está disponible para todo el mundo. Cuando está listo un trabajo que has pedido, o se queda bloqueado por una pregunta, el robot del ordenador levanta la mano en lugar de enviar una notificación, sin hacer ruido. Al lado aparece lo que ha encontrado o la pregunta. Hace lo mismo si se trata de algo que no has pedido y no puede esperar.

El trabajo que has pedido y puede esperar también puede hacer que el robot levante la mano, pero solo durante tu horario laboral. Si no se consigue nada, queda como una línea discreta en tu lista. Lo que abras de esta forma no vuelve a aparecer en el siguiente resumen matutino, a menos que venza ese día.

**Ver** abre [Chat](main-chat.md) con la respuesta y el siguiente paso. **Más tarde** pospone la tarea dos horas. Si no haces nada, el robot baja la mano y la tarea se queda en tu lista.

Solo ocurre en el ordenador que estás usando, durante tu horario laboral, y nunca mientras estás en una conversación por voz o usando el panel. Si la pantalla está bloqueada o llena, estás compartiendo la pantalla o la app está cerrada, se aplica el método habitual. Lo mismo ocurre con una tarea cuyo texto no puede mostrarse en las notificaciones.

Como máximo, tres al día. Después, recibirás las notificaciones habituales. Si dejas pasar tres seguidas, el robot dejará de levantar la mano durante una semana.

## Botones de las notificaciones

Cada notificación tiene botones para dar el siguiente paso. En la app para móvil:

- Tarea nueva: **Hazlo**, **Posponer**, **Marcar como hecho**.
- Borrador listo: **Abrir borrador**, **Posponer**, **Marcar como hecho**.
- Resultado listo: **Abrir**, **Marcar como hecho**, **Posponer**.
- Si necesita tu respuesta, está bloqueada o requiere iniciar sesión: **Responder**, **Abrir** o **Iniciar sesión**; después, **Posponer** y **Marcar como hecho**.
- Recordatorio: **Marcar como hecho**, **Posponer**, **Abrir**.
- Si alguien aún no ha respondido: **Redactar un recordatorio**, **Posponer**, **Marcar como hecho**. En iPhone, el primer botón dice **Hazlo**.
- Resumen matutino: tócalo para abrirlo.

El navegador y Telegram muestran dos botones. En las preguntas sobre el Fleet, los botones siguen siendo **Responder una vez** y **Rechazar**.

No se envía, paga ni presenta nada desde una notificación. Los borradores siempre se abren primero para que puedas revisarlos antes de enviarlos. **Abrir borrador** muestra la tarea en tu lista con el borrador completo. **Hazlo** solo inicia el trabajo de una tarea nueva, y **Redactar un recordatorio** solo crea un borrador.

En la app para móvil, **Posponer** y **Marcar como hecho** te pedirán que desbloquees el móvil primero. En un navegador, los botones abren el panel, donde se realiza la acción. Al posponer, la tarea vuelve en dos horas o, si es un recordatorio, a la mañana siguiente.

Los correos incluyen enlaces **Abrir** y, para las tareas pendientes, **Posponer**. Solo abren el panel.

Al tocar una notificación, o **Abrir** en un correo o en Telegram, se muestra la tarea resaltada en la vista que le corresponda ahora: **Recién hecho**, **Hecho**, **Vuelve más tarde** u otra vista. Nunca se abre el chat. Si la página aún no se ha actualizado, seguirá la tarea en cuanto lo haga. Una notificación sobre algo distinto abre ese contenido: una página que ya está lista, una rutina o una conexión en la que tienes que volver a iniciar sesión.

## El resumen matutino

Lo recibirás los días laborables a la hora de **Resumen matutino**, a menos que no haya nada que contar. Si esa hora es anterior a **Lo pospuesto vuelve a las**, esperará hasta 5 minutos después para incluir las tareas que vuelven esa mañana. **Vista previa** te permite verlo sin enviarlo.

Si no puede contactarte por ningún canal, por ejemplo, porque tu ordenador aún no se ha conectado, volverá a intentarlo cada 5 minutos durante un máximo de 3 horas y dentro de tu horario laboral. El resumen de la tarde hace lo mismo.

De forma predeterminada, se envía como notificación push y por correo. Es breve y se lee de un vistazo:

- un saludo con lo más importante del día, como «Buenos días, Sam. Hay 2 respuestas listas para enviar» o, si solo hay una tarea, «Buenos días, Sam. Está lista para que la apruebes: Enviar el formulario de pedido». Solo cuentan como listas las tareas con un borrador o un resultado que aprobar. No cuenta una tarea que necesite tu respuesta primero;
- las tareas que se mencionan en el saludo, cada una con un enlace **Abrir**, y lo que vence hoy; si no hay nada que vence hoy, como máximo tres tareas;
- hasta cinco tareas que hayas añadido tú y que estén pendientes de ti, independientemente de lo que mencione el saludo;
- cuántas tareas más pueden esperar y cuánto tardarías en atenderlas a tu ritmo, por ejemplo, «Hay 12 tareas más que pueden esperar. Tardarás unos 5 min en resolverlas». El tiempo no incluye las tareas que esperan una respuesta tuya. Tampoco se cuentan hasta que requieran tu atención las tareas que vencen hoy pero están pospuestas para más tarde, ni las que The Machine aún está gestionando. El recuento coincide con las tareas pendientes de tu lista.
- tus reuniones, en una sola línea.

**Abrir** muestra la tarea resaltada en tu lista, aunque esté hecha o pospuesta. Al abrir una promesa, se muestra su tarea o, si todavía no tiene una, su propia página.

La notificación push muestra lo mismo, sin enlaces. Tócala o pulsa el enlace al final del correo para volver a leer este resumen en **Tareas**. En Telegram llega con un saludo y una frase de despedida, y debajo aparece **Abrir**, que hace lo mismo.

### Como un relato

Estamos probando esta función y todavía no está disponible para todo el mundo. Si activas **Escríbelo como un relato** en **Ajustes**, **Notificaciones**, debajo de **Resumen matutino**, el resumen que abras en **Tareas** empezará con un breve relato de tu día: las una o dos cosas más importantes y por qué, qué ha cambiado desde tu último día laborable y qué viene después. Cada elemento que mencione incluirá un enlace.

No lo menciona todo. Debajo aparece la lista habitual, y las notificaciones y los correos siguen igual.

**Trabajo** y **Personal** tienen cada uno su propia sección, formada solo por sus propios elementos. Así, **Copiar Trabajo** nunca incluirá nada de Personal. Si aplicas el filtro **Trabajo** o **Personal**, solo verás esa sección y podrás copiarla.

**Escuchar** lo lee en voz alta con la voz del dispositivo, así que no se envía a ningún sitio. **Detener** para la lectura. Si el dispositivo no tiene una voz para tu idioma, no aparecerá el botón.

Tu Machine comprueba cada frase con las tareas y reuniones a las que se refiere, y omite las que no se sostienen. Si queda muy poco o el relato no está listo a tiempo, recibirás el resumen sin él. Lo mismo ocurre si solo hay una cosa que contar y cuando [Prudente](security-levels.md) o **Texto en las notificaciones** ocultan el texto de las tareas.

## El resumen de la tarde

Lo recibirás una vez en los días laborables, a la hora indicada en **Horario laboral**. De forma predeterminada, llega 15 minutos antes de **Hasta**, por los canales que hayas elegido en su fila. Solo lo recibirás los días en que hayas estado presente: has usado el panel o has elegido qué hacer con una tarea desde allí, en Telegram, en el chat o por voz. Si ese día no has completado ninguna tarea ni asistido a ninguna reunión, no recibirás el resumen.

Empieza con un recuento del día, como «Buenas tardes, Sam. Has completado 4 tareas hoy», y después incluye una sección de **Trabajo** y otra de **Personal**. Si una sección no tiene contenido, no aparece. Los avisos sobre tu Machine no se incluyen en ninguna de las dos. Cada sección incluye:

- **Hecho hoy**: hasta tres tareas que hayas completado tú o tu Machine, después «y 12 más» y las reuniones del día, como «3 reuniones más: Llamada sobre precios y 2 más»;
- **Pendiente para mañana** (o para el siguiente día laborable, si es viernes): las primeras reuniones y lo que vence.

Al final, indica cuántas tareas aún necesitan tu atención. Toca la notificación push o pulsa el enlace al final del correo para volver a leerlo, con las opciones **Copiar Trabajo** y **Copiar Personal**. Para dejar de recibirlo, desactiva su fila.

## Privacidad

Las notificaciones push van directamente desde tu Machine hasta tu dispositivo y se cifran para ese dispositivo. El correo pasa por el servidor de correo de The Machine y tu proveedor de correo. Si [Modo cuidadoso](security-levels.md) oculta el texto de las tareas en las notificaciones, los correos solo incluyen recuentos. Desactiva **Correo** en un tipo de notificación para que no llegue por correo.

Activa las notificaciones push de un dispositivo en **Este dispositivo** o consulta [Instalar la app](phone-app.md). La [app móvil](mobile-app.md) envía una notificación sencilla a través de Apple o Google y luego le pide a tu Machine el título y el siguiente paso.
