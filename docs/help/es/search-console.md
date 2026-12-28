---
title: Google Search Console
area: connections
summary: Consulta el rendimiento de tus sitios en Google Search con Google Search Console. Solo lee datos.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: 07f0357171e8d56a
---
## Qué datos lee

De cada sitio que sigues: clics, impresiones, tasa de clics y posición media por día. Lee los últimos 30 días cuando la conectas y, después, cada día nuevo. Google tarda dos o tres días en procesar los datos de un día, así que los más recientes tienen unos días.

Cada día nuevo también actualiza un resumen de los últimos 28 días: cómo se comparan con los 28 días anteriores, cuáles son tus búsquedas y páginas principales, y cuáles han ganado o perdido claramente clics. Google omite las búsquedas poco frecuentes, así que la suma de las búsquedas es inferior al total.

Pregunta por estos datos en el chat o consúltalos en Buscar. Nunca generan tareas.

## Qué puede hacer

Nada en Search Console. Solo lee datos y nunca cambia tus sitios, sitemaps ni usuarios.

## Qué permisos necesita

Permiso para consultar los datos de Search Console en la cuenta de Google que elijas. Es un inicio de sesión independiente: lo que esa cuenta ya hace aquí, como gestionar el correo y el calendario, no cambia.

Funciona en una Machine que tengas en tu propio ordenador, cuando conectas Gmail o Google Calendar con tu propia aplicación de Google. Las Machines que alojamos todavía no ofrecen esta opción.

## Conectarla

1. En el panel: **Conexiones**, **Analítica**, Google Search Console. En tu propio ordenador, `assistant connect search_console` hace lo mismo.
2. Deja **Trabajo** seleccionado (o elige **Personal**) y pulsa **Conectar**.
3. Elige la cuenta de Google con la que accedes a Search Console, pulsa **Abrir Google** y permite el acceso allí.
4. Marca tantos sitios como quieras seguir y pulsa **Seguir**. Ya están marcados los que han recibido clics en los últimos 28 días.

Una **Propiedad de dominio** incluye todo un dominio y todas sus direcciones. Un **Prefijo de URL** solo incluye las direcciones que empiezan exactamente por esa dirección. Si una dirección pertenece a un dominio de la lista, aparece debajo sin marcar: las cifras del dominio ya cuentan sus visitas. Márcala también para verla por separado. Cada una tiene sus propias cifras, así que no las sumes.

En un navegador del ordenador de tu Machine, el proceso continúa automáticamente cuando hayas permitido el acceso. En tu móvil o en otro ordenador, el navegador acaba en una página que no se abre. Es normal: copia la dirección de esa página, vuelve al panel y pulsa **Pegar**. ¿Has cerrado la página de Google o has vuelto más tarde? La configuración sigue abierta: pulsa **Abrir Google de nuevo**.

Si aparece un mensaje que indica que la API de Search Console está desactivada en tu proyecto de Google Cloud, pulsa **Abrir Google Cloud** allí. Inicia sesión con la cuenta con la que creaste tu aplicación de Google, pulsa **Habilitar**, espera un minuto y pulsa **Reintentar**. Si Google finaliza el inicio de sesión más adelante, Search Console te pedirá que vuelvas a iniciar sesión en **Conexiones**.

## Cambiar tus sitios

Abre Search Console desde **Conexiones**, **Detalles** y pulsa **Cambiar** junto a **Sitios**. No tienes que volver a iniciar sesión. Los sitios que desmarques dejarán de recibir datos nuevos, pero los que ya están aquí se conservan. **Reconectar** solo sirve para volver a iniciar sesión.

## Desconectarla

En el panel: **Conexiones**, abre Search Console y pulsa **Detalles**. Luego pulsa **Desconectar**. Se cierra el inicio de sesión en tu Machine. Lo que ya haya importado se conserva.
