---
title: Historial del navegador
area: connections
summary: The Machine for Chrome permite que tu Machine navegue en Chrome y comparta las páginas que visitas como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 825b342f6bd1f8d1
---
## Qué lee

El historial del navegador es opcional. Activa **Compartir el historial del navegador** en los ajustes de la extensión para compartirlo. Después, la extensión lee la dirección y el título de cada página que visitas, cuándo la visitaste y las palabras que buscas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de un `?` en una dirección, excepto las palabras que buscas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parezcan una clave, un código o un identificador largo y aleatorio, ni nada de lo que aparezca después.
- Direcciones con un nombre de usuario o una contraseña, páginas de inicio de sesión, contraseñas, invitaciones, restablecimiento de contraseñas, bancos y pagos, y direcciones locales.
- Páginas de facturación, facturas, pagos y pagos en caja de cualquier sitio: solo se incluye el sitio, sin el título.
- Títulos que contengan un código de un solo uso.
- Páginas de tu Machine.
- Los sitios que excluyas y todo lo que ocurra mientras el historial esté en pausa.

Estos filtros hacen todo lo posible, pero pueden dejar pasar algo privado. Si ocurre, excluye el sitio o quita la página.

También se incluyen las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las visitas de este navegador. Si dos navegadores envían la misma visita, solo se incluye una vez.

Al activar la opción, primero se envían las visitas de los últimos 7 días y, después, las nuevas visitas cada pocos minutos. Al desactivarla, la extensión deja de tener acceso a tu historial. Nunca se envía nada de los periodos en que estuvo desactivada.

## Qué hace con esos datos

Las visitas y búsquedas sirven de contexto: aparecen en las búsquedas, Preguntar y Hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan en tu Machine, protegidas, hasta que las quitas: pulsa **Quitar** en la extensión o elimínalas del historial del navegador (más abajo). Si tienes una Machine alojada, pasan por nuestros servidores de la UE.

Si una actualización cambia la forma en que tu Machine limpia las direcciones, tus navegadores tendrán que volver a conectarse y cada uno enviará de nuevo lo que aún conserve, hasta 90 días. No se pueden recuperar las visitas que tu navegador ya no guarda.

Tu Machine solo las comparte con el proveedor de IA que hayas elegido cuando buscas, preguntas o hablas.

El historial que compartes se queda en tu Machine. Cuando tu Machine navega para realizar una tarea, el contenido que lee en las páginas se envía a la IA que se encarga de esa tarea. Nunca se envía al Graph compartido de tu equipo ni a un Fleet de trabajo, ni a tu familia o tus amigos. Tampoco se incluye en la exportación de conocimientos ni al trasladarlo a otra Machine: conecta la extensión a la nueva Machine.

El historial del navegador es Personal. Si navegas por trabajo, cámbialo a Trabajo en su tarjeta.

## Qué puede hacer

Tu Machine puede navegar en Chrome para realizar una tarea, con tu sesión iniciada. Consulta **Navegación para tu Machine** más abajo. El historial del navegador solo lee.

## Conectarlo

1. Añade [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. También puedes instalar la extensión desde allí en Edge, Brave y Arc. Aún no está disponible en Firefox Add-ons. En la primera página se explica cómo funciona. No se inicia nada hasta que des tu consentimiento.
2. En el panel, abre **Conexiones** y después **Otras**. Elige Historial del navegador. Verás la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código caduca a los 10 minutos y solo se puede usar una vez.
4. Si también quieres compartir tu historial, activa **Compartir el historial del navegador** en los ajustes de la extensión. Entonces el navegador te pedirá permiso para acceder al historial.

¿Compartiste tu historial antes de que la extensión se llamara The Machine for Chrome? La actualización te pedirá una vez que aceptes el nuevo permiso para navegar. Hasta que lo aceptes en la página de extensiones de Chrome, Chrome mantendrá la extensión desactivada. No se pierde nada: cuando vuelva a estar activa, enviará las visitas del periodo en que estuvo desactivada.

Para que tu Machine también pueda navegar aquí, pulsa **Revisar** en el botón de la extensión y acepta. Si ya la habías conectado solo para compartir el historial, introduce un código nuevo de **Conexiones** en los ajustes de la extensión. La navegación tiene su propia clave; la clave del historial no la activa.

Antes de conectarse, la extensión muestra a qué Machine se enviará tu historial. Cada navegador envía los datos a una sola Machine. Para cambiarla, desconéctala primero.

Una Machine instalada en tu ordenador necesita una dirección `https`. Al conectarla, la extensión te pedirá permiso para acceder a esa dirección.

¿La cargaste manualmente desde un archivo zip antes de que estuviera disponible en la tienda? Elimina esa copia e instala la versión de la tienda: solo esa se actualiza automáticamente. Después, vuelve a conectarla.

## En la extensión

El botón de la extensión muestra las últimas páginas que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se incluya ese sitio a partir de ahora. **Pausar** deja de leer hasta que vuelvas a activar la opción. Las visitas durante la pausa nunca se envían. Si tu Machine no está lo bastante actualizada para eliminar páginas, en los ajustes aparecerá el mensaje «Tu Machine necesita una actualización». Las páginas se eliminarán cuando la tenga.

Si eliminas una página del historial del navegador, también se elimina de tu Machine y no vuelve a aparecer, ni siquiera después de volver a conectarla. Si visitas la página más adelante, sí se incluirá de nuevo. Al borrar todo el historial, también se borra de tu Machine. Si borras el historial de un periodo, no se elimina del todo de tu Machine: Chrome solo informa de las páginas que ya no tienen ninguna visita. Después, usa **Eliminar el historial compartido**.

Esto funciona cuando **Compartir el historial del navegador** está activado. Si eliminas visitas mientras está desactivado, no se eliminan de tu Machine. Bórralas allí: abre **Conexiones**, selecciona Historial del navegador y pulsa **Eliminar el historial compartido**. Se eliminarán todas las visitas que hayan compartido tus navegadores hasta ese momento y no volverán a aparecer. Las visitas posteriores sí se incluirán.

## Navegación para tu Machine

Cuando tu Machine necesite visitar un sitio web para realizar una tarea, puede usar Chrome con tu sesión iniciada:

- Tu Machine puede leer y usar las páginas de las pestañas que abre.
- Abre sus propias pestañas en una ventana y un grupo de pestañas llamados **Tu Machine está usando Chrome**. Solo usa esas pestañas, nunca las demás. Si arrastras una pestaña fuera del grupo, vuelve a ser tuya.
- Las páginas que abre no se comparten como parte de tu historial. Si está activado el uso compartido del historial, también se eliminan del historial de Chrome, salvo que tú también las hayas visitado.
- Lo que ve en sus pestañas, como el texto de una página, títulos, mensajes y capturas de pantalla, se envía a tu Machine para realizar la tarea y, desde allí, al proveedor de IA configurado para esa tarea, incluso si el uso compartido del historial está desactivado. Las direcciones web de los datos del navegador se acortan. Puede tratarse de cualquier información que aparezca en tus cuentas, como mensajes o datos de salud y financieros.
- En sus pestañas, los sitios conservan los permisos que ya les hayas dado en Chrome, como el acceso a archivos, la cámara o tu ubicación. Tu Machine no puede usar las cookies de Chrome, elegir archivos de tu ordenador ni cambiar los ajustes de Chrome. Las reglas de aprobación son las mismas que en su propio navegador.
- Tu Machine nunca abre páginas de tu ordenador ni de tu red doméstica.
- Una solicitud a un nombre público aún puede llegar a un dispositivo de tu red antes de que Chrome compruebe la dirección. También se pueden leer o usar los datos guardados por un sitio y los procesos en segundo plano de Chrome. Las pestañas de tu Machine no abren conexiones WebSockets ni WebTransport.
- En Chrome, el acceso de la extensión a sitios debe estar configurado como **En todos los sitios**. Si lo limitas, la navegación se desactiva de inmediato y sus pestañas se cierran hasta que vuelvas a activar ese permiso.
- No puede leer ni cambiar el portapapeles, ni siquiera en un sitio al que le hayas dado permiso.
- Mientras usa una pestaña, Chrome muestra una barra que indica que The Machine for Chrome ha empezado a depurar este navegador. Es normal. Si cierras la barra, detienes tu Machine.
- El icono de la extensión muestra ON. **Detener** en el botón de la extensión detiene la navegación de inmediato: sus pestañas se cierran y la tarea continúa en el navegador propio de tu Machine. **Permitir que navegue aquí** vuelve a activarla. Si desconectas la extensión o retiras el permiso, también se cierran sus pestañas. Cuando Chrome reinicia la extensión, sus pestañas se cierran y la tarea continúa en una ventana nueva.
- La ventana solo contiene sus propias pestañas. Cualquier otra pestaña que haya allí se cierra de inmediato. Si arrastras una pestaña fuera de la ventana, puedes conservarla: tu Machine no volverá a usarla.
- **Navegar con** en la extensión o en la tarjeta: **Prefiero este ordenador** usa Chrome siempre que esté abierto. **Prefiero mi Machine** usa el navegador propio de tu Machine y solo recurre a Chrome cuando se lo pides. Si Google rechaza el inicio de sesión de tu Machine, el diálogo te ofrece la opción de intentarlo en Chrome. Mientras Chrome esté prestando servicio para esa tarea, cualquier chat que navegue al mismo tiempo también lo usará.
- Los pasos de una tarea indican cuándo cambia de un navegador a otro.

Funciona en Chrome, Edge, Brave y Arc, pero no en Firefox.

## Quitar un navegador

En el panel, abre **Conexiones**, selecciona Historial del navegador y pulsa **Quitar** junto al navegador. Dejará de enviar datos de inmediato. Los datos que ya haya enviado se conservarán.

En la extensión, pulsa **Desconectar** para hacer lo mismo desde el navegador. Si no se puede conectar con tu Machine, la extensión te lo indicará y volverá a intentarlo automáticamente. Si desconectas el Historial del navegador desde su tarjeta, se desconectarán todos los navegadores. También ocurre al restaurar tu Machine desde una copia de seguridad: tendrás que volver a conectar cada navegador.
