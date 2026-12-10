---
title: Historial de navegación
area: connections
summary: The Machine para Chrome permite que tu Machine navegue en Chrome y puede compartir las páginas que visitas como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: c80495f13e023e09
---
## Qué lee

El historial de navegación es opcional. Activa **Compartir el historial de navegación** en los ajustes de la extensión para compartirlo. Después, la extensión lee la dirección y el título de cada página que visitas, cuándo la has visitado y las palabras de tus búsquedas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de un `?` en una dirección, excepto las palabras de tus búsquedas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parecen una clave, un código o un identificador aleatorio largo, ni nada de lo que aparece después.
- Direcciones con nombre de usuario o contraseña, páginas de inicio de sesión, contraseñas, invitaciones, restablecimientos, bancos y pagos, ni direcciones locales.
- Páginas de facturación, facturas, pagos y finalización de compra de cualquier sitio. Solo se añade el sitio, sin título.
- Títulos que contienen un código de un solo uso.
- Las páginas de tu propia Machine.
- Los sitios que excluyas y todo lo que ocurra mientras el historial esté en pausa.

Estos filtros funcionan lo mejor posible, pero pueden dejar pasar algo privado. Si ocurre, excluye el sitio o quita la página.

También se añaden las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las visitas de este navegador. Si dos de tus navegadores envían la misma visita, solo se añade una vez.

Al activarlo, primero se envían los últimos 7 días y, después, las visitas nuevas cada pocos minutos. Al desactivarlo, la extensión deja de tener acceso a tu historial. Nunca se envía nada de mientras estuvo desactivado.

## Qué hace con esos datos

Las visitas y búsquedas sirven de contexto: aparecen en las búsquedas, Preguntar y Hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan cifradas en tu Machine hasta que las quites: **Quitar** en la extensión o eliminarlas del historial de tu navegador (consulta más abajo). Si usas una Machine alojada, pasan por nuestros servidores en la UE.

Si una actualización cambia la forma en que tu Machine limpia las direcciones, tus navegadores tendrán que volver a conectarse y cada uno volverá a enviar lo que aún conserve (hasta 90 días). El historial que tu navegador ya no conserva no se puede recuperar.

Tu Machine las usa con el proveedor de IA que hayas elegido solo cuando buscas, preguntas o hablas.

El historial que compartes se queda en tu Machine. Cuando tu Machine navega para realizar una tarea, lo que lee en las páginas se envía a la IA que realiza esa tarea. Nunca se envía al Graph compartido de tu equipo ni a un Fleet de trabajo, ni a tu familia o amigos. No se incluye en la exportación de conocimientos ni al cambiar a otra Machine. En su lugar, conecta la extensión a la nueva Machine.

El historial de navegación es Personal. Si navegas por trabajo, cambia su categoría a Trabajo en la ficha.

## Qué puede hacer

Tu Machine puede navegar en Chrome para realizar una tarea, con tu sesión iniciada. Consulta **Navegación para tu Machine** más abajo. El historial de navegación solo lee.

## Conectarla

1. Añade [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. Edge, Brave y Arc también permiten instalarla desde allí. Aún no está disponible en Firefox Add-ons. En la primera página se explica cómo funciona. No se activa nada hasta que des tu consentimiento.
2. En el panel, abre **Conexiones**, luego **Otras** y elige Historial de navegación. Aparecerán la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código solo se puede usar una vez y caduca a los 10 minutos.
4. Para compartir también tu historial, activa **Compartir el historial de navegación** en los ajustes de la extensión. El navegador te pedirá permiso para acceder al historial.

¿Compartiste tu historial antes de que la extensión se llamara The Machine for Chrome? La actualización te pedirá una vez que aceptes su nuevo permiso para navegar. Hasta que lo aceptes en la página de extensiones de Chrome, Chrome mantendrá la extensión desactivada. No se pierde nada: cuando vuelva a activarse, enviará las visitas de mientras estuvo desactivada.

Para que tu Machine también pueda navegar aquí, pulsa **Revisar** en el botón de la extensión y acepta. Si antes la conectaste solo para compartir tu historial, introduce un código nuevo de **Conexiones** en los ajustes de la extensión. La navegación tiene su propia clave; la clave del historial no puede activarla.

Antes de conectarse, la extensión muestra a qué Machine se enviará el historial. Un navegador solo puede enviar datos a una Machine. Para cambiarla, desconecta primero.

Una Machine instalada en tu propio ordenador necesita una dirección `https`. Al conectarte, la extensión te pedirá permiso para acceder a esa dirección.

¿La instalaste manualmente desde un archivo zip antes de que estuviera en la tienda? Quita esa copia e instala la de la tienda: solo la versión de la tienda se actualiza automáticamente. Después, vuelve a vincularla.

## En la extensión

El botón de la extensión muestra las páginas más recientes que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se incluya ese sitio a partir de ahora. **Pausar** detiene la lectura hasta que la vuelvas a activar. Las visitas hechas mientras estaba en pausa nunca se envían. Si tu Machine es demasiado antigua para eliminar visitas, en los ajustes aparecerá «Tu Machine necesita una actualización». Se eliminarán cuando se actualice.

Cuando eliminas una página del historial de tu navegador, también se elimina de tu Machine y no vuelve a aparecer, ni siquiera después de conectarte de nuevo. Si visitas la página más adelante, esa visita sí se añade. Al borrar todo el historial, también se borra de tu Machine. Si borras un intervalo de tiempo, no se elimina todo de tu Machine: Chrome solo informa de las páginas que ya no tienen ninguna visita. Después, usa **Eliminar el historial compartido**.

Esto funciona mientras **Compartir el historial de navegación** esté activado. El historial que elimines mientras esté desactivado no se elimina de tu Machine. Bórralo allí: abre **Conexiones**, elige Historial de navegación y pulsa **Eliminar el historial compartido**. Se borrará todo lo que hayan compartido tus navegadores hasta ese momento y no se podrá recuperar. Las visitas posteriores sí se añadirán.

## Navegación para tu Machine

Cuando tu Machine necesita un sitio web para realizar una tarea, puede usar Chrome con tu sesión iniciada:

- Tu Machine puede leer y usar las páginas de las pestañas que abre.
- Abre sus propias pestañas en una ventana y un grupo de pestañas llamados **Tu Machine está usando Chrome**. Solo usa esas pestañas, nunca las demás. Si arrastras una pestaña fuera del grupo, vuelve a ser tuya.
- Las páginas que abre no se comparten como parte de tu historial. Si compartir el historial está activado, también se eliminan del historial de Chrome, a menos que tú también las hayas visitado.
- Lo que ve en sus pestañas, como el texto de una página, títulos, mensajes y capturas de pantalla, se envía a tu Machine para realizar la tarea y, desde allí, al proveedor de IA configurado para esa tarea. Esto también ocurre si compartir el historial está desactivado. Las direcciones web de los datos del navegador se acortan. Esos datos pueden incluir cualquier cosa que aparezca en tus cuentas, como mensajes, información de salud o datos financieros.
- En sus pestañas, los sitios conservan los permisos que ya les hayas concedido en Chrome, como abrir archivos, usar la cámara o acceder a tu ubicación. No puede usar las cookies de Chrome, seleccionar archivos de tu ordenador ni cambiar los ajustes de Chrome. Sus reglas de aprobación son las mismas que en su propio navegador.
- No puede abrir páginas de este ordenador ni de tu red local, como las de tu router o impresora. Activa **Sitios privados** en los ajustes de la extensión para permitirlo. Aun así, puede acceder a dispositivos de tu red mediante nombres públicos, y puede leer o usar los datos guardados por el propio sitio y los procesos en segundo plano de Chrome. Si desactivas Sitios privados, sus pestañas no abren WebSockets.
- La extensión debe tener el acceso a sitios configurado como **En todos los sitios** en Chrome. Si lo limitas, la navegación se desactiva inmediatamente y sus pestañas se cierran hasta que vuelvas a activarla.
- No puede leer ni cambiar el portapapeles, ni siquiera en sitios a los que le hayas dado permiso.
- Mientras usa una pestaña, Chrome muestra una barra con el mensaje «The Machine for Chrome ha empezado a depurar este navegador». Es normal. Si cierras la barra, detienes tu Machine.
- El distintivo de la extensión muestra ON. **Detener** en el botón de la extensión la detiene al instante: sus pestañas se cierran y la tarea continúa en el navegador propio de tu Machine. **Permitir que navegue aquí** vuelve a permitirlo. Al desconectarla o revocar el permiso, también se cierran sus pestañas. Cuando Chrome reinicia la extensión, sus pestañas se cierran y la tarea continúa en una ventana nueva.
- Su ventana solo contiene sus propias pestañas. Cualquier otra pestaña que haya allí se cierra al instante. Arrastra una pestaña fuera de la ventana para conservarla: tu Machine no volverá a usarla.
- **Navegar con** en la extensión o en la ficha: **Prefiero este ordenador** usa Chrome siempre que esté abierto. **Prefiero mi Machine** usa el navegador propio de tu Machine y solo usa Chrome cuando se lo pides. Si Google rechaza el inicio de sesión de tu Machine, el diálogo de inicio de sesión te ofrece probar con Chrome. Mientras use Chrome para esa tarea, cualquier chat que navegue al mismo tiempo también usará Chrome.
- Los pasos de una tarea indican cuándo cambia de un navegador al otro.

Funciona en Chrome, Edge, Brave y Arc, pero no en Firefox.

## Quitar un navegador

En el panel, abre **Conexiones**, elige Historial de navegación y pulsa **Quitar** junto al navegador. Dejará de enviar datos de inmediato. Lo que ya haya enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no puede conectarse con tu Machine, la extensión te lo indicará y volverá a intentarlo automáticamente. Si desconectas el Historial de navegación desde su ficha, se desconectarán todos los navegadores. También ocurre al restaurar tu Machine desde una copia de seguridad: tendrás que volver a conectar cada navegador.
