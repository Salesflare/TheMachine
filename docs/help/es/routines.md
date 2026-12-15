---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: c8e833890b9be29a
---
## Crea una

Abre **Rutinas** en la barra lateral y di en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos que aún tengo pendientes de responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en la del reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con esa frecuencia, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», añade lo que ocurre, una coma y lo que debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba es **Probar con el historial**: enumera los mensajes de los últimos 14 días que la habrían activado, sin ejecutar nada. Si la bandeja de entrada tiene mucho movimiento, comprueba los últimos cientos de mensajes e indica hasta dónde ha llegado. Si tus mensajes empiezan más tarde, como en un buzón recién conectado, indica dónde empiezan. **Probar con el historial** en su tarjeta vuelve a hacer la prueba. En lugar de una frecuencia, la tarjeta indica **Cuándo** y qué ocurre.

Después, **Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que leyó y lo que dejó fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciona **Ejecutar cuando…** en ella, en Ajustes > Habilidades. La tarjeta lleva el nombre de la habilidad.

Revisa el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para que revise solo esos mensajes. Indica una empresa, Trabajo o Personal para limitarla a ese ámbito.

Solo revisa los mensajes que lleguen después de añadirla o reanudarla. Nunca se ejecuta con el historial importado, lo primero que llega al conectar una cuenta nueva, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se limita al ámbito de los mensajes que la activaron: solo lee los mensajes de ese ámbito y usa lo que The Machine haya aprendido allí. Sus borradores quedan en una tarea para que los revises, como los de cualquier rutina.

Primero hace comprobaciones sencillas: el tipo de mensaje, quién lo envió y su ámbito. Solo si tus indicaciones requieren evaluar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos, por lotes y con un límite diario, para reducir el coste.

Los mensajes de una misma conversación activan una sola ejecución, y una conversación que ya haya activado una no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, cuentan los hilos. La respuesta nueva de un cliente en una conversación de Intercom cuenta como un mensaje nuevo y el modelo pequeño la lee. Si una ejecución sigue en espera, incluye los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que se han quedado fuera. Al subir el límite, se reanuda de inmediato.

Con Sin límite, siguen aplicándose el límite diario de mensajes que revisa el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, se pausa hasta mañana.

**Cambiar cuándo** alterna entre una frecuencia y las indicaciones «cada vez que…». **Pausar** detiene la revisión. Al pulsar **Reanudar**, empieza con lo que llegue a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina ya preparada. Se ejecuta una vez de inmediato y luego cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). Su tarjeta muestra sus indicaciones, como la de cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Cuando llegan muchos correos de newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas con cuántos han llegado y qué haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma cuando has movido manualmente a spam 5 o más correos en una semana. **Activar** la añade como **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se volverá a ofrecer una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por ámbito (trabajo y personal) con las newsletters del último día. Cada una incluye **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un solo clic de la lista o el correo de baja enviado desde tu dirección, si el envío está activado. De lo contrario, The Machine se da de baja en la página de la lista con su propio navegador. Si la página requiere iniciar sesión, completar un captcha o elegir opciones, te lo indica en la fila con **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas y quieres conservar sus correos, escribe «Esta lista no necesita generar tareas» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un Google Group, aparecen bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no ofrece una opción para darse de baja, la fila indica **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con los correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina revisa el correo cada hora, así que normalmente el spam ya está ahí cuando llegas. Si llegan más correos de spam mientras la tarea está abierta, se añaden a esa misma tarea.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail, y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Se considera desconocido a quien nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en el hilo. Los correos que llegan a través de una dirección de grupo, como un Google Group, cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverá a preguntarte sobre un remitente para el que hayas elegido **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a llegar a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con un toque para confirmarlo.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se revisan desde cero cada vez. Los correos que tú mismo has movido a spam también ayudan a detectar otros parecidos.

Nada cambia hasta que lo confirmas en la tarea o dices que sí en [Habla](talk-live.md). Toca un remitente para leer primero el correo: seguirá como no leído y no cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. En Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que la has abierto.

No volverá a preguntarte sobre los remitentes para los que ya hayas decidido. Si en un día no hay newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indicará que ha terminado e incluirá **Marcar como hecho**.

**Resumen diario** selecciona las pocas noticias de newsletters que merecen tu tiempo, una vez al día, en una sola tarea. Cada una explica brevemente por qué te interesa. Tócala para leer el correo o pulsa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja. Tampoco incluye lo que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada sugerencia. En la tarjeta de la rutina, puedes ver los temas que selecciona en **Más de** y **Menos de**. Elimina un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada newsletter nueva, y le hace una pregunta breve a tu IA sobre ellas, con un límite diario para reducir el coste. **Cambiar cuándo** establece la hora. Si cambias sus indicaciones, se ejecutará como cualquier rutina con las indicaciones que escribas.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo envías. Si hoy no cumple años nadie, no se crea ninguna tarea.

Los cumpleaños proceden de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se revisan cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine alojada por ti y de un campo de fecha llamado Birthday en una persona de Graph. Si no aparece ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Si un nombre corresponde a más de una persona, lo omitirá y lo incluirá en la lista.

Solo **Guardar** los añade a la página de cada persona: el cumpleaños y, si aún no tiene foto, su foto de perfil de Facebook. Los cumpleaños y las fotos que añadas allí se mantienen, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. Debes haber iniciado sesión en Facebook en el navegador. Si no lo has hecho, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Una vez dentro, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

Se cuentan las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de pulsar Guardar: cada una con su nombre y cumpleaños, nunca compartidas con un Fleet de trabajo. Se omite un nombre que ya tenga alguien de tu Graph o que perteneciera a alguien que hayas eliminado permanentemente. Solo recibirás recordatorios de cumpleaños de personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una sola tarea: cuánto cuesta cada una, cuándo se cobra la próxima vez y si está a punto de terminar una prueba o de subir el precio. Solo muestra las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** en cada una. No volverá a preguntarte por una suscripción que mantengas, salvo que cambie su precio. **Cancelar** te lleva a la página de cancelación o prepara un borrador para pedir la cancelación. Solo se envía cuando tú lo envías. Entre una revisión y otra, comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y crea una tarea en ese caso.

Para que lo haga en el sitio web, por ejemplo, cambiar a un plan gratuito, pídeselo en el chat de la tarea. Al pedírselo, le das tu visto bueno: The Machine lo hace en su navegador y te pide confirmación para cualquier cosa que vaya más allá de lo que le has pedido (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que contactes con alguien cercano, solo cuando haya un motivo real. En su tarjeta, elige quién quieres incluir en una lista breve de personas con las que llevas meses escribiéndote, por tu cuenta y en ambos sentidos. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir la primera coincidencia o Esc para cerrar. Los contactos de trabajo y compañeros no aparecen. Elimina a alguien con ×.

Solo recibirás un recordatorio cuando haya pasado mucho más tiempo del habitual desde la última conversación y haya algo concreto que decir: noticias que haya compartido, también las del resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si la noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando tú lo envías. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. Tampoco envía ninguno a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, esperará más tiempo antes de volver a avisarte sobre esa persona. La espera aumenta cada vez.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo con esa persona, prepara el mensaje allí.

**Hallazgos de segunda mano** busca anuncios en sitios de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda en el sitio con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda tiene su propia rutina, así que vuelve a añadirla para crear otra.

Cada 3 horas abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que hayas excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA evalúa el estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los que parecen buenos se añaden a una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los anuncios nuevos se añaden arriba, aumenta el contador y recibirás otra notificación, porque las buenas ofertas vuelan. Cuando marques la tarea como hecha, el siguiente hallazgo inicia una nueva. Si una búsqueda no encuentra nada interesante, no cambia nada.

Para que sea respetuosa y barata, solo lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y revisa como máximo 40 anuncios al día entre todas tus búsquedas. Cada revisión consiste en una pregunta breve a tu IA y una foto. La primera ejecución revisa los anuncios más recientes y marca el resto como vistos, para que las ejecuciones posteriores solo muestren novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará e incluirá **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o completa la comprobación allí. La siguiente ejecución volverá a leer la búsqueda. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca se pone en contacto con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas en línea que llegan a tu correo y detecta lo que vuelves a comprar, como café, comida para mascotas o vitaminas. Cuando parece que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [el proceso de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede confirmar que es el mismo. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita encontrar al menos tres pedidos del mismo artículo con una frecuencia constante. Por eso, una compra puntual o un intervalo inusual no genera ninguna tarea. De momento, solo lee pedidos de tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** lee tus hilos recientes en paralelo una vez a la semana y busca tareas que solo se detectan al conectar hilos separados. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una incluye los mensajes que conecta y un borrador o plan listo para usar. Nunca mezcla Trabajo y Personal. Si la relación entre los mensajes es débil, la fecha ya ha pasado o una tarea ya cubre el asunto, no se crea ninguna tarea. Tampoco vuelve a conectar los hilos que ya haya conectado. Si en una semana no encuentra nada claro, indica **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo, así que cada semana hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** inicia la búsqueda de inmediato. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para resolver un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada. En ese caso, no se crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo se añade como una tarea discreta en el ámbito correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca dos veces lo mismo en una semana ni te muestra la misma página dos veces. Si pulsas **No hace falta** e indicas un motivo, la búsqueda se ajusta; dos hallazgos sobre un mismo tema también la detienen. **Hazlo** en un hallazgo solo lo lee y prepara un borrador. Para registrarte o enviar algo, necesita tu visto bueno.

En la búsqueda solo se envían palabras en inglés sencillo, palabras de los temas de tu resumen y el año actual o el siguiente, como «small software firm innovation grant». Se excluyen todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las indicaciones, orientarás la búsqueda, pero la rutina seguirá ejecutándose con su propio código y esos cambios nunca alterarán lo que puede enviar en una búsqueda.

Las búsquedas usan el servicio de búsqueda web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las indicaciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero enumera con código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas). Si cambias el nombre, se mantiene igual. Si cambias sus indicaciones, se ejecuta como cualquier rutina con las indicaciones que escribas.

Limpieza de newsletters y Limpieza de spam siguen generando la misma tarea, con una opción para cada correo. Si editas Cumpleaños, mostrará el resultado y como máximo un borrador, no una tarea por persona. Pulsa **Volver a la plantilla** en **Editar** para recuperar las indicaciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y añade el resultado a la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren las páginas que encuentran en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para incluir lo que han leído. Solo una plantilla cambia el correo, y solo aquello que confirmes en su tarea.

Si la rutina termina publicando algo o enviando un mensaje, hace todo lo que puede hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, lo recibirás como una tarea para aprobarlo. Una prueba solo lo muestra.

Su nombre indica de qué trata y adónde va. Debajo, **De tu rutina** abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara la publicación, pero no publica nada. La publicas desde el resultado. Si The Machine no puede publicarla por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el ámbito de la cuenta desde la que se enviaría, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide que la cambies de ámbito.

Una ejecución puede seguir las [habilidades](skills.md) que tengas activadas, según lo que haga la rutina. Solo lee completas las que correspondan. El resultado las enumera en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se contrae y muestra una vista previa breve. Pulsa **Mostrar más** o tócalo para abrirlo.

Cada ejecución tiene en cuenta el resultado anterior para indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir por su cuenta una receta para hacer las lecturas que siempre son iguales, como qué correos o cambios de GitHub revisar. En las siguientes ejecuciones, primero los lee con código sencillo. Después, la IA solo selecciona lo importante y lo redacta, con menos tokens. Una receta solo lee. Si deja de funcionar, la ejecución se hace por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine está apagada u ocupada, no acumula las ejecuciones perdidas. Solo ejecuta la más reciente, una vez. Cada fecha se procesa una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la ejecuta de inmediato, antes de las ejecuciones programadas. El resultado aparece en la tarjeta cuando esté listo. Si una ejecución se bloquea o no puede iniciarse ese día, indica que no funcionó y se vuelve a intentar en la siguiente.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite escribir otra frecuencia con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas en pausa aparecen en **En pausa**, debajo de tus rutinas. Las ejecuciones que se hayan perdido durante la pausa no se realizan después. **Detener** elimina una rutina de forma permanente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si seleccionas **Pedir cambios** en la tarea de una rutina o escribes en su chat, y lo que dices se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las indicaciones de la rutina, que solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene igual. Si solo quieres corregir ese borrador, no aparecerá esta opción.

## Avanzado: pasos de script

No necesitas escribir scripts: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encarga de lo demás.

Si tienes experiencia, una rutina también puede ejecutar tus propios comandos en tu Machine. Selecciona **Avanzado: pasos de script** en el menú ⋯. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta (tu carpeta de inicio si no indicas ninguna) durante el tiempo máximo que especifiques en segundos. Lo que imprima se añade a la ejecución para que trabaje con ello. Si no escribes indicaciones, lo que imprima será el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución indica **No funcionó** y muestra lo que haya dicho la comprobación. Si falla un comando de Consultar datos, se indica de la misma forma.

Cada comando debe ocupar una sola línea y se ejecuta sin una shell: no se permiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus tareas de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las lee (nunca las cambia) y ofrece las que sirven como rutinas en **Sugerido**. Cada una se ha ejecutado una vez para que veas un resultado real.

Conserva las correcciones que hayas hecho a la tarea y excluye lo que haya enviado o publicado. Si una tarea ejecutó un script o leyó datos recopilados por una tarea de script, lo incluye como Consultar datos. **Añadir** la convierte en rutina. Si pulsas **No, gracias**, no volverá a preguntarte por esa tarea. Si la tarea te recordaba que hicieras algo, en su lugar se ofrece como tarea recurrente en Tareas.

Antes de añadir una sugerencia, puedes modificarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las indicaciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee y se ejecuta una vez por toque. El resultado nuevo sustituye al anterior.

Puede haber un máximo de tres sugerencias a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en ejecución.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca lo siguiente:

- la misma petición, tres veces seguidas o más, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack con mucha actividad en el que otras personas escriben cada semana;
- correos que reenvías uno por uno a la misma persona, como los del colegio o las actividades extraescolares a tu pareja: un resumen semanal le evita recibirlos todos;
- la misma solicitud a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica qué ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». También se ha ejecutado una vez para que veas un resultado real. Piensa en un resumen para el equipo, una nota antes de una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere cosas que sean específicas para ti y claramente útiles: un resumen de noticias solo incluirá tus propias newsletters, nunca uno genérico. Si nada encaja, no habrá sugerencias.

Revisa lo que haces como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si pulsas **No, gracias**, no volverá a aparecer esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si cierras una tarea con cierta frecuencia, se ofrecerá como tarea recurrente.

## Rutinas y tareas recurrentes

Una [tarea recurrente](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace y te muestra por su cuenta. Usa una tarea recurrente para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin avanzar».
