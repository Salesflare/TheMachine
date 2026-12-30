---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta y con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: fa6e650f133e1c9e
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y, en una sola línea, di qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, haz una lista de los correos que aún tengo que contestar». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecutará a las 8:00. La hora es la del reloj de tu Machine. La primera vez que se ejecuta, recibe un nombre corto.

Al principio, **Añadir** ejecuta una prueba para que veas el resultado antes de conservar la rutina. No se envía ni se guarda nada. Después, **Añadir** la deja activa y funcionando con la frecuencia que hayas elegido, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Pedir una rutina en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), solo tienes que pedir algo como «¿podemos repetir esto cada semana?», «no pierdas esto de vista» o «haz esto cada primer lunes hasta el 15 de junio». Se activa enseguida, sin una ejecución de prueba, y el chat muestra su nombre, la frecuencia y la próxima ejecución, con **Abrir** y **Cambiar**.

Las rutinas que pides desde una tarea se basan en ella: cada ejecución lee el resultado de esa tarea y a quién ya has escrito, para que nadie reciba el mismo mensaje dos veces. La tarea muestra «Se repite cada miércoles», también cuando ya está hecha. Tócala para abrir la rutina.

Si una ejecución tiene mensajes que redactar, hasta tres se muestran en una sola tarea, listos para que los leas y pulses **Enviar**. No se envía nada por su cuenta. Si el resultado no incluye un mensaje, recibirás una notificación. Si no encuentra nada nuevo, no hará ruido.

Pregúntale por las rutinas de la misma manera: «¿qué haces por mí cada semana?», «ponla a las 9», «paúsala», «ejecútala ahora» o «deja de repetirla». Si una respuesta dice que algo está programado, es así: The Machine comprueba la respuesta con tus rutinas antes de que la veas.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», luego indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara un mensaje de seguimiento». Puedes añadir una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba es **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. Si la bandeja de entrada tiene mucha actividad, comprueba los últimos cientos de mensajes e indica hasta qué fecha ha llegado. Si los mensajes empiezan más tarde, por ejemplo, porque acabas de conectar un buzón, indica desde cuándo. **Probar con el historial** en la tarjeta vuelve a hacer la prueba. La tarjeta muestra **Cuándo** y qué ocurre, en vez de la frecuencia.

**Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que ha encontrado y muestra el resultado, lo que leyó y lo que dejó fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta manera, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta muestra el nombre de la habilidad.

Revisa el correo y los chats, a menos que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que llega al principio al conectar una cuenta nueva, tus propios mensajes ni nada creado por The Machine, como un borrador de una rutina.

Cada ejecución se mantiene en el área de los mensajes que la activaron: solo lee los mensajes de esa área y solo usa lo que The Machine ha aprendido en ella. Sus borradores quedan en una tarea, como los de cualquier otra rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo envió y en qué área está. Solo si tus palabras requieren interpretar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos por lotes y con un límite diario, para que no cueste mucho.

Los mensajes de una misma conversación inician una sola ejecución, y una conversación que ya ha iniciado una no inicia otra durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. Una respuesta nueva de un cliente en una conversación de Intercom cuenta como un mensaje nuevo y el modelo pequeño la lee.

Si una ejecución aún está en curso, los mensajes nuevos de su conversación se añaden a ella. Si llegan mensajes de varias conversaciones a la vez, cada una inicia su propia ejecución, una detrás de otra.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. **Cambiar cuándo** ofrece las opciones Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta muestra En pausa por hoy y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, la rutina se reanuda enseguida.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que revisa el modelo pequeño, tu presupuesto de uso y el presupuesto diario de uso de cada rutina. Cuando se agota el presupuesto de una rutina, se pausa hasta mañana.

**Cambiar cuándo** alterna entre una frecuencia y las indicaciones que empiezan por «cada vez que…». **Pausar** hace que deje de revisar mensajes. Al pulsar **Reanudar**, vuelve a ejecutarse a partir de los próximos mensajes.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos, ¿Qué cambió? y Descubrimientos una vez por semana, y Suscripciones y pruebas una vez al mes). Su tarjeta muestra las indicaciones, como en cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Está en fase de prueba, así que puede que aún no la tengas: en una Machine nueva, Cumpleaños, Suscripciones y pruebas y Descubrimientos pueden estar activadas desde el principio. Cada una se activa por su cuenta cuando hay algo que hacer: un cumpleaños que conoce, cargos en tus correos antiguos o algo que buscar y una IA que pueda buscar en la web.

La tarjeta de una rutina que se haya activado por su cuenta indica **The Machine ha activado esto por ti**, y su primera tarea incluye **Desactivar**. Una rutina que hayas tenido alguna vez, pausada o detenida, nunca vuelve a activarse por su cuenta.

Si has conectado GitHub o Stripe, la lista empieza con un ejemplo de rutina que se ejecuta cuando ocurre algo:

- «Cada vez que falle una comprobación en main en GitHub, dime qué se ha roto y por qué»
- «Cada vez que falle un pago de Stripe, redacta un correo amable para el cliente»

**Añadir** muestra primero la prueba con el historial. Al pulsar **Añadir** ahí, se guarda la rutina. Lo que te cuenta aparece en su tarjeta y en una notificación. Si hay un borrador, queda en una tarea. El ejemplo desaparece cuando se ejecuta una rutina tuya en ese servicio.

Si recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), encima de tus tareas aparece una línea que indica cuántos han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera si durante una semana has movido manualmente 5 correos o más a spam. **Activar** la añade igual que **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecerse una plantilla que ya tuvieras.

**Limpieza de newsletters** crea una tarea por área, trabajo y personal, con los newsletters del día anterior. Cada uno incluye **Mantener** o **Darse de baja**. Para darse de baja, usa el enlace de un clic de la lista o, si está habilitado el envío, envía un correo desde tu dirección. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si hay que iniciar sesión, resolver un captcha o elegir opciones, tendrás que hacerlo tú. La fila indica el motivo e incluye **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, di «Esta lista no necesita generar tareas» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos recibidos a través de una dirección de grupo, como un grupo de Google Groups, aparecen bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no tiene su propio enlace para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** comprueba cada hora si ha llegado correo de remitentes desconocidos que haya pasado el filtro de spam. Los mensajes que parecen spam esperan en una tarea. Elige **Spam** o **No es spam**: Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. Los mensajes nuevos se añaden a la misma tarea mientras siga abierta. Si ya marcaste antes a un remitente como spam, la opción **Spam** ya estará seleccionada.

La función que mueve el spam automáticamente aún se está probando, así que puede que todavía no la tengas. Si está disponible, el spam evidente se mueve a la carpeta de spam sin preguntarte (Correo no deseado en Outlook): promociones enviadas a todo el mundo, estafas, phishing, facturas falsas y mensajes de remitentes que ya hayas marcado como spam en ese buzón. No se elimina nada. Nunca se mueve el correo de alguien que conozcas ni el que llegue a través de una lista o un grupo.

Los mensajes que podrían interesarte esperan en la tarea, cada uno con una breve explicación: algo de tu sector, prensa, un evento o un mensaje real que alguien haya escrito para ti.

Los mensajes que haya movido aparecen en la tarjeta de la rutina, en **Movido a spam**, del más reciente al más antiguo, durante 30 días. Se muestra quién lo envió, el asunto y el motivo. **No es spam** lo devuelve a la bandeja de entrada y evita que se vuelvan a mover mensajes de ese remitente. Si lo sacas de spam desde tu buzón, ocurre lo mismo. Después de pulsar **No es spam**, vuelve a preguntarte por ese tipo de correo durante una semana.

Mueve un máximo de 25 correos al día y añade el resto a la tarea. No envía notificaciones. El resumen de la mañana indica en una línea cuántos ha movido.

Una cuenta de Gmail conectada en modo de solo lectura, como en una Machine alojada, no puede mover mensajes a spam. En ese caso, los mensajes de spam aparecen en la tarea: **Spam** ofrece un enlace para marcarlos en Gmail y The Machine deja de preguntarte por ese remitente. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Un remitente es desconocido si nunca le has escrito. «Re:» solo cuenta como una conversación si has escrito en ese hilo. Los mensajes recibidos a través de una dirección de grupo, como un grupo de Google Groups, se cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverá a preguntarte por los remitentes que hayas marcado como **No es spam**, ni volverá a mover sus mensajes en ese buzón. Lo que hayas movido a spam por tu cuenta también le ayuda a detectar mensajes similares.

**Spam** mueve solo ese correo, nunca el resto de la conversación. El correo que llega a través de un grupo o una lista de distribución se revisa de nuevo cada vez.

Nada cambia en una tarea de limpieza hasta que lo confirmes ahí o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá sin leer y no cambiará nada. Al abrir un newsletter, se cargan sus imágenes. Desde Limpieza de spam, las imágenes web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no llegan newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

### Limpieza de la bandeja de entrada

Está en fase de prueba, así que puede que aún no la tengas. Sustituye Limpieza de newsletters y Limpieza de spam: una rutina y una tarea para todos tus buzones. La tarea aparece en Personal y cada fila indica **Trabajo** o **Personal**.

La tarjeta tiene cuatro opciones: **Marcar como spam**, **Darse de baja de newsletters**, **Archivar lo que no requiere atención** y **Leer, resumir y después archivar**. Al añadirla, todas están activadas menos la última. Si un buzón es de solo lectura, la opción lo indica: tendrás que marcar el spam tú mismo y no se archivará nada.

Todas las filas se incluyen en la limpieza, a menos que pulses **Mantener**. Cada fila indica por qué aparece, por ejemplo: «No lo has abierto nunca, 12 este mes». Si sueles abrir un newsletter, aparecerá con **Mantener** seleccionado. Toca una fila para leer el correo. En los mensajes de spam, las imágenes web no se cargan.

Si **Marcar como spam** está activado, el spam evidente puede moverse automáticamente a la carpeta de spam, como ocurre con Limpieza de spam. La tarjeta muestra cada mensaje durante 30 días, con la opción **No es spam** para devolverlo. En la tarea solo aparecen los mensajes que podrían ser spam, pero no está claro.

El resto espera hasta que pulses **Limpiar**. **Deshacer** lo devuelve todo durante un día, excepto una baja: esa es definitiva. Los nuevos mensajes se añaden a la misma tarea mientras siga abierta. Muestra hasta 25 filas; después aparecen las demás.

**Archivar lo que no requiere atención** sugiere newsletters y correos automáticos que no has leído en 3 días y que proceden de remitentes cuyos correos casi nunca abres. Nunca incluye correos de alguien que conozcas ni mensajes destacados. También excluye los que parecen facturas, avisos de seguridad, reservas o preguntas.

**Leer, resumir y después archivar** sirve para los newsletters que sueles leer, pero aún no has podido leer: como máximo 8 al día, cada uno resumido en dos líneas en la tarea.

Una conversación con algo pendiente se queda en la bandeja de entrada: otra tarea, una promesa, una respuesta que aún tienes que enviar o un mensaje más reciente que no has visto. Justo antes de archivarla, vuelve a comprobarlo. Si la deja en la bandeja de entrada, la fila lo indica.

Si pulsas **Mantener** en un mensaje de spam o un newsletter, ese remitente no volverá a aparecer como sugerencia. Para archivar, ocurre después de la tercera vez.

Si tenías Limpieza de newsletters o Limpieza de spam, se trasladan automáticamente, con solo sus propias opciones activadas. Se mantienen las decisiones que tomaste sobre los remitentes y las rutinas pausadas siguen pausadas. Si cambiaste las indicaciones de una rutina, se mantiene tal cual y su tarjeta muestra **Mover a Limpieza de la bandeja de entrada**.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado e incluye **Marcar como hecha**.

**Resumen diario** elige los pocos artículos de newsletters que merecen la pena, una vez al día, y los reúne en una tarea. Cada uno incluye una línea que explica por qué te interesa. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos ni mensajes de remitentes de los que te hayas dado de baja, y tampoco contenido que ya hayas leído. Si no hay nada que destaque, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, destacas o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina uno con × o añade los tuyos. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo reemplaza al que esté abierto. Nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo, y hace una pregunta breve a tu IA sobre ellos, con un límite diario, para que no cueste mucho. **Cambiar cuándo** permite elegir la hora. Si cambias las indicaciones, se ejecutará como cualquier rutina y las seguirá.

**Cumpleaños** crea una tarea por cada contacto cercano que cumpla años hoy: personas a las que escribes personalmente, como amistades, familiares y contactos habituales. Cada tarea incluye una felicitación breve, redactada donde sueles hablar con esa persona, como en su chat de WhatsApp o en el hilo de correo, y en su idioma. Solo se envía cuando tú lo haces. No se crea ninguna tarea para quien ya hayas felicitado ese día.

Los cumpleaños pueden venir de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine alojada por ti y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado muestra **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine la abrirá en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y cuáles coinciden con personas de tu Graph por nombre y apellido. Si un nombre coincide con más de una persona, se omitirá y aparecerá en la lista.

Solo **Guardar** conserva los datos en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si aún no tiene una foto. Los cumpleaños y las fotos que añadas ahí se mantienen, y nunca se reemplaza una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión ahí. Una vez dentro, leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

También se cuentan las amistades que no están en tu Graph, y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de guardar. Cada una se añade con su nombre y cumpleaños, y nunca se comparte con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien de tu Graph y los de personas que hayas eliminado de forma permanente. Los recordatorios de cumpleaños siguen apareciendo solo para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobra de nuevo y si termina una prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no crea una tarea. Si tienes [Papeleo](admin.md) activado, también las incluye en su lista.

Elige **Mantener** o **Dar de baja** para cada una. No volverá a preguntarte por las que conserves, a menos que cambie su precio. **Dar de baja** te lleva a la página para cancelarla o crea un borrador para pedir la cancelación, que solo se envía cuando tú lo haces. Entre ejecuciones, comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y crea una tarea si es así.

Para que la cancelación se haga en la web del servicio, por ejemplo, para cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y te pide confirmación para cualquier cosa que vaya más allá de lo que has solicitado (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando hay un motivo real. En la tarjeta, elige a quién incluir de una lista breve de personas con las que escribes personalmente, en ambas direcciones, desde hace meses. También puedes pulsar **Otra persona** para buscar a cualquier otra persona de tu Graph por nombre o dirección. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos y compañeros de trabajo no aparecen. Elimina a alguien con ×.

Solo recibirás un recordatorio si hace mucho más de lo habitual que no hablas con esa persona y hay algo concreto que decir: noticias que haya compartido, incluidas las del resumen de su página, una promesa pendiente o un mensaje que nunca contestaste.

Si la noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día junto con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve, redactado en el lugar donde sueles hablar con esa persona y en su idioma. Solo se envía cuando tú lo haces. Si no hay nada que decir, no se crea ninguna tarea.

Envía un máximo de dos recordatorios por semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. **No hace falta** hace que espere más tiempo antes de recordártelo para esa persona. Cada vez que lo pulses, esperará aún más.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en trabajo (lo que llega a tus cuentas de trabajo, o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, redacta el mensaje ahí.

**Hallazgos de segunda mano** supervisa una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca lo que quieras con los filtros que prefieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, que no diga “para piezas”». Cada búsqueda tiene su propia rutina, así que tendrás que volver a añadirla para la siguiente.

Cada 3 horas abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras excluidas, con código sencillo.

Para cada anuncio nuevo que cumpla los filtros, abre la página y tu IA evalúa su estado a partir de la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los que parecen buenos se reúnen en una tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el número y recibirás otra notificación, porque las buenas ofertas vuelan. Cuando la marques como hecha, el siguiente hallazgo iniciará una nueva tarea. Si una ejecución no encuentra nada bueno, no cambia nada.

La búsqueda es prudente y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación es una pregunta breve a tu IA con una foto. La primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, así que las siguientes solo incluyen novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación de robot o impide la lectura, una tarea te lo indicará e incluirá **Abrir** para verla en el navegador de The Machine. Inicia sesión o supera la comprobación tú mismo. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni supera comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reposiciones** lee las confirmaciones de pedidos de tiendas online en tu correo y detecta qué cosas compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando es probable que te toque comprar algo de nuevo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que coinciden. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto, a intervalos regulares. Por eso, una compra puntual o un intervalo inusual no crea ninguna tarea. Por ahora, lee tiendas que usan Shopify. Tu IA solo lee los nuevos correos de pedido de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el producto, se cierra la tarea abierta.

**Atar cabos** lee en paralelo tus conversaciones recientes una vez por semana y busca trabajo que solo se detecta al juntar hilos distintos. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea un máximo de cuatro tareas por semana. Cada una incluye citas de los mensajes que relaciona y un borrador o plan listo para usar. Nunca mezcla trabajo y Personal. Si la relación es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no se crea ninguna. Tampoco vuelve a relacionar hilos que ya haya relacionado. Si durante la semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada hilo una vez y vuelve a leerlo solo si llega un mensaje nuevo, así que una semana supone unas pocas preguntas breves a tu IA. **Ejecutar ahora** la ejecuta enseguida. **Pruébalo** en **Editar** muestra lo que crearía, sin generar tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los antiguos, en tu correo y en tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y más), también entre ellos: un mensaje de WhatsApp puede cambiar el sentido de un correo de hace meses. Nunca compara Trabajo con Personal. Aún no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se haya activado.

Una función que hayas publicado podría quitarle una objeción a un comprador, una recomendación podría responder a una nueva necesidad o una decisión que explicaste podría basarse en una suposición que ya no se cumple.

Una tarea explica con claridad qué ha cambiado y con respecto a qué, por ejemplo: «Ahora Acme dice que la exportación ya está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye ambos mensajes y un borrador o una comparación.

También cuenta el nuevo empleo de alguien si LinkedIn indica que ha cambiado de empresa y sus propias palabras anteriores dan un motivo para escribirle ahora, como «mi responsable no aprobó el presupuesto». Crea como máximo una tarea por semana, con un mensaje breve listo para enviar. Un cambio de empleo por sí solo no crea una tarea. Solo funciona donde se lee la sección para ponerse al día de [LinkedIn](linkedin.md#job-changes-and-birthdays).

No se envía nada automáticamente. Los mensajes para ponerse al día, aniversarios, newsletters y noticias sin cambios no generan tareas. **No hace falta** descarta ese hilo anterior, aunque llegue otra actualización. Comprueba una muestra y crea como máximo cuatro tareas por semana, así que puede que no detecte alguna coincidencia. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en la web una vez por semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada; en ese caso, no crea ninguna tarea.

Revisa por separado Trabajo y Personal, y crea una tarea discreta en cada área por cada hallazgo, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si pulsas **No hace falta** y explicas el motivo, le ayudas a afinar la búsqueda. Si hay dos hallazgos sobre un tema, los detiene. **Hazlo** en un hallazgo solo lee y redacta. Para registrarte o enviar algo, necesita tu visto bueno.

Las búsquedas solo envían palabras en inglés sencillo, palabras de los temas de tu resumen y el año actual o el siguiente, como «subvención de innovación para pequeña empresa de software». Se excluyen todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las palabras afina lo que busca, pero sigue usando su propio código y no cambia lo que puede enviar una búsqueda.

Si no puede buscar, la tarjeta lo indica y explica qué tienes que activar: una IA que pueda buscar en la web o **Buscar contactos de trabajo** en **Ajustes**, dentro de Seguridad. Esta opción está desactivada con [Prudente](security-levels.md).

Las búsquedas usan el servicio de búsqueda web que ya tenga tu Machine: tu propia sesión de ChatGPT o Claude, o un proveedor de búsquedas que hayas configurado en OpenClaw, si tienes uno. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

La IA incluida y una clave de API no sirven para buscar. En ese caso, no se busca nada ni se usa la IA, y el resultado explica cómo activar la función.

Mientras la rutina de una plantilla conserve las indicaciones originales, se ejecuta con su propio código y no usa tu plan de IA. Por ejemplo, Limpieza de spam primero enumera con código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya elegido. Si cambias las indicaciones, se ejecutará como cualquier rutina y las seguirá.

Limpieza de newsletters y Limpieza de spam siguen creando una misma tarea, con una opción por correo. Si editas Limpieza de spam, no moverá nada por su cuenta. Si editas Cumpleaños, obtendrás el resultado y, como máximo, un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura las indicaciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (y por qué) o **No funcionó** (y por qué). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que encuentran en lo que leen o en una búsqueda, direcciones web sencillas y sitios conocidos. Nunca abren una dirección creada para transmitir lo que han leído. Solo las plantillas pueden cambiar el correo: lo que confirmes en su tarea y el spam evidente, si está activado el movimiento automático.

Si una rutina debe terminar publicando o enviando un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, aparece como tarea para que lo apruebes. Una prueba solo lo muestra.

El nombre indica de qué trata y dónde se publica. Al pulsar **De tu rutina**, debajo del nombre, se abre la rutina. El botón indica el paso, por ejemplo, **Preparar publicación**. Ese paso prepara el contenido, pero no publica nada. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se publicará, por ejemplo, Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, según lo que haga la rutina. Solo se leen completas las que encajan. El resultado las indica en **Usado:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se contrae y muestra una vista previa breve. Pulsa **Mostrar más** o tócalo para abrirlo.

Cada ejecución conoce el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución satisfactoria, tu Machine puede escribir una receta para las partes de la lectura que siempre son iguales, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero las lee con código sencillo. Después, la IA selecciona lo que importa y lo redacta con menos tokens. La receta solo lee. Si deja de funcionar, la rutina lee por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada o ocupada, no acumula las ejecuciones que se haya perdido: ejecuta una sola vez la más reciente. Cada fecha se ejecuta una vez, también después de reiniciar.

La rutina empieza aproximadamente un minuto después de la hora programada. Si coinciden dos, se ejecutan una detrás de otra. Si queda poco uso en tu plan de IA, todas esperan, como el resto del trabajo en segundo plano.

En un ordenador pequeño con OpenClaw, una rutina puede esperar hasta media hora a que termine una comprobación de tus mensajes.

**Ejecutar ahora** la ejecuta enseguida, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando esté listo. Si una ejecución se bloquea o no puede empezar ese día, aparece como fallida y se vuelve a intentar en la siguiente ejecución.

Si una ejecución se interrumpe por un reinicio, una desconexión o un servicio de IA demasiado ocupado, tu Machine vuelve a intentarlo ese mismo día: al cabo de 1, 10, 30 y 120 minutos, y cuando tu plan de IA tenga capacidad. La tarjeta indica cuándo. Sigue contando como la única ejecución de esa fecha, así que nunca recibirás dos resultados. ¿No quieres esperar? Pulsa **Ejecutar ahora**.

Si sigue sin funcionar o ya ha terminado el día, la tarjeta explica el motivo. Pulsa **Ejecutar ahora** (o **Ejecutar de nuevo** en una rutina que se activa cuando ocurre algo) para volver a ejecutarla.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La hora de ejecución y los resultados anteriores se mantienen. **Cambiar cuándo** permite elegir otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado ahí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. Lo que no se haya ejecutado durante la pausa no se recupera después. **Detener** pone fin a la rutina de forma permanente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si pulsas **Pedir cambios** en la tarea de una rutina, o escribes en su chat, y la nota se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como debajo de la respuesta en el chat. Te muestra qué cambiaría en las indicaciones de la rutina. La rutina solo cambia si pulsas **Cambiarla**. **Dejarla así** la mantiene igual. Si solo quieres corregir ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas scripts: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, una rutina también puede ejecutar tus propios comandos en tu Machine. En el menú ⋯, elige **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta un comando primero, en su carpeta (la carpeta personal si no indicas ninguna) y durante el tiempo máximo especificado en segundos. Lo que muestre se envía a la ejecución para que trabaje con ello. Si no hay indicaciones, lo que muestre será el resultado.

Después de dos ejecuciones que fallen de la misma manera, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si detecta algo, te lo indica una vez y espera. Abre la rutina para solucionarlo. Las ejecuciones automáticas se reanudan cuando la configuración vuelve a funcionar. Una rutina que hayas pausado seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Un comando de Consultar datos que falle se muestra de la misma manera.

Cada comando debe ocupar una sola línea y se ejecuta sin shell: no admite tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Tanto las pruebas como **Pruébalo** ejecutan también Consultar datos y lo indican. Aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee (nunca los cambia) y ofrece como rutinas los que encajan, en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hiciste al trabajo y excluye lo que envió o publicó. Si un trabajo ejecutaba un script o leía datos recopilados por un trabajo con script, lo añade como Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** evita que vuelva a preguntar por ese trabajo. Si el trabajo te recordaba que tenías que hacer algo, aparece como una sugerencia de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo** en el menú ⋯. **Ejecutar de nuevo** la ejecuta ahora con las indicaciones actuales para que puedas ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por cada toque y el nuevo resultado reemplaza al anterior.

Si el chat de una tarea creó antes uno de estos trabajos para ti, también se ofrece en **Sugerido**, con un enlace a esa tarea. Al pulsar **Añadir**, se desactiva el trabajo antiguo en el mismo paso para que no se ejecute dos veces.

Puede haber hasta tres sugerencias adicionales a la vez. Después de una semana de ejecuciones satisfactorias, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos trabajos activos.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» cada lunes;
- un correo que envías con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben todas las semanas;
- correos que reenvías de uno en uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja. Un resumen semanal le ahorra esos reenvíos;
- la misma solicitud a la que respondes con cierta frecuencia, como aprobar cada mes algo para la misma persona.

Cada sugerencia explica lo que ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». También se ha ejecutado una vez para que puedas ver un resultado real. Por ejemplo, podrías crear un resumen para tu equipo, una nota antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere cosas específicas para ti y claramente útiles: un resumen de noticias solo incluiría tus propios newsletters, nunca noticias genéricas. Si no encuentra nada que encaje, no hace ninguna sugerencia.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva por semana, sin enviarte una notificación. Si pulsas **No, gracias**, no volverá a mostrar esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si cierras una tarea con frecuencia, se ofrece como tarea periódica.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, aunque todavía tengas que aprobar el borrador. Si lo pides en un chat, elegirá la opción adecuada. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades se han quedado paradas».
