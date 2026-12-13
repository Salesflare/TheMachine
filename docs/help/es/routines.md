---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace sola y de forma periódica, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a4464241bbed8708
---
## Crea una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, enumera los correos a los que todavía tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecutará a las 8:00. La hora se basa en el reloj de tu Machine. La primera ejecución le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de conservarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene en marcha con la periodicidad indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando recibes un mensaje. Empieza con «cada vez que», después indica qué ocurre, una coma y qué debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja de cálculo».

La prueba se llama **Probar con el historial**: enumera los mensajes de los últimos 14 días que la habrían activado, pero no ejecuta nada. Si tienes una bandeja de entrada con mucho movimiento, comprueba los últimos cientos de mensajes e indica hasta dónde ha llegado. Si tus mensajes empiezan más tarde, por ejemplo, porque acabas de conectar un buzón, indica dónde empiezan. Al pulsar **Probar con el historial** en la tarjeta, se vuelve a hacer la prueba. La tarjeta indica **Cuándo** ocurre y qué pasa, en lugar de mostrar una periodicidad.

La rutina revisa el correo y los chats, a menos que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para vigilar solo esos mensajes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que se importa al conectar una cuenta nueva, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se limita al área de los mensajes que la activaron: solo lee los mensajes de esa área y usa lo que The Machine haya aprendido allí. Sus borradores aparecen en una tarea para que los revises, como los de cualquier rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su área. Solo cuando las instrucciones requieren interpretar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos por lotes y con un límite diario para que el coste siga siendo bajo.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya haya iniciado una no vuelve a iniciarla durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; un canal se divide en hilos. La nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, que lee el modelo pequeño. Si una ejecución sigue pendiente, también incluye los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otra cantidad. En **Cambiar cuándo**, puedes seleccionar Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica que está En pausa por hoy y cuenta los mensajes que se han quedado fuera. Si aumentas el límite, se reanuda de inmediato.

Aunque elijas Sin límite, se siguen aplicando el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto de uso diario de cada rutina. Cuando se agota, la rutina se pone en pausa hasta el día siguiente.

**Cambiar cuándo** alterna entre una periodicidad y las instrucciones «cada vez que...». **Pausar** detiene la revisión. Al pulsar **Reanudar**, la rutina empieza con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta una vez de inmediato y luego cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos y Descubrimientos una vez a la semana, Suscripciones y pruebas una vez al mes). Su tarjeta muestra sus instrucciones, como cualquier rutina, y **Editar** permite cambiarlas o cambiar su nombre.

Si recibes muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas con la cantidad recibida y lo que haría, junto con **Activar** y **No, gracias**.

La Limpieza de spam se ofrece de la misma forma cuando has movido a mano 5 correos o más a spam en una semana. **Activar** la añade igual que **Añadir** aquí. **No, gracias** hace que no vuelva a ofrecerse. Tampoco se vuelve a ofrecer una plantilla que ya tuvieras.

**Limpieza de newsletters** crea una tarea por área (Trabajo y Personal) con los boletines del último día. Cada uno incluye las opciones **Mantener** o **Darse de baja**. La opción para darse de baja usa el enlace de un solo clic de la lista o envía un correo de baja desde tu dirección si el envío está activado. Si no, The Machine cancela la suscripción desde la página de la lista en su propio navegador. Tú te ocupas de iniciar sesión, completar el captcha o elegir las opciones que aparezcan. La fila indica el motivo y ofrece **Abrir página de baja**.

Si solo quieres que no se creen tareas a partir de una lista y seguir recibiendo sus correos, escribe «No hace falta crear tareas con nada de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos recibidos a través de una dirección de grupo, como un Google Group, aparecen bajo el nombre de quien los escribió y nunca cancelan tu suscripción al grupo. Si el remitente no tiene su propio método para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye las opciones **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba cada hora, así que normalmente el spam ya está ahí cuando lo revisas. Mientras la tarea siga abierta, se añade a ella el spam nuevo.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** muestra un enlace para marcarlos en Gmail, y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en ese hilo. Los correos recibidos a través de una dirección de grupo, como un Google Group, se cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No se vuelve a preguntar por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a llegar a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve únicamente ese correo, nunca el resto de la conversación. Los correos recibidos a través de un grupo o una lista de correo se revisan de nuevo cada vez. Los correos que tú hayas movido a spam también ayudan a detectar otros similares.

Nada cambia hasta que lo confirmes en la tarea o respondas que sí en [Hablar](talk-live.md). Toca el remitente para leer primero el correo: seguirá sin leerse y nada cambiará. Puedes leer un boletín mientras se cargan sus imágenes. En Limpieza de spam, las imágenes de la web no se cargan, para que el remitente no sepa que lo has abierto.

No se vuelve a preguntar por los remitentes sobre los que ya hayas decidido. Si un día no recibes boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** selecciona una vez al día, en una sola tarea, unos pocos artículos de boletines que merecen la pena. Cada uno explica brevemente por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye boletines: nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco contenido que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

La rutina aprende lo que te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que elige aparecen en la tarjeta de la rutina, bajo **Más de** y **Menos de**. Quita un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido por sí sola. Un resumen nuevo sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada boletín nuevo, y hace una pregunta breve sobre ellos a tu IA, con un límite diario para que el coste siga siendo bajo. **Cambiar cuándo** establece la hora. Cuando cambias las instrucciones, la rutina se ejecuta con ellas, como cualquier otra rutina.

**Cumpleaños** crea una tarea por cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un breve mensaje de felicitación preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo haces. Si no hay cumpleaños ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado indica **Aún no hay información de cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea te ofrece leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine la abre en su navegador, se desplaza hasta que se cargan todos los meses y lee el nombre y el cumpleaños de cada amistad. Indica cuántos ha encontrado y quiénes coinciden con personas de tu Graph por nombre y apellidos. Si hay más de una persona con el mismo nombre, se omite y se indica en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook si todavía no tiene una. Se conservan los cumpleaños o las fotos que añadas allí, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

La rutina nunca vuelve a leer la página por sí sola. Para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, la rutina lee la página por sí sola. The Machine nunca inicia sesión por ti.

Se cuentan las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de guardar: cada una con su nombre y cumpleaños, y nunca se comparte con un Fleet de trabajo. Se omite a las personas cuyo nombre ya esté en tu Graph o que hayas eliminado de forma permanente. Los recordatorios de cumpleaños siguen apareciendo solo para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** lee tus recibos, facturas y avisos de renovación una vez al mes, y reúne tus suscripciones en una sola tarea: el coste de cada una, cuándo se cobrará de nuevo y un aviso si termina una prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. Si la mantienes, no volverá a preguntarte a menos que cambie el precio. **Cancelar** te lleva a la página para cancelar la suscripción o prepara un borrador para pedir la cancelación. Solo se envía cuando tú lo haces. Entre una ejecución y otra, se comprueba cada día si una prueba o una renovación se cobrará en los próximos 7 días. Si es así, se crea una tarea.

Para que la cancelación se haga en la página del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Esa petición es tu visto bueno: The Machine lo hace en su navegador y espera a que lo confirmes antes de hacer nada que vaya más allá de lo que pediste. Consulta [Hazlo](do-it.md).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, pero solo cuando haya un motivo real. En su tarjeta, elige a quién incluir de una lista breve de personas con las que escribes tú, en ambas direcciones y a lo largo de varios meses. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir la primera coincidencia o Esc para cerrar. Los contactos del trabajo y los compañeros no aparecen. Para quitar a alguien, toca ×.

Solo te recuerda que escribas cuando haya pasado mucho más tiempo de lo habitual desde la última conversación y tengas algo concreto que decir: una noticia que haya compartido, también de su resumen en la página de esa persona, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia incluye una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, y en su idioma. Solo se envía cuando tú lo haces. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios a la semana, uno por persona al mes y ninguno a alguien con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que se espere más tiempo antes de volver a avisarte sobre esa persona. El plazo aumenta cada vez.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de Trabajo o una promesa o un dato sobre el trabajo) y, si es posible, prepara el mensaje en una conversación fuera del trabajo.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz allí una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que vuelve a añadirla para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto. Primero comprueba el precio, la distancia y las palabras que quieres excluir, con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA evalúa su estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los que parezcan buenos aparecen en una sola tarea, cada uno con su foto, título, precio y una opinión breve. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden arriba, aumenta el contador y se te vuelve a avisar, porque las buenas ofertas duran poco. Marca la tarea como hecha y el siguiente hallazgo iniciará una nueva. Si en una ejecución no encuentra nada interesante, no cambia nada.

La rutina actúa con cuidado y mantiene los costes bajos: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación es una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y marca los demás como vistos. Así, las siguientes solo muestran los nuevos.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indica y ofrece **Abrir** para verlo en el navegador de The Machine. Inicia sesión o completa la comprobación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar una dirección o unos filtros nuevos. **Cambiar cuándo** permite elegir otra periodicidad, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedido de tiendas online que recibes por correo y detecta qué compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que toca volver a comprar algo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede verificar que coinciden. Si no, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto a intervalos regulares. Por eso, una compra puntual o un intervalo poco habitual no crea ninguna tarea. De momento, lee tiendas que usan Shopify. Tu IA solo lee los correos de pedidos nuevos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones y volver a pedir el producto cierra la tarea que esté abierta.

**Atar cabos** revisa lado a lado tus conversaciones recientes una vez a la semana para encontrar trabajo que solo se detecta al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una incluye citas de los mensajes relacionados y un borrador o un plan listo. Nunca mezcla Trabajo y Personal. Si la relación no es clara, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar conversaciones que ya haya unido. Si una semana no encuentra nada claro, indica **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla cuando llega un mensaje nuevo, así que una semana supone unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia de inmediato. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual no encontrar nada. En ese caso, no se crea ninguna tarea.

Trabajo y Personal se revisan por separado. Cada hallazgo es una tarea discreta en su área, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra la misma página dos veces. Si marcas **No hace falta** e indicas un motivo, la rutina lo tiene en cuenta. Dos hallazgos sobre un mismo tema hacen que deje de buscarlo. **Hazlo** en un hallazgo solo sirve para leer y preparar un borrador. Para registrarte o enviar algo, espera a que des tu visto bueno.

Las búsquedas solo envían palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «subvención para innovación de pequeñas empresas de software». Se excluyen todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las instrucciones influye en lo que busca, pero la rutina sigue usando su propio código, y esas instrucciones nunca cambian lo que puede enviar una búsqueda.

Las búsquedas se hacen con el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla mantenga las instrucciones originales, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero muestra en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA cuando hay alguno; Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado). Si cambias el nombre, se mantiene igual. Cuando cambias las instrucciones, la rutina se ejecuta con ellas, como cualquier otra rutina.

Limpieza de newsletters y Limpieza de spam siguen creando una misma tarea con una opción por correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura sus instrucciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como una ejecución fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que encuentran en lo que leen o en una búsqueda, direcciones sencillas y sitios conocidos. Nunca abren una dirección creada para transmitir lo que han leído. Solo una plantilla modifica el correo, y únicamente lo que confirmas en su tarea.

Cuando una rutina debe terminar con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, el borrador aparece como una tarea para que lo apruebes. Una ejecución de prueba solo lo muestra.

El nombre indica de qué trata la rutina y adónde va. **De tu rutina**, debajo, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Publícalo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, según lo que haga la rutina. Solo se leen completas las que sean pertinentes. El resultado las indica bajo **Usado:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias que haya. Los resultados largos se contraen y muestran una vista previa breve. **Mostrar más**, o tocar el resultado, lo abre.

Cada ejecución conoce el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una buena ejecución, tu Machine puede escribir una receta para las lecturas que siempre son iguales, como los correos o cambios de GitHub que hay que revisar. En las siguientes ejecuciones, primero los lee con código sencillo. Después, la IA selecciona lo importante y lo redacta con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La receta aparece bajo **Avanzado: pasos de script**, en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, las ejecuciones pendientes no se acumulan: solo se ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** inicia la rutina de inmediato, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando está listo. Si una ejecución se queda bloqueada o no puede empezar ese día, aparece como fallida y se vuelve a intentar en la siguiente.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La programación y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar una nueva periodicidad con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado ahí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen bajo **En pausa**, debajo de tus rutinas. Las ejecuciones que se hayan perdido durante la pausa no se recuperan. **Detener** elimina la rutina de forma permanente.

Puedes tener hasta 20 rutinas, incluidas las que estén en pausa. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina o escribes en su chat, y la nota es para todas las ejecuciones, como «no uses nunca emojis», la tarea ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones de la rutina. La rutina solo cambia cuando tocas **Cambiarla**. **Dejarla así** la mantiene como está. Si solo corriges ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No hace falta usar scripts: explica con tus propias palabras qué debe hacer la rutina y tu Machine se encarga del resto.

Si tienes experiencia, la rutina también puede ejecutar tus propios comandos en tu Machine: abre el menú ⋯ y elige **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta (tu carpeta personal si no se indica ninguna), durante un máximo de los segundos especificados. Lo que imprima se envía a la rutina para que trabaje con ello. Si no hay instrucciones, lo que imprima será el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si el comando termina con un error, la rutina muestra **No funcionó** junto con el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra el mismo mensaje.

Cada comando ocupa una línea y se ejecuta sin intérprete de comandos: no se permiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee (nunca los cambia) y ofrece como rutinas los que encajan, bajo **Sugerido**. Cada uno se ejecutó una vez, así que puedes ver un resultado real.

Conserva las correcciones que hiciste al trabajo y excluye lo que haya enviado o publicado. Si un trabajo ejecutaba un script o leía datos recopilados por un trabajo con script, los incluye como Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, aparece como una sugerencia de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla desde **Editar** y **Cambiar cuándo** en su menú ⋯, como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las instrucciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y sustituye el resultado anterior por el nuevo.

Puede haber como máximo tres sugerencias a la vez. Después de una semana de buenas ejecuciones, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si tocas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en marcha.

## A partir de lo que haces

Tu Machine también detecta las tareas que haces con cierta periodicidad y las ofrece como rutinas bajo **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envías con cierta periodicidad, como un informe semanal para tu equipo;
- boletines y correos de novedades que llegan todas las semanas;
- un canal de Slack con mucha actividad donde otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como los correos del colegio y las actividades extraescolares que reenvías a tu pareja: un resumen semanal para esa persona evita tener que reenviarlos;
- la misma solicitud a la que respondes periódicamente, como una aprobación mensual para la misma persona.

Cada sugerencia indica lo que ha detectado, como «Petición repetida 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Piensa en un resumen del equipo, una nota antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias solo incluiría tus propios boletines, nunca uno genérico. Si nada encaja, no se muestra ninguna sugerencia.

Busca como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin enviar notificaciones. **No, gracias** hace que esa sugerencia no vuelva a aparecer. Los reenvíos y las respuestas se quedan en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si cierras una tarea periódica, se ofrece como una tarea periódica en su lugar.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que hagas algo. Una rutina es trabajo que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «todos los viernes, dime qué oportunidades llevan tiempo sin avanzar».
