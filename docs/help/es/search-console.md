---
title: Google Search Console
area: connections
summary: Consulta el rendimiento de tus sitios en Google Search con Google Search Console. Solo lee datos.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: bb720ee1c56fd8ce
---
## Qué datos lee

De cada sitio que sigues: clics, impresiones, tasa de clics y posición media por día. Lee los últimos 30 días cuando la conectas y, después, cada día nuevo. Google tarda dos o tres días en procesar los datos de un día, así que los más recientes tienen unos días.

Cada día nuevo también actualiza un resumen de los últimos 28 días: cómo se comparan con los 28 días anteriores, cuáles son tus búsquedas y páginas principales, y cuáles han ganado o perdido claramente clics. Google omite las búsquedas poco frecuentes, así que la suma de las búsquedas es inferior al total.

Pregunta por estos datos en el chat o consúltalos en Buscar. Nunca generan tareas.

## Qué puede hacer

Nada en Search Console. Solo lee datos y nunca cambia tus sitios, sitemaps ni usuarios.

## Qué permisos necesita

Permiso para consultar los datos de Search Console en la cuenta de Google que elijas. Es un inicio de sesión independiente: lo que esa cuenta ya hace aquí, como gestionar el correo y el calendario, no cambia.

Esa opción es **Iniciar sesión con Google**, tanto en las Machines que alojamos como en tu propio ordenador, una vez que lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer). Después, volverás por tu cuenta. Un ordenador que no esté vinculado usa tu propia app de Google.

## Conectarla

1. En el panel: **Conexiones**, **Analítica**, Google Search Console.
2. Pulsa **Iniciar sesión con Google**, elige la cuenta de Google con la que abres Search Console y permite el acceso.
3. Marca los sitios que quieras seguir, tantos como quieras, y pulsa **Seguir**. Los que hayan recibido clics en los últimos 28 días ya están marcados. Solo se puede seguir un sitio a la vez.

Una **Propiedad de dominio** incluye todo un dominio y todas sus direcciones. Un **Prefijo de URL** solo incluye las direcciones que empiezan exactamente por esa dirección. Si una dirección pertenece a un dominio de la lista, aparece debajo sin marcar: las cifras del dominio ya cuentan sus visitas. Márcala también para verla por separado. Cada una tiene sus propias cifras, así que no las sumes.

La lista de sitios se abre automáticamente cuando inicias sesión. ¿La has cerrado? En Search Console, dentro de **Conexiones**, encontrarás **Elegir sitios**. No se importarán datos hasta que elijas los sitios.

¿Ya te habías conectado con tu propia app de Google? Seguirá funcionando. **Reconectar** cambiará la conexión a **Iniciar sesión con Google** y conservará tus sitios y datos si eliges la misma cuenta de Google.

## Con tu propia app de Google

Solo en un ordenador que no esté vinculado a una cuenta. `assistant connect search_console` también sirve. Deja **Trabajo** o elige **Personal**, pulsa **Conectar**, elige la cuenta de Google, pulsa **Abrir Google** y permite el acceso allí.

Hazlo en la app de The Machine, desde el móvil o el ordenador: la configuración continuará automáticamente cuando permitas el acceso. Lo mismo ocurre en un navegador del ordenador de The Machine.

En otro navegador, pulsa **Abrir en la app de The Machine**: la configuración continuará allí y la página que dejaste se abrirá automáticamente. Si no tienes la app, hazlo directamente en esa página: permite el acceso y luego copia la dirección de la página que no se abre y pégala en el panel. Si la app no se abre, la página muestra estos pasos automáticamente.

¿Has cerrado la página de Google o has vuelto tarde? La configuración sigue abierta: pulsa **Abrir Google de nuevo**.

Si aparece un mensaje que indica que la API de Search Console está desactivada en tu proyecto de Google Cloud, pulsa **Abrir Google Cloud** allí. Inicia sesión con la cuenta con la que creaste tu aplicación de Google, pulsa **Habilitar**, espera un minuto y pulsa **Reintentar**. Si Google finaliza el inicio de sesión más adelante, Search Console te pedirá que vuelvas a iniciar sesión en **Conexiones**.

¿Tu sitio es nuevo en Search Console? Google puede tardar unos días en mostrar datos. La tarjeta lo indica y aparecerán automáticamente.

## Cambiar tus sitios

Abre Search Console desde **Conexiones**, **Detalles** y pulsa **Cambiar** junto a **Sitios**. No tienes que volver a iniciar sesión. Los sitios que desmarques dejarán de recibir datos nuevos, pero los que ya están aquí se conservan. **Reconectar** solo sirve para volver a iniciar sesión.

## Desconectarla

En el panel: **Conexiones**, abre Search Console y pulsa **Detalles**. Luego pulsa **Desconectar**. Se cierra el inicio de sesión en tu Machine. Lo que ya haya importado se conserva.
