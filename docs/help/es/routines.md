---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace sola con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, machine/app/routines.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, machine/app/birthdays.py, birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, subscriptions.py, machine/app/subscriptions.py, stay_in_touch.py, machine/app/stay_in_touch.py, secondhand.py, machine/app/secondhand.py, reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 4ffb1efd4f537bf3
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué quieres que haga y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, haz una lista de los correos que aún tengo pendientes de responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Cuando pasa algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», seguido de lo que pasa, una coma y lo que quieres que haga: «cada vez que un cliente informe de un error, busca informes anteriores en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. En una bandeja de entrada muy activa, revisa los últimos cientos de mensajes e indica hasta dónde ha llegado; si tus mensajes empiezan más tarde, como cuando acabas de conectar un buzón, indica desde cuándo hay mensajes. Puedes volver a hacerlo desde **Probar con el historial** en la tarjeta de la rutina. En vez de una frecuencia, la tarjeta muestra **Cuándo** se ejecuta y qué pasa.

Después, **Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciona **Ejecutar cuando…** en ella, en Aprendizaje > Habilidades. La tarjeta de la rutina muestra el nombre de la habilidad.

La rutina revisa el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esos remitentes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que se recibe al conectar una cuenta nueva, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se queda en el área de los mensajes que la activaron: solo lee los mensajes de esa área y usa lo que The Machine ha aprendido allí. Los borradores quedan pendientes en una tarea, como los de cualquier rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y en qué área está. Solo si tus instrucciones requieren una valoración, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos, por lotes y con un límite diario, para reducir el coste.

Los mensajes de una conversación activan una sola ejecución, y una conversación que ya ha activado una no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; un canal se divide por hilos. Una respuesta nueva de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si una ejecución sigue pendiente, también incluye los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, se reanuda enseguida.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que revisa el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta el día siguiente.

**Cambiar cuándo** alterna entre una frecuencia y las instrucciones «cada vez que…». **Pausar** hace que deje de buscar mensajes. Cuando pulses **Reanudar**, empezará con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, pulsa **Añadir** para activar una rutina prediseñada. Se ejecuta una vez enseguida y luego cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos, ¿Qué cambió? y Descubrimientos una vez por semana, Suscripciones y pruebas una vez al mes). Su tarjeta muestra las instrucciones, como las de cualquier rutina. Pulsa **Editar** para cambiarlas o cambiar el nombre.

Si llega mucho correo de newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántas han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

La Limpieza de spam se ofrece de la misma forma si has movido a mano a spam 5 o más correos en una semana. **Activar** la añade igual que **Añadir**. Si eliges **No, gracias**, no volverá a ofrecerse. Tampoco se vuelve a ofrecer una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área, Trabajo y Personal, con las newsletters del último día. Cada una tiene las opciones **Mantener** y **Darse de baja**. Para darte de baja, usa el enlace de un clic de la lista o, si está habilitado el envío, el correo para darse de baja desde tu dirección. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir una opción, tendrás que hacerlo tú. La fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas y seguir recibiendo sus correos, escribe «Esta lista no necesita generar tareas» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. El correo que llega a través de una dirección de grupo, como un Google Group, aparece bajo el nombre de quien lo ha escrito y nunca te da de baja del grupo. Si el remitente no tiene su propio sistema para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con los correos de remitentes desconocidos que parecen spam. Cada uno tiene las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina revisa el correo cada hora, así que el spam suele aparecer antes de que lo veas. Si la tarea sigue abierta, los mensajes nuevos se añaden a ella.

Si Gmail está conectado con acceso de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como una conversación si participaste en el hilo. El correo que llega a través de una dirección de grupo, como un Google Group, se atribuye a quien lo ha escrito, nunca al grupo.

No volverás a recibir avisos sobre un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, desde la tarea o en tu buzón, vuelve a escribir a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. El correo de un grupo o una lista de distribución se revisa de nuevo cada vez. Los correos que tú mismo hayas movido a spam también ayudan a detectar otros parecidos.

Nada cambia hasta que lo confirmes en la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer el correo primero: seguirá como no leído y no cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que la has abierto.

No volverás a recibir avisos sobre los remitentes sobre los que ya hayas decidido. Si un día no hay newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** selecciona, una vez al día y en una sola tarea, las pocas noticias de newsletters que merecen tu atención. Cada una incluye una frase que explica por qué te interesa. Tócala para leer el correo o pulsa **Abrir en tu correo**. Solo se incluyen newsletters, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, ni mensajes que ya hayas leído. Si no hay nada destacable, no se crea ninguna tarea.

La rutina aprende qué te interesa según los mensajes que abres, destacas o archivas sin leer, y las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que tiene en cuenta aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que sigue abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada newsletter nueva, y le hace a tu IA una pregunta breve sobre ellos, con un límite diario para reducir el coste. **Cambiar cuándo** permite elegir la hora. Cuando cambies las instrucciones, la rutina se ejecutará como cualquier otra, siguiendo tus instrucciones.

**Cumpleaños** crea una tarea para cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve, redactado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando lo envías tú. Si hoy nadie cumple años, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se revisan cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), tus contactos de Google en una Machine alojada por ti y un campo de fecha llamado Birthday en una persona de Graph. Si aún no hay ningún cumpleaños en estas fuentes, el resultado muestra **Aún no hay información sobre cumpleaños** e indica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Si más de una persona tiene el mismo nombre, se omite y aparece en la lista.

Solo **Guardar** los añade, desde la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si todavía no tiene foto. Se conservan los cumpleaños y las fotos que ya hayas añadido, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

La rutina no vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Una vez dentro, la rutina leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

Las amistades que no estén en tu Graph se cuentan y se muestran con algunos nombres. **Añadir… como contactos personales** las añade todas de una vez, también después de guardar: cada contacto tendrá su nombre y cumpleaños y nunca se compartirá con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien de tu Graph o que haya tenido alguien que eliminaras definitivamente. Solo recibirás recordatorios de cumpleaños de las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobrará y si está a punto de terminar una prueba o de subir el precio. Solo se incluyen las suscripciones que se pueden identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada suscripción. No volverás a recibir avisos sobre las que mantengas, salvo que cambie su precio. **Cancelar** te lleva a la página para cancelarla o crea un borrador para pedir la cancelación, que solo se envía cuando lo envías tú. Entre una revisión y otra, la rutina comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y crea una tarea si es así.

Para que la rutina haga el trámite en la web, como cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador, y cualquier cosa que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo si hay un motivo real. En la tarjeta, elige a quién incluir de una lista breve de personas con las que intercambias mensajes tú mismo, en ambos sentidos y durante varios meses. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir la primera coincidencia y Esc para cerrar. Los contactos de trabajo y compañeros no aparecen. Para quitar a alguien, pulsa ×.

Solo recibirás un recordatorio si ha pasado mucho más tiempo de lo habitual desde la última conversación y hay algo concreto que comentar: noticias que hayan compartido, también las del resumen de su página, una promesa pendiente o un mensaje que no hayas respondido.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, la rutina volverá a revisarla justo después de ese día, junto con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve, redactado en el lugar donde sueles hablar con esa persona y en su idioma. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios por semana y uno por persona al mes. No se envían a nadie con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que la rutina espere más antes de volver a avisarte sobre esa persona, y el tiempo de espera aumenta cada vez.

La rutina nunca envía notificaciones y siempre se queda en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en información de trabajo (lo que haya llegado a tus cuentas de Trabajo, o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, redacta el mensaje allí.

**Hallazgos de segunda mano** sigue una búsqueda en una web de artículos de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, que no ponga “para piezas”». Cada búsqueda tiene su propia rutina, así que tendrás que añadir otra para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto antes. Primero comprueba el precio, la distancia y las palabras que hayas excluido mediante código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA valora el estado a partir de la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los anuncios interesantes aparecen en una sola tarea, cada uno con su foto, título, precio y una conclusión de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el contador y recibes otra notificación, porque las buenas ofertas vuelan. Cuando marques la tarea como hecha, el siguiente hallazgo crea una nueva. Si una búsqueda no encuentra nada interesante, no cambia nada.

La rutina busca de forma responsable y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y revisa como máximo 40 anuncios al día entre todas tus búsquedas. Cada revisión consiste en una pregunta breve a tu IA con una foto. La primera ejecución revisa los anuncios más recientes y marca el resto como vistos, así que las siguientes solo muestran novedades.

Si la web te pide iniciar sesión, muestra una comprobación de seguridad o impide la lectura, una tarea te lo indicará y mostrará **Abrir** para que puedas verlo en el navegador de The Machine. Inicia sesión o supera la comprobación tú mismo; la siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que llegan a tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y cantidad, si The Machine puede confirmar que es el artículo correcto. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

La rutina necesita al menos tres pedidos del mismo artículo con una frecuencia estable, así que una compra puntual o un intervalo inusual no genera una tarea. De momento, solo lee tiendas que usan Shopify. Tu IA solo lee los nuevos correos de pedido de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** revisa una al lado de otra tus conversaciones recientes una vez por semana para detectar tareas que solo se ven al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación tiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas por semana. Cada una cita los mensajes que relaciona e incluye un borrador o un plan. Nunca mezcla Trabajo y Personal. Si la relación no está clara, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna tarea. Tampoco vuelve a relacionar conversaciones que ya haya unido. Si en una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla cuando llega un mensaje nuevo, así que cada semana le hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia enseguida. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los anteriores, en tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), incluso entre servicios: un mensaje de WhatsApp puede cambiar el sentido de un correo de hace meses. Nunca compara Trabajo con Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se haya activado.

Una función que hayas lanzado podría responder a una objeción de un comprador, una recomendación podría encajar con una necesidad nueva o una decisión que explicaste podría basarse en una suposición que ya no se cumple.

La tarea explica claramente qué ha cambiado y con qué lo compara, por ejemplo: «Acme ahora dice que la exportación ya está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo», e incluye ambos mensajes y un borrador o una comparación.

Nada se envía automáticamente. Las conversaciones para ponerse al día, los aniversarios, las newsletters y las noticias que no suponen ningún cambio no generan tareas. **No hace falta** descarta esa conversación anterior, aunque llegue otra actualización. La rutina revisa una muestra y crea como máximo cuatro tareas por semana, así que puede pasar por alto alguna coincidencia. **Detener** finaliza las comprobaciones.

**Descubrimientos** busca en la web una vez por semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para resolver un problema de tus tareas. Tiene en cuenta tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada; en ese caso, no crea ninguna tarea.

Revisa Trabajo y Personal por separado, y cada hallazgo aparece como una tarea discreta en el área correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. **No hace falta**, si explicas el motivo, ayuda a orientar la búsqueda; dos respuestas sobre el mismo tema hacen que deje de buscarlo. **Hazlo** en un hallazgo solo permite leer y redactar. Para registrarse o enviar algo, primero tiene que pedirte el visto bueno.

Las búsquedas solo envían palabras corrientes en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «small software firm innovation grant». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, orientarás lo que busca, pero la rutina seguirá ejecutándose con su propio código y esos cambios nunca modificarán lo que puede enviar una búsqueda.

Las búsquedas se hacen a través del buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene cuando lo alcanza.

Mientras la rutina de una plantilla conserve las instrucciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero busca mediante código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas seleccionadas. Si cambias el nombre, se conserva la rutina. Cuando cambies las instrucciones, se ejecutará como cualquier otra rutina, siguiendo tus instrucciones.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción para cada correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. Pulsa **Volver a la plantilla** en **Editar** para recuperar las instrucciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Solo abren páginas encontradas en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos, nunca una dirección inventada para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si una rutina tiene que publicar algo o enviar un mensaje, lo prepara todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, aparece como una tarea para que la apruebes. La prueba solo muestra el borrador.

El nombre indica de qué trata la rutina y adónde va el resultado. Pulsa **Desde tu rutina**, debajo del nombre, para abrirla. El botón indica el paso que prepara, como **Preparar publicación**. Al pulsarlo, se prepara la publicación, pero no se publica nada. Publícala desde el resultado. Si The Machine no puede publicarla por ti, el botón del resultado abre la página donde puedes hacerlo.

La tarea se crea en el área de la cuenta desde la que se enviaría, como Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la cambies de área.

Una rutina puede seguir tus [habilidades](skills.md) activadas, según lo que haga. Solo se leen completas las que correspondan. El resultado indica cuáles en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se muestra una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución recuerda el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para automatizar las lecturas que se repiten, como qué correos o cambios de GitHub revisar. En las siguientes ejecuciones, primero los lee mediante código sencillo. La IA solo selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina lee por su cuenta y la corrige. La encontrarás en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecución

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, también después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como el resto de tareas en segundo plano. **Ejecutar ahora** inicia la rutina enseguida, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando está listo. Si una ejecución se queda bloqueada o no puede iniciarse ese día, aparece como fallida y se vuelve a intentar en la siguiente ejecución.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia el nombre y lo que hace, pero conserva la frecuencia y los resultados anteriores. **Cambiar cuándo** permite escribir una nueva frecuencia con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones tienen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen debajo de tus rutinas, en **En pausa**. No se ejecuta después nada que se haya perdido mientras estaban pausadas. **Detener** finaliza la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si pulsas **Pedir cambios** en una tarea de una rutina o escribes en su chat una nota que deba aplicarse a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**, tanto en la tarea como debajo de la respuesta en su chat. Te mostrará qué cambiaría en las instrucciones de la rutina. La rutina solo cambiará cuando pulses **Cambiarla**. **Dejarla así** no hace ningún cambio. Si solo pides corregir ese borrador, no aparece ninguna opción.

## Avanzado: pasos de script

No hace falta escribir scripts: explica con tus propias palabras qué quieres que haga una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo aparece cuando la rutina tiene algún paso. **Consultar datos** ejecuta un comando primero, en su carpeta (o en tu carpeta personal si no indicas ninguna), durante un máximo de los segundos especificados. Lo que imprima se entrega a la rutina para que lo utilice. Si no hay instrucciones, el resultado será lo que imprima el comando.

Si dos ejecuciones seguidas fallan de la misma forma, tu Machine comprueba si hay una habilidad desactivada, un comando o una carpeta que falten o no estén accesibles, o una página de búsqueda que no exista. Si encuentra algo, te avisa una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudan cuando vuelve a funcionar. Si habías pausado la rutina, seguirá en pausa.

Los cortes temporales del servicio, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla un comando de Consultar datos, se muestra de la misma forma.

Cada comando debe ir en una sola línea y se ejecuta sin una shell: no se permiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Tanto las pruebas como **Pruébalo** también ejecutan Consultar datos y lo indican, pero siguen sin enviar ni guardar nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las leerá, pero nunca las cambiará, y te ofrecerá las que encajen como rutinas, en **Sugerido**. Cada una se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hiciste a la tarea y omite lo que haya enviado o publicado. Si una tarea ejecutaba un script o leía datos recopilados por un script, la rutina lo incorpora como Consultar datos. **Añadir** la convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por esa tarea. Si una tarea te recordaba que tenías que hacer algo, aparecerá en Tareas como una oferta para crear una tarea periódica.

Antes de añadir una sugerencia, puedes cambiarla desde el menú ⋯, con **Editar** y **Cambiar cuándo**, como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las instrucciones actuales para mostrar resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y sustituye el resultado anterior por el nuevo.

Puede haber hasta tres sugerencias a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo la desactiva si pulsas **Desactivar**. Puedes volver a activarla en OpenClaw. **Mantener** deja las dos en funcionamiento.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan cada semana;
- un canal de Slack muy activo en el que otras personas escriben cada semana;
- correos que reenvías de uno en uno a la misma persona, como correos del colegio o de actividades extraescolares a tu pareja. Un resumen semanal puede evitar que tengas que reenviarlos;
- la misma petición a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica lo que ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». También se ha ejecutado una vez para que veas un resultado real. Piensa en un resumen para el equipo, un informe antes de una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere tareas que sean específicas para ti y claramente útiles, como un resumen de noticias basado solo en tus propias newsletters, nunca uno genérico. Si nada encaja, no aparece ninguna sugerencia.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva por semana, sin enviarte notificaciones. Si eliges **No, gracias**, no volverá a mostrarte esa sugerencia. Los reenvíos y las respuestas se quedan en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si completas una tarea con cierta frecuencia, aparecerá una oferta para crear una tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día uno» y una rutina para «todos los viernes, dime qué oportunidades llevan tiempo sin avanzar».
