---
title: Ajustes
area: settings
summary: Dónde encontrar cada ajuste, desde el modo claro hasta la seguridad y tu cuenta.
covers: settings:general
code: dashboard.html
order: 1
translated: 67bbd4f54042fb32
---
Abre **Ajustes** con el engranaje de la parte superior. Estas son sus pestañas:

- **Cuenta**: **Tus direcciones** (las que cuentan como tuyas) y **Cerrar sesión**, en la parte superior. Si tienes una Machine alojada, también encontrarás tu plan, las facturas, Fleet, amigos, inicio de sesión y datos, además de **Cancelar plan** y **Eliminar la cuenta**, al final del todo. Si tienes una Machine en tu propio ordenador, vinculada a la Network, encontrarás tu Fleet, nombre de usuario, amigos e inicio de sesión, cada uno con un enlace que abre esa sección de tu cuenta (inicia sesión allí), y **Eliminar la cuenta** al final. Si aún no está vinculada: **Unirse a la Network**, en la parte superior. Consulta [Planes y facturación](plans-and-billing.md).
- **General**: idioma y región, este dispositivo, entrada de voz, el navegador de tu Machine, tu Fleet, exportación e importación y la versión que ejecuta. Si no aparece la pestaña Cuenta, **Unirse a la Network** está al final.
- **Seguridad**: Estándar o Cuidadoso. Consulta [Niveles de seguridad](security-levels.md). También encontrarás **Acceso de soporte** mientras esté activado: consulta [Contactar con soporte](get-support.md#support-access).
- **Actividad**: todo lo que ha hecho The Machine por ti, empezando por lo más reciente. Consulta [Actividad](activity.md).
- **Notificaciones**: qué recibes y dónde, y tu horario laboral. Consulta [Notificaciones](notifications.md) y [Horario laboral](work-hours.md).
- **Redacción**: firmas y tu forma de escribir. Consulta [Redacción](writing.md).
- **Habilidades**: instrucciones que sigue tu Machine. Consulta [Habilidades](skills.md).
- **Apps**: las apps de The Machine para tu móvil y ordenador, las de Claude, ChatGPT y otras IA que hayas conectado, y lo que puede hacer cada una. En un ordenador, se muestra la app de escritorio para Windows, Mac y Linux, con **Descargar** para Windows y Linux y **Mac App Store** para Mac. También se indica cuál corresponde a **Este equipo**. Consulta [La app para móvil](mobile-app.md), [La app de escritorio](desktop-app.md) y [Conectar otras IA](ai-connections.md).
- **Modelo**: la IA que lee y redacta por ti, y sus límites. Consulta [Modelo](model.md). También encontrarás **Codex y Claude Code**: consulta [Pasar a Claude Code o Codex](hand-to-agent.md). Y **Búsqueda por significado**, más abajo.

Las pestañas que no tienen contenido se ocultan.

## General

- **Idioma y región**: la **Región** determina cómo se muestran las fechas, las horas y los números (24 oct o 24 oct). **Formato de hora** permite elegir entre el formato de 12 horas (2:05 PM) y el de 24 horas (14:05). Las tareas, Telegram, el resumen y los mensajes de Fleet siguen estos ajustes. Una Machine alojada empieza con la zona horaria que elegiste al registrarte.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. Al principio se usa el idioma del navegador. El panel, Ayuda, las notificaciones, Telegram, el resumen semanal y las tareas que redacta tu Machine cambian al idioma que elijas. Los textos anteriores no cambian. Tus compañeros reciben en su propio idioma las preguntas de Fleet y Family, y los borradores para otras personas se mantienen en el idioma de la conversación.
- **Este dispositivo**: **Instalar app**, **Notificaciones**, con **Enviar una prueba**, y **Modo claro**, solo para este navegador o móvil. Consulta [Instala la app y activa las notificaciones](phone-app.md). En [Omarchy](omarchy.md), también encontrarás **Tema de Omarchy**.
- **Entrada de voz**: cómo se convierte en texto lo que dices y qué voz usa Hablar en directo. Consulta [Entrada de voz](voice-input.md) y [Hablar en directo](talk-live.md).
- **Abrir el navegador de la Machine ↗**: el navegador que usa tu Machine para sitios como LinkedIn.
- **Reglas de Fleet**: consulta [Reglas para compartir](sharing-rules.md).
- **Exportar**:
  - **Todo**: todo lo que sabe tu Machine, en un solo archivo cifrado para trasladarlo o guardarlo, y **Importar** para cargar uno. Consulta [Pasar a otro ordenador](moving.md).
  - **Conocimiento para otra IA**: lo que ha aprendido tu Machine, en archivos que cualquier IA puede leer. Consulta [Conocimiento para otra IA](knowledge-export.md).

## Versión

La versión que ejecuta tu Machine. Las actualizaciones se instalan automáticamente. Cuando hay una versión más reciente para una Machine alojada, **Actualizar ahora** la instala de inmediato. Tarda unos minutos y tus datos se conservan.

En tu propio ordenador, una tarea nocturna instala cada nueva versión firmada en Linux, Windows y macOS. Si una actualización falla o lleva una semana de retraso, se crea una tarea para avisarte. Consulta [Ejecuta The Machine en tu propio ordenador](self-hosted-setup.md).

## Búsqueda por significado

En **Ajustes**, **Modelo**. Encuentra correos, mensajes y notas por su tema, no solo por las palabras que contienen. En una Machine alojada, lo hace una pequeña IA en la propia Machine y no se envía nada a ningún sitio. Está activada a partir de 8 GB de memoria. Con 4 GB, actívala con su interruptor. Usa aproximadamente medio gigabyte, así que una Machine con mucha actividad puede ralentizarse. Si está desactivada, la preparación de una tarea sigue buscando mensajes relacionados por palabras.

En tu propio ordenador, está en el bloque `embeddings` de `config.json`. Reinicia la Machine después de hacer un cambio.

## En esta Machine

Cuando tu Machine se ejecuta en tu propio ordenador, algunas tareas se hacen allí, desde un terminal:

- El archivo de ajustes, `config.json`: todos los ajustes en un mismo sitio. Reinicia la Machine después de hacer un cambio.
- `assistant connect`: añade una fuente, como `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: mensajes en Telegram. Consulta [Telegram](telegram.md).
- `assistant doctor`: lo comprueba todo e indica cómo solucionar cada problema.

## Tus direcciones

Todas las direcciones tuyas que ha encontrado tu Machine: tus cuentas, alias de Gmail o Outlook, tu calendario y tus perfiles de Slack e Intercom. Los correos y las reuniones de cualquiera de ellas cuentan como tuyos. **Quitar** elimina las que no sean tuyas.

Una dirección compartida, como info@ o un grupo de Google, nunca cuenta por sí sola. Las direcciones sobre las que tu Machine no está segura aparecen en **Quizá tuyas**. Elige una opción:

- **Mía: solo yo la respondo**: cuenta como tuya. Los correos que recibas en ella pueden convertirse en tus tareas.
- **Del equipo: otros también la responden**: no es tuya. Los correos que solo se hayan enviado a esa dirección no crean tareas ni borradores para ti. Aun así, completan Graph.
- **No es mía**: no contará como tuya.

Elige según quién responda hoy. Una bandeja de equipo como support@ pertenece al equipo. Una como partnerships@, que solo respondes tú, es tuya. Cámbiala cuando también empiecen a responder otras personas.

**Cambiar**, en la fila de la dirección, permite cambiarla más adelante. La dirección que usas para iniciar sesión siempre es tuya.

### Los dominios de tu empresa

Los dominios de tus propias direcciones cuentan como dominios de tu empresa. ¿También usas otro, como acme.co además de acme.com? Escríbelo en **Los dominios de tu empresa** y pulsa **Añadir**.

A partir de entonces, las personas de esos dominios se consideran compañeros, nunca clientes: sus conversaciones no aparecen en Graph del equipo y no se crea ninguna organización para ellas. **Quitar** elimina el dominio. No se pueden añadir dominios de correo gratuitos como gmail.com.

Un alias de Gmail tuyo también puede aparecer como **De** en un borrador, si Gmail confirma que puedes enviar mensajes con esa dirección. Consulta [Gmail](gmail.md#what-it-can-send).
