---
title: Rutinas
area: cards
summary: Trabajo que tu Machine hace por su cuenta con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: daa701b14e5e2599
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, recibe un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina ya preparada. Se ejecuta una vez de inmediato y, después, cada mañana a las 7:30. Limpieza de spam se ejecuta cada hora, Hallazgos de segunda mano cada 3 horas y Suscripciones y pruebas una vez al mes. Su tarjeta muestra el texto, como cualquier rutina, y **Editar** permite cambiarlo o cambiar el nombre.

Cuando recibes muchos boletines y Limpieza de newsletters está desactivada, aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con las opciones **Activar** y **No, gracias**. Esto ocurre cuando recibes 25 o más en una semana, de al menos 5 remitentes.

Limpieza de spam se ofrece de la misma manera cuando has movido manualmente 5 o más correos a spam durante una semana. **Activar** la añade igual que **Añadir** en este caso. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se volverá a ofrecer una plantilla que ya tuvieras.

**Limpieza de newsletters** crea una tarea por área, Trabajo y Personal, con los boletines del último día. Cada uno incluye las opciones **Mantener** y **Darse de baja**. Para darte de baja, usa el enlace de baja con un clic de la lista o, si está activado el envío, el correo de baja enviado desde tu dirección. Si no, The Machine se da de baja en la página de la lista, desde su propio navegador. Si la página requiere iniciar sesión, resolver un captcha o elegir una opción, tendrás que hacerlo tú: la fila explica el motivo y muestra **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas, pero quieres seguir recibiendo sus correos, escribe «No hace falta crear tareas con nada de esta lista» en el chat de uno de esos correos.

No se incluyen recibos, pedidos ni avisos de pago. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, aparecen bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no tiene su propio sistema para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con los correos de remitentes desconocidos que parecen spam. Cada uno incluye las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que el spam suele estar ahí antes de que llegues a verlo. Los nuevos correos de spam se añaden a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no puede mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. «Re:» solo cuenta como una conversación si has escrito en ese hilo. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, se cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverás a recibir preguntas sobre un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a llegar a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se revisan de nuevo cada vez. Los correos que mueves tú a spam también ayudan a detectar otros parecidos.

Nada cambia hasta que confirmes la acción en la tarea o respondas que sí en [Hablar](talk-live.md). Toca un remitente para leer el correo primero: seguirá sin leerse y nada cambiará. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto. No volverán a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no recibes boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indicará que ha terminado y mostrará **Marcar como hecho**.

**Resumen diario** selecciona los pocos artículos de tus boletines que merecen la pena y los reúne en una tarea diaria. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye boletines, nunca correos de otras personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco incluye nada que ya hayas leído. Si no hay nada que destacar, no se crea ninguna tarea.

La rutina aprende qué te interesa según lo que abres, destacas o archivas sin leer, y con las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina un tema con × o añade los tuyos. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada boletín nuevo. Además, hace una pregunta breve al modelo de IA sobre esos datos, con un límite diario, para reducir el coste. **Cambiar cuándo** permite cambiar la hora. Si cambias el texto de la rutina, se ejecutará como cualquier otra rutina, con tus instrucciones.

**Cumpleaños** crea una tarea por cada persona cercana cuyo cumpleaños sea hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un breve saludo en borrador, en el lugar donde suelas hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo haces. Si hoy no cumple años nadie, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios: los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados; y el calendario Cumpleaños de Outlook. También se obtienen de tus contactos de Google en una Machine alojada por ti y de un campo de fecha llamado Birthday en una persona de Graph. Si ninguno de estos sitios contiene un cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine la abrirá en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si más de una persona tiene el mismo nombre, se omitirá y aparecerá en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si esa persona aún no tiene foto. Los cumpleaños y las fotos que configures ahí se mantienen, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No se vuelve a leer por sí sola. Para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión. Cuando hayas iniciado sesión, la página se leerá automáticamente. The Machine nunca inicia sesión por ti.

Se cuentan las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de pulsar Guardar. Se añade a cada persona con su nombre y cumpleaños, y nunca se comparte con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien de tu Graph o que pertenecieran a alguien que eliminaste definitivamente. Los recordatorios de cumpleaños solo llegan para personas a las que escribes.

**Deshacer** en la tarea elimina exactamente esas personas, incluso después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una tarea. Para cada una muestra el precio, la próxima fecha de cobro y un aviso si termina una prueba o sube el precio. Solo se incluyen las que identifica con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que decidas mantener, a menos que cambie el precio. **Cancelar** muestra la página de cancelación o un borrador para pedir la cancelación. Solo se enviará cuando tú lo hagas. Entre una revisión y otra, comprueba cada día las fechas y crea una tarea si faltan 7 días o menos para un cobro de prueba o de renovación.

Para que la cancelación se haga en la página del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace desde su navegador y cualquier acción que vaya más allá de lo que has pedido queda pendiente de tu confirmación. Consulta [Hazlo](do-it.md).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo real. En la tarjeta, elige a quién incluir de una lista breve de personas con las que hablas tú directamente, en ambos sentidos, durante meses. Elimina a alguien con ×.

Solo recibirás un recordatorio cuando lleves mucho más tiempo de lo habitual sin hablar con esa persona y haya algo concreto que decir: noticias que haya compartido, también las que aparecen en el resumen de su página; una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve en borrador, en el lugar donde suelas hablar con esa persona y en su idioma. Solo se envía cuando tú lo haces. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. Si marcas un recordatorio como **No hace falta**, la rutina espera más tiempo antes de volver a recordártelo. Ese tiempo aumenta cada vez.

Nunca envía notificaciones y se mantiene en el área Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en información de trabajo, ya sea de tus cuentas de trabajo o sobre una promesa o un dato laboral, y el borrador se crea en una conversación personal, si tienes una.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de artículos de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina distinta, así que vuelve a añadirla para crear otra.

Cada 3 horas, abre la búsqueda en el navegador de The Machine y busca anuncios que todavía no haya visto. Primero comprueba el precio, la distancia y las palabras que quieras excluir, con código sencillo.

Abre cada anuncio nuevo que cumpla los criterios. El modelo de IA evalúa el estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, puntuación y antigüedad de la cuenta. Los anuncios que parecen buenos aparecen en una sola tarea, cada uno con foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el número de anuncios y vuelve a enviarte una notificación, porque las buenas ofertas duran poco. Cuando la marques como hecha, el siguiente hallazgo iniciará una tarea nueva. Si una búsqueda no encuentra nada bueno, no cambia nada.

La rutina es moderada y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución y hace una pausa entre ellos. Además, comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación es una pregunta breve al modelo de IA con una foto. En la primera ejecución comprueba los anuncios más recientes y marca los demás como vistos, así que las siguientes solo muestran lo nuevo.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará y mostrará **Abrir** para que puedas verlo en el navegador de The Machine. Inicia sesión o completa la comprobación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y tampoco contacta con vendedores, puja ni compra.

**Cambiar búsqueda**, en la tarjeta de la rutina, permite cambiar la dirección o los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que llegan a tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que te toca volver a comprar algo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede verificar que coinciden. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Para que funcione, necesitas haber pedido el mismo producto al menos tres veces y con una frecuencia regular. Por eso, una compra puntual o un intervalo inusual no generan una tarea. Por ahora, solo lee las tiendas que funcionan con Shopify. En cada ejecución, el modelo de IA lee únicamente los correos nuevos de pedidos de esas tiendas y hace una pregunta breve. Estas tareas nunca envían notificaciones. Cuando vuelves a pedir el producto, se cierra la tarea abierta.

Mientras una rutina de plantilla conserve el texto de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA. Limpieza de spam primero muestra los nuevos correos de remitentes desconocidos mediante código y solo hace una pregunta breve al modelo de IA si hay alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado. Si cambias el nombre, se mantiene este comportamiento. Si cambias el texto, se ejecutará como cualquier otra rutina, con tus instrucciones.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, mostrará su resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura el texto original.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo**, con el motivo, o **No funcionó**, también con el motivo. Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas encontradas en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla cambia el correo, y únicamente cuando confirmas la acción en su tarea.

Si una rutina termina con una publicación o un mensaje, hace todo lo necesario hasta ese paso y muestra un borrador, como **Publicaría en X:**. Después de una ejecución real, lo recibirás en una tarea para que lo apruebes. En una ejecución de prueba, solo se muestra.

El nombre indica de qué trata y dónde aparecerá. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no lo publica. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea aparece primero en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa. Así no tendrás que pedir que se cambie de área.

Una rutina puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina. Solo se leen enteras las habilidades pertinentes. El resultado las indica en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se contrae y muestra una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución conoce el último resultado para indicar qué ha cambiado desde entonces.

Después de una buena ejecución, tu Machine puede escribir una receta para las partes de la lectura que siempre son iguales, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero las lee mediante código sencillo. El modelo de IA solo elige lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes. Solo ejecuta la más reciente y una sola vez. Cada fecha se ejecuta una vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como todo el trabajo en segundo plano. **Ejecutar ahora** la inicia de inmediato. El resultado aparece en la tarjeta cuando esté listo.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace, sin cambiar cuándo se ejecuta ni los resultados que ya tiene. **Cambiar cuándo** permite elegir otra frecuencia con tus propias palabras, como «cada día laborable a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado ahí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas en pausa aparecen en **En pausa**, debajo de tus rutinas, y no se ejecuta después nada que se haya perdido durante la pausa. **Detener** elimina definitivamente una rutina.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Detén una para añadir otra.

Si usas **Pedir cambios** en una tarea de la rutina o escribes en su chat, y la nota se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**. La opción aparece en la tarea y en el chat, debajo de la respuesta. Verás qué cambiará en las instrucciones de la rutina, que solo se actualizarán cuando toques **Cambiarla**. **Dejarla así** la mantiene como está. Si solo corriges ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas ningún script: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encargará del resto.

Si tienes experiencia, también puedes configurar una rutina para ejecutar tus propios comandos en tu Machine. En el menú ⋯, elige **Avanzado: pasos de script**. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, dentro de su carpeta, o de tu carpeta personal si no indicas ninguna, durante el tiempo máximo especificado en segundos. Lo que imprime se incluye en la ejecución para que pueda procesarlo. Si no hay instrucciones, lo que imprime será el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando ocupa una sola línea y se ejecuta sin un shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y **Pruébalo** también ejecutan Consultar datos y te lo indican, pero no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los leerá, pero nunca los cambiará, y te ofrecerá como rutinas los que encajen en **Sugerido**. Cada uno se ha ejecutado una vez, así que verás un resultado real.

Conserva tus correcciones al trabajo y omite lo que haya enviado o publicado. Si un trabajo ejecutaba un script o leía datos recopilados por un trabajo con script, los incluye en Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** evita que vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, se ofrece como una tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes usar **Editar** y **Cambiar cuándo** en su menú ⋯ para modificarla como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las instrucciones actuales para mostrarte resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Puede haber como máximo tres sugerencias pendientes a la vez. Después de una semana de buenas ejecuciones, la rutina te preguntará **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si tocas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en marcha.

## A partir de lo que haces

Tu Machine también detecta el trabajo que haces con cierta frecuencia y lo ofrece como rutina en **Sugerido**, incluso si no usas OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume las solicitudes de asistencia pendientes» cada lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- boletines y correos de novedades que llegan cada semana;
- un canal de Slack activo en el que otras personas escriben todas las semanas;
- correos que reenvías de uno en uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja. Un resumen semanal le ahorraría que tuvieras que reenviárselos;
- la misma solicitud a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica qué ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que veas un resultado real. Puedes crear un resumen para el equipo, una breve preparación antes de una reunión semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias basado únicamente en tus propios boletines, nunca uno genérico. Si no encuentra nada que encaje, no hay sugerencias.

Lo comprueba como máximo una vez al día y ofrece como máximo una sugerencia nueva por semana, sin enviar notificaciones. **No, gracias** evita que vuelva a aparecer esa sugerencia. Los correos reenviados y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si cierras una tarea con cierta frecuencia, se ofrecerá como tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es trabajo que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin avanzar».
