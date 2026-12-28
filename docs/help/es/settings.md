---
title: Ajustes
area: settings
summary: Dónde encontrar cada ajuste, desde el modo claro hasta la seguridad y tu cuenta.
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
Abre **Ajustes** con el engranaje de la parte superior. Estas son sus pestañas:

- **Cuenta**: **Tus direcciones** (las que cuentan como tuyas) y **Cerrar sesión**, en la parte superior. Si usas una Machine alojada, también encontrarás tu plan, facturas, copias de seguridad, Fleet, amistades, inicio de sesión y datos, además de **Cancelar plan** y **Eliminar la cuenta** al final. Si usas una Machine en tu propio ordenador, vinculada a la Network, encontrarás tu Fleet, nombre de usuario, amistades e inicio de sesión, cada uno con un enlace a esa sección de tu cuenta (inicia sesión allí), y **Eliminar la cuenta** al final. Si aún no está vinculada: **Unirse a la Network**, en la parte superior. Consulta [Planes y facturación](plans-and-billing.md).
- **General**: idioma y región, este dispositivo, entrada de voz, el navegador de tu Machine, tu Fleet, exportación e importación y la versión que usa. Si no aparece la pestaña Cuenta, **Unirse a la Network** está al final.
- **Seguridad**: Estándar o Prudente. Consulta [Niveles de seguridad](security-levels.md). También verás **Acceso de soporte** mientras esté activado: consulta [Contactar con soporte](get-support.md#support-access).
- **Actividad**: todo lo que The Machine ha hecho por ti, empezando por lo más reciente. Consulta [Actividad](activity.md).
- **Notificaciones**: qué recibes y dónde, y tu horario laboral. Consulta [Notificaciones](notifications.md) y [Horario laboral](work-hours.md).
- **Redacción**: firmas y tu forma de escribir. Consulta [Redacción](writing.md).
- **Apps**: las apps de The Machine para tu móvil y ordenador, y después Claude, ChatGPT y otras IA que hayas conectado, y lo que puede hacer cada una. En un ordenador, muestra la app de escritorio para Windows, Mac y Linux, con **Descargar** para Windows y Linux y **Mac App Store** para Mac. También indica cuál es la de **Este ordenador**. Consulta [La app móvil](mobile-app.md), [La app de escritorio](desktop-app.md) y [Conecta otras IA](ai-connections.md).
- **Modelo**: la IA que lee y redacta por ti, y sus límites. Consulta [Modelo](model.md). También encontrarás **Codex y Claude Code**: consulta [Pasa tareas a Claude Code o Codex](hand-to-agent.md). Y, más abajo, **Búsqueda por significado**.

Las pestañas sin contenido no se muestran.

## General

- **Idioma y región**: la **Región** determina cómo se muestran las fechas, horas y números (oct 24 o 24 oct). **Formato de hora** permite elegir el formato de 12 horas (2:05 PM) o de 24 horas (14:05). Las tareas, Telegram, el resumen y los mensajes del Fleet siguen estos dos ajustes. En una Machine alojada, se usa la zona horaria que elegiste al registrarte.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. Se selecciona inicialmente el idioma de tu navegador. El panel, la Ayuda, las notificaciones, Telegram, el resumen semanal y las tareas que redacta tu Machine cambian al idioma que elijas. Los textos anteriores no cambian. Tus compañeros reciben las preguntas del Fleet y de la familia en su propio idioma, y los borradores para otras personas mantienen el idioma de la conversación.
- **Este dispositivo**: **Instalar app**, **Notificaciones** con **Enviar una prueba** y **Modo claro**, solo para este navegador o móvil. Consulta [Instala la app y activa las notificaciones](phone-app.md). En [Omarchy](omarchy.md), también aparece **Tema de Omarchy**. De mediados de diciembre a principios de enero, **Estilo festivo** desactiva la nieve y el gorro del robot.
- **Entrada de voz**: cómo se convierten en texto tus palabras y qué voz se usa en **Hablar en directo**. Consulta [Entrada de voz](voice-input.md) y [Hablar en directo](talk-live.md).
- **Abrir el navegador de la Machine ↗**: el navegador que usa tu Machine para sitios como LinkedIn.
- **Reglas de Fleet**: consulta [Reglas para compartir](sharing-rules.md).
- **Exportar**:
  - **Todo**: todo lo que sabe tu Machine, en un archivo cifrado para guardarlo o trasladarlo, y **Importar** para añadir un archivo. Consulta [Trasladar a otro ordenador](moving.md).
  - **Conocimiento para otra IA**: lo que ha aprendido tu Machine, en archivos que puede leer cualquier IA. Consulta [Conocimiento para otra IA](knowledge-export.md).

## Versión

La versión que usa tu Machine. Las actualizaciones se instalan automáticamente. Cuando hay una versión nueva disponible en una Machine alojada, **Actualizar ahora** la instala enseguida. Tarda unos minutos y tus datos se conservan. **Código fuente** abre el código de la versión que usas.

En tu propio ordenador, una tarea programada instala cada nueva versión firmada en Linux, Windows y macOS. Si falla una actualización o se retrasa una semana, una tarea te lo avisa. Consulta [Usa The Machine en tu propio ordenador](self-hosted-setup.md).

## Búsqueda por significado

En **Ajustes**, **Modelo**. Encuentra correos, mensajes y notas por su tema, no solo por las palabras que contienen. En una Machine alojada, lo hace una IA pequeña que se ejecuta en la propia Machine, sin enviar nada a ningún sitio. Se activa a partir de 8 GB de memoria. Con 4 GB, actívala con el interruptor. Usa alrededor de medio gigabyte, así que puede ralentizar una Machine con mucho trabajo. Si está desactivada, la preparación de una tarea sigue buscando mensajes relacionados por sus palabras.

En tu propio ordenador, está en el bloque `embeddings` de `config.json`. Reinicia la Machine después de cambiarlo.

## En esta Machine

Si tu Machine funciona en tu propio ordenador, algunas tareas se hacen allí, desde un terminal:

- El archivo de ajustes, `config.json`: todos los ajustes en un solo lugar. Reinicia la Machine después de cambiar algo.
- `assistant connect`: añade una fuente, como `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: mensajes de Telegram. Consulta [Telegram](telegram.md).
- `assistant doctor`: lo comprueba todo e imprime una solución para cada problema. Mientras funciona el motor propio de The Machine, también indica cuánto ha hecho, qué ha fallado y, si usas OpenClaw, qué ha hecho OpenClaw. Solo muestra cifras.

## Tus direcciones

Todas las direcciones tuyas que ha encontrado la Machine: tus cuentas, alias de Gmail u Outlook, tu calendario y tus perfiles de Slack e Intercom. Los correos y las reuniones de cualquiera de ellas se consideran tuyos. **Quitar** elimina las que no sean tuyas.

Una dirección compartida, como info@ o un Google Group, nunca cuenta como tuya por sí sola. Si la Machine no está segura de una dirección, aparecerá en **Quizá tuyas**. Elige una opción:

- **Mía: solo yo la respondo**: cuenta como tuya. Los correos que recibas ahí pueden convertirse en tus tareas.
- **Del equipo: otros también la responden**: no cuenta como tuya. Los correos enviados solo a esa dirección no crean tareas ni borradores para ti. Aun así, completan el Graph.
- **No es mía**: no cuenta como tuya.

Elige según quién responda hoy. Una bandeja del equipo, como support@, es del equipo. Una como partnerships@, que solo respondes tú, es tuya. Cámbiala cuando otras personas también empiecen a responderla.

**Cambiar** en la fila de una dirección te permite cambiarla más adelante. Tu propia dirección de inicio de sesión siempre es tuya.

### Los dominios de tu empresa

Los dominios de tus propias direcciones cuentan como dominios de tu empresa. ¿También usas otro, como acme.co además de acme.com? Escríbelo en **Los dominios de tu empresa** y pulsa **Añadir**.

A partir de entonces, las personas de esos dominios son compañeros, nunca clientes: sus conversaciones no aparecen en el Graph del equipo y no se crea ninguna organización para ellas. **Quitar** elimina el dominio. No se pueden añadir dominios de correo gratuitos como gmail.com.

Un alias de Gmail tuyo también puede aparecer en el campo **De** de un borrador si Gmail confirma que puedes enviar mensajes desde esa dirección. Consulta [Gmail](gmail.md#what-it-can-send).
