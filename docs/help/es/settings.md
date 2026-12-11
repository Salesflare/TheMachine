---
title: Ajustes
area: settings
summary: Dónde encontrar cada ajuste, desde el modo claro hasta la seguridad y tu cuenta.
covers: settings:general
code: dashboard.html
order: 1
translated: 62218b60d81798f7
---
Abre **Ajustes** con el icono del engranaje de arriba. Estas son sus pestañas:

- **Cuenta**: **Tus direcciones** (las que cuentan como tuyas) y **Cerrar sesión**, arriba. En una Machine alojada también encontrarás tu plan, las facturas, Fleet, tus amistades, el inicio de sesión y tus datos, además de **Cancelar plan** y **Eliminar la cuenta** del todo abajo. En una Machine instalada en tu propio ordenador y conectada a Network, encontrarás tu Fleet, nombre de usuario, amistades e inicio de sesión. Cada uno tiene un enlace que abre esa sección de tu cuenta, donde puedes iniciar sesión. **Eliminar la cuenta** está abajo. Si aún no está conectada, verás **Unirse a la Network** arriba. Consulta [Planes y facturación](plans-and-billing.md).
- **General**: idioma y región, este dispositivo, entrada de voz, el navegador de tu Machine, tu Fleet, exportación e importación y la versión que ejecuta. Si no aparece la pestaña Cuenta, **Unirse a la Network** está al final.
- **Seguridad**: Estándar o Cuidadoso. Consulta [Niveles de seguridad](security-levels.md). También encontrarás **Acceso de soporte** mientras esté activado. Consulta [Contactar con soporte](get-support.md#support-access).
- **Actividad**: todo lo que ha hecho The Machine por ti, empezando por lo más reciente. Consulta [Actividad](activity.md).
- **Notificaciones**: qué recibes y dónde, y tu horario laboral. Consulta [Notificaciones](notifications.md) y [Horario laboral](work-hours.md).
- **Redacción**: firmas y tu forma de escribir. Consulta [Redacción](writing.md).
- **Habilidades**: guías que sigue tu Machine. Consulta [Habilidades](skills.md).
- **Apps**: las apps de The Machine para tu móvil y ordenador, seguidas de Claude, ChatGPT y otras IA que hayas conectado, y lo que puede hacer cada una. En un ordenador, aparece la app de escritorio para Windows, Mac y Linux. Para Windows y Linux, verás **Descargar**; para Mac, la **Mac App Store**. La app correspondiente a **Este equipo** aparece marcada. Consulta [La app para móvil](mobile-app.md), [La app de escritorio](desktop-app.md) y [Conectar otras IA](ai-connections.md).
- **Modelo**: la IA que lee y redacta por ti, y sus límites. Consulta [Modelo](model.md). También verás **Codex y Claude Code**. Consulta [Pasar a Claude Code o Codex](hand-to-agent.md). Y más abajo, **Búsqueda por significado**.

Las pestañas sin contenido no se muestran.

## General

- **Idioma y región**: la **Región** determina cómo se muestran las fechas, horas y números (24 oct o 24 de oct.). En **Formato de hora**, puedes elegir entre el formato de 12 horas (2:05 p. m.) y el de 24 horas (14:05). Las tareas, Telegram, el resumen y los mensajes de Fleet siguen ambos ajustes. En una Machine alojada se usa la zona horaria que elegiste al registrarte.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. De forma predeterminada, se usa el idioma de tu navegador. El panel, la ayuda, las notificaciones, Telegram, el resumen semanal y las tareas que redacta tu Machine cambian en cuanto lo eliges. El texto anterior no cambia. Tus compañeros de equipo reciben las preguntas de Fleet y Family en su propio idioma, y los borradores para otras personas conservan el idioma de la conversación.
- **Este dispositivo**: **Instalar app**, **Notificaciones**, con **Enviar una prueba**, y **Modo claro**. Estos ajustes solo se aplican a este navegador o móvil. Consulta [Instala la app y activa las notificaciones](phone-app.md). En [Omarchy](omarchy.md), también verás **Tema de Omarchy**.
- **Entrada de voz**: cómo se convierte en texto lo que dices y qué voz usa Talk en directo. Consulta [Entrada de voz](voice-input.md) y [Hablar en directo](talk-live.md).
- **Abrir el navegador de la Machine ↗**: el navegador que usa tu Machine para sitios como LinkedIn.
- **Reglas de Fleet**: consulta [Reglas para compartir](sharing-rules.md).
- **Exportar**:
  - **Todo**: todo lo que sabe tu Machine, en un único archivo cifrado para trasladarlo o guardarlo. **Importar** te permite cargar uno. Consulta [Pasar a otro ordenador](moving.md).
  - **Conocimiento para otra IA**: lo que ha aprendido tu Machine, en archivos que puede leer cualquier IA. Consulta [Conocimiento para otra IA](knowledge-export.md).

## Versión

La versión que ejecuta tu Machine. Las actualizaciones se instalan automáticamente. Cuando hay una nueva versión disponible para una Machine alojada, **Actualizar ahora** la instala al momento. Tarda unos minutos y tus datos se conservan.

En tu propio ordenador, un temporizador diario instala cada nueva versión firmada en Linux. Consulta [Ejecuta The Machine en tu propio ordenador](self-hosted-setup.md).

## Búsqueda por significado

En **Ajustes**, **Modelo**. Encuentra correos, mensajes y notas por su tema, no solo por las palabras que contienen. En una Machine alojada, la búsqueda la realiza una pequeña IA en la propia Machine, sin enviar nada a ningún sitio. Se activa con 8 GB de memoria. Si tienes 4 GB, actívala con su interruptor. Usa aproximadamente medio gigabyte, así que una Machine con mucha actividad puede ralentizarse. Si está desactivada, la preparación de una tarea sigue buscando mensajes relacionados por palabras.

En tu propio ordenador, es el bloque `embeddings` en `config.json`. Reinicia la Machine después de cambiarlo.

## En esta Machine

Si tu Machine se ejecuta en tu propio ordenador, algunas tareas se hacen allí, en un terminal:

- El archivo de ajustes, `config.json`: todos los ajustes en un solo lugar. Reinicia la Machine después de cambiarlo.
- `assistant connect`: añade una fuente, como `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: mensajes en Telegram. Consulta [Telegram](telegram.md).
- `assistant doctor`: lo comprueba todo e indica cómo solucionar cada problema.

## Tus direcciones

Todas las direcciones tuyas que ha encontrado Machine: tus cuentas, alias de Gmail u Outlook, tu calendario y tus perfiles de Slack e Intercom. Los correos y reuniones de cualquiera de ellas cuentan como tuyos. **Quitar** elimina las que no sean tuyas.

Una dirección compartida, como info@ o un grupo de Google, nunca cuenta por sí sola. Si Machine no está segura, la dirección aparece en **Quizá tuyas**. Elige una opción:

- **Mía: solo yo la respondo**: cuenta como tuya. Los correos que recibas pueden convertirse en tareas.
- **Del equipo: otros también la responden**: no cuenta como tuya. Los correos enviados solo a esa dirección no generan tareas ni borradores para ti. Aun así, completan Graph.
- **No es mía**: no contará como tuya.

Elige según quién responda a esa dirección actualmente. Una bandeja del equipo, como support@, es del equipo. Una como partnerships@, a la que solo respondes tú, es tuya. Cámbiala cuando otras personas también empiecen a responder.

**Cambiar**, en la fila de la dirección, te permite cambiarla más adelante. La dirección que usas para iniciar sesión siempre es tuya.

### Dominios de tu empresa

Los dominios de tus propias direcciones cuentan como los de tu empresa. ¿Usas también otro, como acme.co además de acme.com? Escríbelo en **Los dominios de tu empresa** y pulsa **Añadir**.

Las personas de esos dominios se consideran compañeros, nunca clientes: sus conversaciones no aparecen en Graph del equipo y no se crea ninguna organización para ellas. **Quitar** elimina el dominio. No se pueden añadir dominios de correo gratuitos, como gmail.com.

Un alias tuyo de Gmail también puede aparecer como **De** en un borrador, si Gmail confirma que puedes enviar mensajes desde esa dirección. Consulta [Gmail](gmail.md#what-it-can-send).
