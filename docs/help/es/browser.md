---
title: Historial del navegador
area: connections
summary: Las páginas que visitas y lo que buscas en Google a través de la extensión de navegador de The Machine. Solo se usan como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e35eb132cafc2148
---
## Qué lee

La dirección y el título de cada página que visitas en un navegador con la extensión de The Machine, cuándo la visitaste y las palabras que buscas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Las ventanas de incógnito y privadas.
- Todo lo que aparece después de un `?` en una dirección, excepto las palabras que buscas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Las partes de una dirección que parecen una clave, un código o un identificador aleatorio largo, ni nada de lo que aparece después.
- Las direcciones con nombre de usuario o contraseña, las páginas para iniciar sesión, restablecer contraseñas, aceptar invitaciones, de bancos y de pagos, ni las direcciones locales.
- Las páginas de facturación, facturas, pagos y pago final de cualquier sitio: solo se registra el sitio, sin título.
- Los títulos que contienen un código de un solo uso.
- Las páginas de tu Machine.
- Los sitios que excluyes y todo lo que ocurre mientras está en pausa.

Estos filtros funcionan lo mejor posible, pero pueden pasar por alto algo privado. Si ocurre, excluye el sitio o elimina la página.

También se incluyen las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las de este navegador. Si dos de tus navegadores envían la misma visita, solo se registra una vez.

Al conectarla, primero se importan las visitas de los últimos 7 días y, después, las nuevas cada pocos minutos.

## Qué hace con esos datos

Las visitas y búsquedas sirven como contexto: aparecen en las búsquedas, en Preguntar y en Hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se conservan cifradas en tu Machine durante un año. Si tienes una Machine alojada, pasan por nuestros servidores de la UE.

Tu Machine solo las usa con el proveedor de IA que hayas elegido cuando haces una búsqueda, preguntas o hablas. Nunca se envían al Graph compartido de tu equipo ni a un Fleet de trabajo, a tu familia o amistades, ni a una IA conectada. No se incluyen en la exportación de conocimiento ni al cambiar a otra Machine: conecta la extensión a la nueva Machine.

El historial del navegador es Personal. Si navegas por trabajo, cámbialo a Work en su ficha.

## Qué puede hacer

Nada en tu navegador. Solo lee tu historial.

## Conectarla

1. Instala la extensión de navegador de The Machine en Chrome, Edge o Firefox. Mientras no esté en la tienda, consulta «Antes de que esté en la tienda». En la primera pantalla se indica qué lee. No lee nada hasta que aceptas y, solo entonces, pide permiso al navegador para acceder a tu historial.
2. En el panel, abre **Conexiones**, luego **Otras** y elige Historial del navegador. Ahí aparecen la dirección de tu Machine y un código.
3. Introduce la dirección y el código en la extensión. El código solo funciona una vez y durante 10 minutos.

Antes de conectarse, la extensión muestra a qué Machine se enviará tu historial. Cada navegador solo puede enviar datos a una Machine. Para cambiarla, desconéctala primero.

Una Machine en tu propio ordenador necesita una dirección `https`. Al conectarte, la extensión pide permiso para acceder a esa dirección.

## Antes de que esté en la tienda

Hasta que la extensión esté en Chrome Web Store, instálala manualmente en Chrome o Edge:

1. Descarga `the-machine-browser-extension-<version>.zip` de la versión más reciente en [GitHub](https://github.com/Salesflare/TheMachine/releases) y descomprímelo.
2. Abre `chrome://extensions` (en Edge, `edge://extensions`) y activa **Modo para desarrolladores**.
3. Haz clic en **Cargar descomprimida** y selecciona la carpeta descomprimida.

No se actualizará automáticamente, así que cambia a la versión de la tienda cuando esté disponible. Firefox solo instala extensiones firmadas, así que allí solo está disponible desde la tienda.

## En la extensión

El botón de la extensión muestra las últimas páginas que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se envíen datos de un sitio a partir de ese momento. **Pausar** deja de leer hasta que lo vuelvas a activar. Las visitas durante la pausa nunca se envían.

Si borras el historial en el navegador, esas mismas páginas también se eliminan de tu Machine y no vuelven, ni siquiera al conectarla otra vez. Si visitas la página más adelante, esa visita sí se registra. Si borras todo el historial, también se borra todo de tu Machine.

## Quitar un navegador

En el panel, abre **Conexiones**, entra en Historial del navegador y selecciona **Quitar** junto al navegador. Dejará de enviar datos de inmediato. Lo que ya haya enviado se queda.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede acceder a tu Machine, la extensión te lo indica y vuelve a intentarlo automáticamente. Si desconectas Historial del navegador desde su ficha, se desconectan todos los navegadores. Lo mismo ocurre si restauras tu Machine desde una copia de seguridad: vuelve a conectar cada navegador.
