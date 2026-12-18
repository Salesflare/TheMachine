---
title: Ajustes
area: settings
summary: Dónde encontrar cada ajuste, desde el modo claro hasta la seguridad y tu cuenta.
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
Abre **Ajustes** con el icono de engranaje de arriba. Estas son sus pestañas:

- **Cuenta**: **Tus direcciones** (las que cuentan como tuyas) y **Cerrar sesión**, arriba. En una Machine alojada también encontrarás tu plan, facturas, copias de seguridad, Fleet, amigos, inicio de sesión y datos, con **Cancelar plan** y **Eliminar la cuenta** al final. En una Machine en tu propio ordenador, vinculada a la Network, encontrarás tu Fleet, nombre de usuario, amigos e inicio de sesión, cada uno con un enlace que abre esa sección de tu cuenta (inicia sesión allí), y **Eliminar la cuenta** al final. Si aún no está vinculada: **Unirse a la Network**, arriba. Consulta [Planes y facturación](plans-and-billing.md).
- **General**: idioma y región, este dispositivo, entrada de voz, el navegador de tu Machine, tu Fleet, exportación e importación y la versión que usa. Si no hay pestaña Cuenta, **Unirse a la Network** aparece al final.
- **Seguridad**: Estándar o Cauteloso. Consulta [Niveles de seguridad](security-levels.md). También encontrarás **Acceso de soporte** mientras esté activado: consulta [Contactar con soporte](get-support.md#support-access).
- **Actividad**: todo lo que ha hecho The Machine por ti, empezando por lo más reciente. Consulta [Actividad](activity.md).
- **Notificaciones**: qué recibes y dónde, y tu horario laboral. Consulta [Notificaciones](notifications.md) y [Horario laboral](work-hours.md).
- **Redacción**: firmas y tu forma de escribir. Consulta [Redacción](writing.md).
- **Apps**: las apps de The Machine para tu móvil y ordenador; después, Claude, ChatGPT y otras IA que hayas conectado, y lo que puede hacer cada una. En un ordenador, aparece la app de escritorio para Windows, Mac y Linux, con **Descargar** para Windows y Linux y **Mac App Store** para Mac, además de indicar cuál es la de **Este equipo**. Consulta [La app móvil](mobile-app.md), [La app de escritorio](desktop-app.md) y [Conecta otras IA](ai-connections.md).
- **Modelo**: la IA que lee y redacta por ti, y sus límites. Consulta [Modelo](model.md). También encontrarás **Codex y Claude Code**: consulta [Pasar a Claude Code o Codex](hand-to-agent.md). Y **Búsqueda por significado**, más abajo.

Las pestañas sin contenido no aparecen.

## General

- **Idioma y región**: **Región** determina cómo se muestran las fechas, las horas y los números (24 oct o 24 de oct). **Formato de hora** permite elegir entre el formato de 12 horas (2:05 p. m.) y el de 24 horas (14:05). Las tareas, Telegram, el resumen y los mensajes de Fleet siguen estos dos ajustes. Una Machine alojada parte de la zona horaria que elegiste al registrarte.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. El idioma inicial depende del de tu navegador. El panel, Ayuda, las notificaciones, Telegram, el resumen semanal y las tareas que redacta tu Machine cambian en cuanto lo eliges. Los textos anteriores no cambian. Tus compañeros reciben las preguntas de Fleet y Family en su propio idioma, y los borradores para otras personas mantienen el idioma de la conversación.
- **Este dispositivo**: **Instalar app**, **Notificaciones** con **Enviar una prueba** y **Modo claro**, solo para este navegador o móvil. Consulta [Instala la app y activa las notificaciones](phone-app.md). En [Omarchy](omarchy.md), también encontrarás **Tema de Omarchy**. De mediados de diciembre a principios de enero, **Estilo festivo** desactiva la nieve y el gorro del robot.
- **Entrada de voz**: cómo se convierten en texto tus palabras y qué voz usa Talk live. Consulta [Entrada de voz](voice-input.md) y [Hablar en directo](talk-live.md).
- **Abrir el navegador de la Machine ↗**: el navegador que usa tu Machine para sitios como LinkedIn.
- **Reglas de Fleet**: consulta [Reglas para compartir](sharing-rules.md).
- **Exportar**:
  - **Todo**: todo lo que sabe tu Machine, en un archivo cifrado para guardarlo o trasladarlo, y **Importar** para añadir un archivo. Consulta [Pasar a otro ordenador](moving.md).
  - **Conocimiento para otra IA**: lo que ha aprendido tu Machine, en archivos que puede leer cualquier IA. Consulta [Conocimiento para otra IA](knowledge-export.md).

## Versión

La versión que usa tu Machine. Las actualizaciones se instalan automáticamente. Cuando hay una versión más reciente en una Machine alojada, **Actualizar ahora** la instala de inmediato. Tarda unos minutos y tus datos se conservan.

En tu propio ordenador, una tarea nocturna instala cada nueva versión firmada en Linux, Windows y macOS. Si falla una actualización o lleva una semana de retraso, recibirás una tarea para avisarte. Consulta [Ejecuta The Machine en tu propio ordenador](self-hosted-setup.md).

## Búsqueda por significado

En **Ajustes**, **Modelo**. Busca correos, mensajes y notas por su tema, no solo por las palabras que contienen. En una Machine alojada, una IA pequeña lo hace en la propia Machine, sin enviar nada a ningún sitio. Se activa a partir de 8 GB de memoria. Con 4 GB, puedes activarla con el interruptor. Usa aproximadamente medio gigabyte, así que puede ralentizar una Machine con mucho trabajo. Si está desactivada, la preparación de una tarea sigue buscando mensajes relacionados por sus palabras.

En tu propio ordenador, es el bloque `embeddings` de `config.json`. Reinicia la Machine después de cambiarlo.

## En esta Machine

Cuando tu Machine funciona en tu propio ordenador, algunas cosas se hacen allí, en un terminal:

- El archivo de ajustes, `config.json`: todos los ajustes en un solo lugar. Reinicia la Machine después de cambiarlo.
- `assistant connect`: añade una fuente, como `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: mensajes de Telegram. Consulta [Telegram](telegram.md).
- `assistant doctor`: lo comprueba todo e indica cómo solucionar cada problema.

## Tus direcciones

Todas las direcciones tuyas que ha encontrado Machine: tus cuentas, alias de Gmail u Outlook, calendario y perfiles de Slack e Intercom. El correo y las reuniones de cualquiera de ellas cuentan como tuyos. **Quitar** sirve para eliminar las que no son tuyas.

Una dirección compartida, como info@ o un grupo de Google, nunca cuenta por sí sola. Si Machine no está segura, la dirección aparece en **Quizá tuyas**. Elige una opción:

- **Mía: solo yo la respondo**: cuenta como tuya. Los correos que recibas ahí pueden convertirse en tareas.
- **Del equipo: otros también la responden**: no cuenta como tuya. Los correos que solo se envían a esa dirección no crean tareas ni borradores para ti. Aun así, aparecen en Graph.
- **No es mía**: no contará como tuya.

Elige según quién responda hoy. Una bandeja compartida del equipo, como support@, es del equipo. Una como partnerships@, a la que solo respondes tú, es tuya. Cámbiala cuando otras personas también empiecen a responder.

**Cambiar**, en la fila de una dirección, te permite modificarla más adelante. La dirección que usas para iniciar sesión siempre es tuya.

### Los dominios de tu empresa

Los dominios de tus direcciones cuentan como dominios de tu empresa. ¿También usas otro, como acme.co además de acme.com? Escríbelo en **Los dominios de tu empresa** y pulsa **Añadir**.

Las personas de esos dominios se consideran compañeros, nunca clientes: sus conversaciones no aparecen en Graph del equipo y no se crea ninguna organización para ellas. **Quitar** elimina el dominio. No se pueden añadir dominios de correo gratuitos como gmail.com.

Un alias de Gmail tuyo también puede aparecer como **De** en un borrador si Gmail confirma que puedes enviar mensajes desde esa dirección. Consulta [Gmail](gmail.md#what-it-can-send).
