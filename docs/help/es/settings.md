---
title: Ajustes
area: settings
summary: Dónde encontrar cada ajuste, desde el modo claro hasta la seguridad y tu cuenta.
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
Abre **Ajustes** con el icono del engranaje de arriba. Estas son sus pestañas:

- **Cuenta**: **Tus direcciones** (las que cuentan como tuyas) y **Cerrar sesión**, arriba. Si tienes una Machine alojada, también encontrarás tu plan, facturas, copias de seguridad, Fleet, amistades, inicio de sesión y datos, además de **Cancelar plan** y **Eliminar la cuenta** al final. En una Machine en tu propio ordenador, conectada a la Network: tu Fleet, nombre de usuario, amistades e inicio de sesión, cada uno con un enlace que abre esa parte de tu cuenta (inicia sesión allí), y **Eliminar la cuenta** al final. Si aún no está conectada: **Unirse a la Network**, arriba. Consulta [Planes y facturación](plans-and-billing.md).
- **General**: idioma y región, este dispositivo, entrada de voz, el navegador de tu Machine, tu Fleet, exportación e importación, y la versión que ejecuta. Si no hay pestaña Cuenta, **Unirse a la Network** aparece al final.
- **Seguridad**: Estándar o Cuidadoso. Consulta [Niveles de seguridad](security-levels.md). También encontrarás **Acceso de soporte** mientras esté activado: consulta [Contactar con soporte](get-support.md#support-access).
- **Actividad**: todo lo que ha hecho The Machine por ti, empezando por lo más reciente. Consulta [Actividad](activity.md).
- **Notificaciones**: qué recibes y dónde, y tu horario laboral. Consulta [Notificaciones](notifications.md) y [Horario laboral](work-hours.md).
- **Redacción**: firmas y cómo escribes. Consulta [Redacción](writing.md).
- **Habilidades**: guías que sigue tu Machine. Consulta [Habilidades](skills.md).
- **Apps**: las apps de The Machine para tu móvil y ordenador, y después Claude, ChatGPT y otras IA que hayas conectado, además de lo que puede hacer cada una. En un ordenador, muestra la app de escritorio para Windows, Mac y Linux, con **Descargar** para Windows y Linux y **Mac App Store** para Mac, e indica cuál es para **Este equipo**. Consulta [La app móvil](mobile-app.md), [La app de escritorio](desktop-app.md) y [Conecta otras IA](ai-connections.md).
- **Modelo**: la IA que lee y redacta por ti, y sus límites. Consulta [Modelo](model.md). También encontrarás **Codex y Claude Code**: consulta [Pasar a Claude Code o Codex](hand-to-agent.md). Y **Búsqueda por significado**, más abajo.

Las pestañas sin contenido no se muestran.

## General

- **Idioma y región**: **Región** determina cómo se muestran las fechas, las horas y los números (24 oct o 24 oct). **Formato de hora** permite elegir entre el formato de 12 horas (2:05 PM) y el de 24 horas (14:05). Las tareas, Telegram, el resumen y los mensajes de Fleet siguen estos dos ajustes. Una Machine alojada parte de la zona horaria que elegiste al registrarte.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. Se elige inicialmente el idioma de tu navegador. El panel, Ayuda, las notificaciones, Telegram, el resumen semanal y las tareas que redacta tu Machine cambian al seleccionarlo. El texto anterior no cambia. Tus compañeros reciben las preguntas de Fleet y Family en su propio idioma, y los borradores para otras personas mantienen el idioma de su conversación.
- **Este dispositivo**: **Instalar app**, **Notificaciones** con **Enviar una prueba** y **Modo claro**, solo para este navegador o móvil. Consulta [Instala la app y activa las notificaciones](phone-app.md). En [Omarchy](omarchy.md), también encontrarás **Tema de Omarchy**. Desde mediados de diciembre hasta principios de enero, **Estilo festivo** desactiva la nieve y el gorro del robot.
- **Entrada de voz**: cómo se convierte en texto lo que dices y qué voz usa Hablar en directo. Consulta [Entrada de voz](voice-input.md) y [Hablar en directo](talk-live.md).
- **Abrir el navegador de la Machine ↗**: el navegador que usa tu Machine para sitios como LinkedIn.
- **Reglas de Fleet**: consulta [Reglas para compartir](sharing-rules.md).
- **Exportar**:
  - **Todo**: todo lo que sabe tu Machine en un archivo cifrado, para trasladarlo o guardarlo, y **Importar** para añadir un archivo. Consulta [Pasar a otro ordenador](moving.md).
  - **Conocimiento para otra IA**: lo que ha aprendido tu Machine, en archivos que puede leer cualquier IA. Consulta [Conocimiento para otra IA](knowledge-export.md).

## Versión

La versión que ejecuta tu Machine. Las actualizaciones se instalan automáticamente. Cuando hay una versión nueva disponible en una Machine alojada, **Actualizar ahora** la instala de inmediato. Tarda unos minutos y tus datos se conservan.

En tu propio ordenador, una tarea nocturna instala cada nueva versión firmada en Linux, Windows y macOS. Si una actualización falla o se retrasa una semana, una tarea te avisa. Consulta [Ejecuta The Machine en tu propio ordenador](self-hosted-setup.md).

## Búsqueda por significado

En **Ajustes**, **Modelo**. Busca correos, mensajes y notas por su tema, no solo por las palabras que contienen. En una Machine alojada, lo hace una IA pequeña en la propia Machine, sin enviar nada a ninguna parte. Está activada a partir de 8 GB de memoria. Con 4 GB, actívala con el interruptor. Usa alrededor de medio gigabyte, así que puede ralentizar una Machine con mucha actividad. Si está desactivada, la preparación de una tarea sigue buscando mensajes relacionados por sus palabras.

En tu propio ordenador, está en el bloque `embeddings` de `config.json`. Reinicia la Machine después de cambiarlo.

## En esta Machine

Cuando tu Machine funciona en tu propio ordenador, algunas tareas se hacen allí, desde un terminal:

- El archivo de ajustes, `config.json`: todos los ajustes en un mismo lugar. Reinicia la Machine después de cambiarlo.
- `assistant connect`: añade una fuente, como `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: mensajes en Telegram. Consulta [Telegram](telegram.md).
- `assistant doctor`: lo comprueba todo e indica cómo solucionar cada problema.

## Tus direcciones

Todas las direcciones tuyas que ha encontrado tu Machine: tus cuentas, alias de Gmail u Outlook, calendario y perfiles de Slack e Intercom. Los correos y las reuniones de cualquiera de ellas cuentan como tuyos. **Quitar** elimina las que no sean tuyas.

Una dirección compartida, como info@ o un grupo de Google, nunca cuenta por sí sola. Las direcciones sobre las que tu Machine no tiene claro quién las usa aparecen en **Quizá tuyas**. Elige una opción:

- **Mía: solo yo la respondo**: cuenta como tuya. Los correos que recibas en ella pueden convertirse en tareas.
- **Del equipo: otros también la responden**: no cuenta como tuya. Los correos que solo se envíen a esa dirección no generarán tareas ni borradores para ti. Aun así, completan Graph.
- **No es mía**: no contará como tuya.

Elige según quién responda hoy. Un buzón de equipo como support@ es del equipo. Una dirección como partnerships@, si solo tú respondes, es tuya. Cámbiala cuando también empiecen a responder otras personas.

**Cambiar** en la fila permite modificarlo más adelante. Tu propia dirección de inicio de sesión siempre es tuya.

### Los dominios de tu empresa

Los dominios de tus propias direcciones cuentan como dominios de tu empresa. ¿También usas otro, como acme.co además de acme.com? Escríbelo en **Los dominios de tu empresa** y pulsa **Añadir**.

A partir de entonces, las personas de esos dominios son compañeros, nunca clientes: sus conversaciones no aparecen en Graph del equipo y no se crea ninguna organización para ellas. **Quitar** elimina el dominio. No se pueden añadir dominios de correo gratuitos como gmail.com.

Si Gmail confirma que puedes enviar desde un alias tuyo, también puedes usarlo como **De** en un borrador. Consulta [Gmail](gmail.md#what-it-can-send).
