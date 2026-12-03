---
title: Historial de navegación
area: connections
summary: Las páginas que visitas y lo que buscas en Google a través de la extensión de navegador de The Machine. Solo sirve de contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 8b0e59b2c86bae17
---
## Qué lee

La dirección y el título de cada página que visitas en un navegador con la extensión de The Machine, cuándo la visitaste y las palabras de tus búsquedas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de `?` en una dirección, excepto las palabras que buscas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parecen una clave, un código o un identificador largo y aleatorio, y todo lo que aparece después.
- Direcciones con nombre de usuario o contraseña, páginas para iniciar sesión, de contraseñas, invitaciones, restablecimiento, bancos y pagos, y direcciones locales.
- Páginas de facturación, facturas, pagos y pago final de cualquier sitio: solo se guarda el sitio, sin título.
- Títulos que incluyan un código de un solo uso.
- Las páginas de tu Machine.
- Los sitios que excluyas y todo lo que ocurra mientras esté en pausa.

Estos filtros hacen todo lo posible, pero puede que se les escape algo privado. Si pasa, excluye el sitio o elimina la página.

También se incluyen las visitas que el navegador sincroniza desde tus otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las visitas de este navegador. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Al conectarte, primero se importan los últimos 7 días y, después, las visitas nuevas cada pocos minutos.

## Qué hace con esos datos

Las visitas y búsquedas sirven de contexto: aparecen en las búsquedas, Preguntar y Hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan cifradas en tu Machine hasta que las elimines: pulsa **Quitar** en la extensión o bórralas del historial del navegador (consulta más abajo). Si usas una Machine alojada, pasan por nuestros servidores de la UE.

Tu Machine solo las usa con el proveedor de IA que hayas elegido cuando buscas, preguntas o hablas. Nunca se envían al Graph compartido de tu equipo ni a un Fleet de trabajo, a tu familia o amistades, ni a una IA conectada. No se incluyen en la exportación de conocimientos ni en el traslado a otra Machine: conecta la extensión a la nueva Machine.

El historial de navegación es Personal. Si navegas por trabajo, cámbialo a Trabajo en su tarjeta.

## Qué puede hacer

Nada en tu navegador. Solo lee tu historial.

## Conectarlo

1. Instala la extensión de navegador de The Machine en Chrome, Edge o Firefox (hasta que esté en la tienda, consulta «Antes de que esté en la tienda» más abajo). En la primera página te explica qué lee. No lee nada hasta que aceptes. Solo entonces solicita acceso al historial del navegador.
2. En el panel, abre **Conexiones** y luego **Otras**, y selecciona Historial de navegación. Verás la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código funciona durante 10 minutos y solo se puede usar una vez.

Antes de conectarte, la extensión muestra a qué Machine se enviará tu historial. Cada navegador solo envía datos a una Machine. Para cambiarla, desconéctala primero.

Una Machine en tu propio ordenador necesita una dirección `https`. La extensión te pide permiso para acceder a esa dirección al conectarla.

## Antes de que esté en la tienda

Hasta que la extensión esté en Chrome Web Store, instálala manualmente en Chrome o Edge:

1. Descarga `the-machine-browser-extension-<version>.zip` de la versión más reciente en [GitHub](https://github.com/Salesflare/TheMachine/releases) y descomprímelo.
2. Abre `chrome://extensions` (en Edge, `edge://extensions`) y activa el modo para desarrolladores.
3. Haz clic en Cargar descomprimida y selecciona la carpeta descomprimida.

No se actualizará automáticamente, así que cambia a la versión de la tienda cuando esté disponible. Firefox solo instala extensiones firmadas, así que allí solo estará disponible en la tienda.

## En la extensión

El botón de la extensión muestra las últimas páginas que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se incluyan las páginas de ese sitio a partir de entonces. **Pausar** detiene la lectura hasta que la reanudes. Las visitas mientras está en pausa nunca se envían.

Si borras el historial del navegador, esas mismas páginas también se eliminan de tu Machine y no vuelven, tampoco al conectarla otra vez. Si vuelves a visitar una página, esa visita sí se incluye. Si borras todo el historial, también se borra todo de tu Machine.

## Quitar un navegador

En el panel, abre **Conexiones**, selecciona Historial de navegación y pulsa **Quitar** junto al navegador. Dejará de enviar datos de inmediato. Lo que ya haya enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede acceder a tu Machine, la extensión te lo indica y vuelve a intentarlo automáticamente. Si desconectas Historial de navegación desde su tarjeta, se desconectan todos los navegadores. También ocurre al restaurar tu Machine desde una copia de seguridad: tendrás que conectar de nuevo cada navegador.
