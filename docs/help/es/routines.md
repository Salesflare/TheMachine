---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace sola con cierta frecuencia, como un resumen de tus oportunidades abiertas los lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: aa968314cfad718c
---
## Crea una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, enumera los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre breve.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de conservar la rutina. No se envía ni se guarda nada. Después, **Añadir** la mantiene con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes anteriores en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían iniciado, pero no ejecuta nada. Si la bandeja de entrada tiene mucha actividad, comprueba los últimos cientos de mensajes e indica hasta qué fecha ha llegado. Si tus mensajes empiezan más tarde, como cuando acabas de conectar un buzón, indica desde cuándo. Puedes volver a hacerlo con **Probar con el historial** en la tarjeta. En lugar de una frecuencia, la tarjeta muestra **Cuándo** y qué ocurre.

Después, **Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala en **Ejecutar cuando…** dentro de Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

La rutina revisa el correo y los chats, a menos que especifiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esos remitentes. Indica una empresa, Trabajo o Personal para ceñirte a ese ámbito.

Solo revisa los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que se importa al conectar una cuenta nueva, tus propios mensajes ni nada creado por The Machine, como el borrador de una rutina.

Cada ejecución se limita al ámbito de los mensajes que la han iniciado: solo lee los mensajes de ese ámbito y solo usa lo que The Machine ha aprendido en él. Los borradores quedan en una tarea para que los revises, como en cualquier otra rutina.

Primero se hacen comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su ámbito. Solo cuando tus instrucciones requieren una valoración, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos en lotes y con un límite diario, para reducir el coste.

Los mensajes de una conversación inician una sola ejecución. Una conversación que ya ha iniciado una ejecución no inicia otra durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en los canales, cada hilo cuenta por separado. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño lee esa respuesta. Si hay una ejecución en curso, se incorporan los mensajes nuevos.

La tarjeta indica cuántas ejecuciones puede iniciar al día: hasta 50, a menos que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta muestra En pausa por hoy y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, la rutina se reanuda al momento.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta el día siguiente.

**Cambiar cuándo** permite alternar entre una frecuencia y las instrucciones «cada vez que...». **Pausar** impide que revise mensajes. Al pulsar **Reanudar**, vuelve a ejecutarse con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta una vez al momento y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos, ¿Qué cambió? y Descubrimientos una vez a la semana, Suscripciones y pruebas una vez al mes). La tarjeta muestra sus instrucciones, como en cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Cuando llegan muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

La Limpieza de spam se ofrece de la misma forma si en una semana has movido manualmente 5 o más correos a spam. **Activar** la añade como lo haría **Añadir** aquí. Si eliges **No, gracias**, no volverá a ofrecerse. Tampoco se ofrece de nuevo una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por ámbito (trabajo y personal) con los boletines del último día. En cada uno puedes elegir **Mantener** o **Darse de baja**. Para darte de baja, se usa el enlace de un clic de la lista o, si el envío está activado, se envía un correo desde tu dirección. De lo contrario, The Machine se da de baja en la página de la lista, desde su propio navegador. Si tienes que iniciar sesión, pasar un captcha o elegir opciones, tendrás que hacerlo tú. La fila explica el motivo y muestra **Abrir página de baja**.

Si solo quieres dejar de crear tareas para una lista, pero conservar sus correos, escribe «No hace falta crear tareas con los correos de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los mensajes recibidos a través de una dirección de grupo, como Google Group, aparecen bajo el nombre de quien los escribió. Nunca se cancela tu suscripción al grupo. Si el remitente no tiene su propio enlace para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con correos de remitentes desconocidos que parecen spam. En cada uno puedes elegir **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya está ahí cuando lo revisas. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover los correos a spam. En ese caso, **Spam** muestra un enlace para marcar el mensaje en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como parte de una conversación en un hilo en el que hayas escrito. Los correos recibidos a través de una dirección de grupo, como Google Group, cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverán a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en el buzón, vuelve a enviar un correo a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con tocar una vez para confirmarlo.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos enviados a través de un grupo o una lista de correo se revisan desde cero cada vez. Los correos que hayas movido tú a spam también ayudan a detectar otros similares.

Nada cambia hasta que lo confirmas en la tarea o respondes que sí en [Hablar](talk-live.md). Toca el nombre de un remitente para leer primero el correo: seguirá como no leído y no cambiará nada. Puedes leer un boletín mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes externas no se cargan, así que el remitente no puede saber que lo has abierto.

No volverán a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no llegan boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** selecciona una vez al día, en una sola tarea, los pocos fragmentos de boletines que merecen tu atención. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye boletines, nunca mensajes de otras personas, recibos ni mensajes de remitentes de los que te hayas dado de baja. Tampoco incluye nada que ya hayas leído. Si no hay nada destacable, no se crea ninguna tarea.

Aprende qué te interesa según lo que abres, destacas o archivas sin leer, y según lo que elijas en **Más como esto** y **Menos como esto** para cada selección. Los temas que tiene en cuenta aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina uno con × o añade los tuyos. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el inicio de cada boletín nuevo, y hace a tu IA una pregunta breve sobre ellos, con un límite diario para reducir el coste. **Cambiar cuándo** permite cambiar la hora. Cuando cambias las instrucciones, la rutina se ejecuta como cualquier otra, siguiendo lo que hayas escrito.

**Cumpleaños** crea una tarea por cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve, redactado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando lo envías tú. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños y el calendario Cumpleaños de Google, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autogestionada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado muestra **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine la abrirá en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por su nombre y apellido. Si hay más de una persona con el mismo nombre, se omite y se muestra en una lista.

Solo **Guardar** los conserva en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si aún no tiene una foto. El cumpleaños o la foto que añadas ahí se conservan, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

The Machine no vuelve a leer la página por su cuenta. Para hacerlo, usa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión. Cuando hayas iniciado sesión, The Machine leerá la página por su cuenta. Nunca inicia sesión por ti.

Se cuenta a las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de pulsar Guardar: cada una con su nombre y cumpleaños, sin compartirlas nunca con un Fleet de trabajo. Se omite a quien ya tenga el mismo nombre que alguien de tu Graph o a quien hayas eliminado de forma permanente. Los recordatorios de cumpleaños siguen siendo solo para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una sola tarea: cuánto cuesta cada una, cuándo se cobra de nuevo y un aviso si termina una prueba o sube el precio. Solo se muestran las que puede identificar con seguridad. Si no encuentra ninguna, no se crea una tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que conserves, a menos que cambie el precio. **Cancelar** te lleva a la página para cancelarla o crea un borrador para pedir la cancelación, que solo se envía cuando lo envías tú. Entre una ejecución y otra, comprueba cada día las suscripciones y crea una tarea si una prueba o renovación se cobra en los próximos 7 días.

Si quieres que cancele la suscripción en la página, por ejemplo para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier cosa que exceda lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo de verdad. En la tarjeta, elige a quién incluir de una lista breve de personas con las que llevas meses escribiéndote tú, en ambos sentidos. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos de trabajo y compañeros no aparecen. Elimina a alguien con ×.

Recibirás un recordatorio solo cuando lleves mucho más tiempo del habitual sin hablar con esa persona y haya algo concreto que decir: novedades que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca hayas respondido.

Si una novedad tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de esa fecha, junto con los mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve, redactado en el lugar donde sueles hablar con esa persona y en su idioma. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios a la semana y uno al mes por persona. No se envía ninguno a alguien con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que espere más tiempo antes de volver a sugerir a esa persona, y cada vez esperará aún más.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, el borrador se prepara ahí.

**Hallazgos de segunda mano** sigue búsquedas en sitios de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda en el sitio con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que añadir otra para la siguiente.

Cada 3 horas, The Machine abre la búsqueda en su propio navegador y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido con código sencillo.

Abre cada anuncio nuevo que cumpla los criterios y tu IA valora su estado a partir de la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los anuncios que parecen buenos aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración breve. Toca uno para abrirlo en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el contador y recibirás otra notificación, porque las buenas ofertas duran poco. Cuando marques la tarea como hecha, el siguiente hallazgo iniciará otra. Si una búsqueda no encuentra nada interesante, no cambia nada.

La rutina limita el uso para reducir el coste: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación es una pregunta breve para tu IA con una foto. La primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, para que las siguientes solo incluyan novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará y mostrará **Abrir** para verlo en el navegador de The Machine. Inicia sesión o completa la comprobación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti. Tampoco se pone en contacto con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite añadir una dirección o filtros nuevos. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que llegan a tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede confirmar que ha encontrado el producto adecuado. Si no, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita encontrar al menos tres pedidos del mismo artículo a intervalos regulares, así que una compra puntual o un intervalo inusual no generan una tarea. De momento, solo lee los pedidos de tiendas que funcionan con Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** revisa tus hilos recientes en paralelo una vez a la semana para encontrar tareas que solo se detectan al combinar hilos distintos. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que relaciona y ofrece un borrador o un plan listo para usar. Nunca mezcla Trabajo y Personal. Si la relación es débil, la fecha ya ha pasado o la tarea ya está cubierta, no crea ninguna. Tampoco vuelve a relacionar hilos que ya haya unido. Si no encuentra nada claro en una semana, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo si llega un mensaje nuevo, así que cada semana solo hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia al momento. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** compara los mensajes nuevos con los anteriores cada semana, en tus correos y chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre servicios. Por ejemplo, un mensaje de WhatsApp puede cambiar lo que decía un correo de hace meses. Nunca compara Trabajo con Personal. Aún no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se haya activado.

Una función que hayas lanzado podría despejar las dudas de un comprador, una recomendación podría responder a una nueva necesidad o una decisión que explicaste podría basarse en algo que ya no se cumple.

La tarea explica claramente qué ha cambiado y respecto a qué, por ejemplo: «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye los dos mensajes y un borrador o una comparación.

Nada se envía automáticamente. Los mensajes para saber qué tal estás, los aniversarios, los boletines y las noticias sin cambios no generan tareas. **No hace falta** descarta ese hilo anterior, aunque llegue otra actualización. Se comprueba una muestra y se crean como máximo cuatro tareas a la semana, así que puede que no detecte algo. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana algo que pueda influir en lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para resolver un problema de tus tareas. Se basa en tus proyectos, las tareas que lleven días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es normal que no encuentre nada. En ese caso, no se crea ninguna tarea.

Trabajo y Personal se revisan por separado. Cada hallazgo crea una tarea discreta en el ámbito correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si indicas el motivo al pulsar **No hace falta**, la búsqueda se ajusta. Dos hallazgos sobre un mismo tema hacen que deje de buscarlo. **Hazlo** en un hallazgo solo lee y prepara un borrador. Registrarte o enviar algo requiere tu visto bueno.

Las búsquedas solo envían palabras en inglés sencillo, palabras de los temas de tu resumen y el año actual o el siguiente, como «small software firm innovation grant». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, se ajusta lo que busca, pero la rutina sigue usando su propio código y eso nunca cambia lo que puede enviar una búsqueda.

Las búsquedas usan el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene cuando lo alcanza.

Mientras la rutina de una plantilla conserve sus instrucciones originales, se ejecuta con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero detecta con código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas. Si cambias el nombre, se conserva este funcionamiento. Cuando cambias las instrucciones, la rutina se ejecuta como cualquier otra, siguiendo lo que hayas escrito.

Limpieza de newsletters y Limpieza de spam siguen creando una misma tarea con una opción por correo. Si editas Cumpleaños, el resultado incluye como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura las instrucciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como un fallo, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Solo abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones sencillas de páginas y sitios conocidos. Nunca abren direcciones creadas para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si el trabajo de una rutina termina con una publicación o un mensaje, completa todos los pasos anteriores y muestra el borrador, como **Se publicaría en X:**. Después de una ejecución real, lo recibes como una tarea para aprobar. Una prueba solo lo muestra.

El nombre indica de qué trata y adónde va. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara la publicación, pero no publica nada. Puedes publicarla desde el resultado. Si The Machine no puede publicarla por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el ámbito de la cuenta desde la que se enviará, por ejemplo, Trabajo para la cuenta de X de tu empresa. Así no te pide que la cambies de ámbito.

Una ejecución puede seguir tus [habilidades](skills.md) activadas que correspondan a lo que hace la rutina. Solo lee íntegramente las que encajan. El resultado las indica en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas están en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se pliegan y muestran una vista previa breve. **Mostrar más** o tocar el resultado lo abre.

Cada ejecución recuerda el último resultado para poder indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para automatizar las lecturas que se repiten, como los correos o cambios de GitHub que debe revisar. Las siguientes ejecuciones los leen primero con código sencillo. Después, la IA selecciona lo importante y lo redacta usando menos tokens. La receta solo lee. Si deja de funcionar, la ejecución vuelve a leer por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, dentro del menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta una vez la más reciente. Cada fecha se ejecuta una vez, también después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la inicia al momento, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando está listo. Si una ejecución se atasca o no puede iniciarse ese día, aparecerá como fallida y volverá a intentarlo en la siguiente ejecución.

## Cambia la rutina o detenla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite escribir una frecuencia nueva con tus propias palabras, como «de lunes a viernes a las 8». Ambas opciones tienen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado ahí. La rutina se mantiene sin cambios hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa esperan debajo de tus rutinas, en **En pausa**. Las ejecuciones que no se hayan hecho durante la pausa no se ejecutan después. **Detener** pone fin a una rutina de forma permanente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en una tarea de una rutina o escribes en su chat, y tu nota se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones de la rutina. La rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene sin cambios. Si solo corriges ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas escribir un script. Explica con tus propias palabras qué debe hacer la rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta, o en tu carpeta personal si no se indica ninguna, durante el número máximo de segundos establecido. Lo que imprima se pasa a la ejecución para que trabaje con ello. Si no hay instrucciones, lo que imprima será el resultado.

Si dos ejecuciones fallan de la misma forma, tu Machine comprueba si hay una habilidad desactivada, si falta un comando o una carpeta o no se puede acceder a ellos, o si falta una página de búsqueda. Si encuentra uno de estos problemas, te lo indica una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudan cuando vuelve a funcionar la configuración. Si habías pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no pausan una rutina. **Pruébalo** no cuenta para los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando debe ocupar una sola línea y se ejecuta sin shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos e indican que lo han hecho. Aun así, no envían ni guardan nada. Las rutinas nunca envían nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y te ofrece como rutinas los que encajan, en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho en el trabajo y excluye lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía datos recopilados por un trabajo de script, lo incluye como Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** evita que vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, aparece como una sugerencia de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo** en su menú ⋯. **Ejecutar de nuevo** la ejecuta al momento con las instrucciones actuales para mostrar resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y sustituye el resultado anterior por el nuevo.

Puede haber como máximo tres sugerencias a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en funcionamiento.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y te las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca lo siguiente:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envías con regularidad, como un informe semanal a tu equipo;
- boletines y correos de actualización que llegan todas las semanas;
- un canal de Slack con mucha actividad en el que otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como los correos del colegio y las actividades extraescolares que reenvías a tu pareja. Un resumen semanal le evitaría tener que reenviarlos;
- la misma petición que respondes con regularidad, como una aprobación mensual para la misma persona.

Cada sugerencia indica lo que ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que veas un resultado real. Puede ser un resumen del equipo, una nota informativa antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere tareas específicas para ti que sean claramente útiles: un resumen de noticias se limitaría a tus propios boletines, nunca sería genérico. Si nada encaja, no se muestra ninguna sugerencia.

Busca como máximo una vez al día y muestra como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si eliges **No, gracias**, no volverá a mostrarte esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, para no mezclar Trabajo y Personal. Todo permanece en tu Machine. Si marcas una tarea como hecha con cierta frecuencia, recibirás una sugerencia de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «dime todos los viernes qué oportunidades han dejado de avanzar».
