---
title: Ajustes
area: settings
summary: Dónde encontrar cada ajuste, desde el modo claro hasta la seguridad y tu cuenta.
covers: settings:general
code: dashboard.html
order: 1
translated: c9e8722fba2d64e1
---
Abre **Ajustes** con el icono del engranaje de arriba. Estas son sus pestañas:

- **Cuenta**: **Tus direcciones** (las que se consideran tuyas) y **Cerrar sesión**, arriba. En una Machine alojada, también tu plan, las facturas, las copias de seguridad, Fleet, tus amistades, el inicio de sesión y los datos, con **Cancelar plan** y **Eliminar la cuenta** al final. En una Machine en tu propio ordenador, vinculada a la Network: tu Fleet, nombre de usuario, amistades e inicio de sesión, cada uno con un enlace que abre esa sección de tu cuenta (inicia sesión allí), y **Eliminar la cuenta** al final. Si aún no está vinculada: **Unirse a la Network**, arriba. Consulta [Planes y facturación](plans-and-billing.md).
- **General**: idioma y región, este dispositivo, entrada de voz, el navegador de tu Machine, tu Fleet, exportación e importación, y la versión que usa.
- **Seguridad**: Estándar o Cauteloso. Consulta [Niveles de seguridad](security-levels.md). También **Acceso de soporte**, mientras esté activado: consulta [Contactar con soporte](get-support.md#support-access).
- **Actividad**: todo lo que ha hecho The Machine por ti, empezando por lo más reciente. Consulta [Actividad](activity.md).
- **Notificaciones**: qué te llega y dónde, y tu horario laboral. Consulta [Notificaciones](notifications.md) y [Horario laboral](work-hours.md).
- **Redacción**: firmas y tu forma de escribir. Consulta [Redacción](writing.md).
- **Habilidades**: guías que sigue tu Machine. Consulta [Habilidades](skills.md).
- **Apps**: las apps de The Machine para tu móvil y ordenador, y después Claude, ChatGPT y otras IA que hayas conectado, junto con lo que puede hacer cada una. En un ordenador, aparece la app de escritorio para Windows, Mac y Linux, con **Descargar** para Windows y Linux y **Mac App Store** para Mac. También indica cuál corresponde a **Este equipo**. Consulta [La app móvil](mobile-app.md), [La app de escritorio](desktop-app.md) y [Conecta otras IA](ai-connections.md).
- **Modelo**: la IA que lee y redacta por ti, y sus límites. Consulta [Modelo](model.md). También **Codex y Claude Code**: consulta [Pasar a Claude Code o Codex](hand-to-agent.md). Y **Búsqueda por significado**, más abajo.

Las pestañas sin contenido están ocultas.

## General

- **Idioma y región**: **Región** determina cómo se muestran las fechas, horas y números (24 de oct. o 24 oct.). **Formato de hora** permite elegir entre el formato de 12 horas (2:05 p. m.) y el de 24 horas (14:05). Las tareas, Telegram, el resumen y los mensajes de Fleet siguen ambas opciones. Una Machine alojada empieza con la zona horaria que elegiste al registrarte.
- **Idioma**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. Se elige inicialmente según el idioma de tu navegador. El panel, Ayuda, las notificaciones, Telegram, el resumen semanal y las tareas que redacta tu Machine cambian de idioma en cuanto lo eliges. Los textos anteriores no cambian. Tus compañeros reciben las preguntas de Fleet y Family en su propio idioma, y los borradores para otras personas mantienen el idioma de su conversación.
- **Este dispositivo**: **Instalar app**, **Notificaciones** con **Enviar una prueba** y **Modo claro**, solo para este navegador o móvil. Consulta [Instala la app y activa las notificaciones](phone-app.md). En [Omarchy](omarchy.md), también **Tema de Omarchy**.
- **Entrada de voz**: cómo se convierte en texto lo que dices y qué voz se usa en Talk en directo. Consulta [Entrada de voz](voice-input.md) y [Hablar en directo](talk-live.md).
- **Abrir el navegador de la Machine ↗**: el navegador que usa tu Machine para sitios como LinkedIn.
- **Reglas de Fleet**: consulta [Reglas para compartir](sharing-rules.md).
- **Exportar**:
  - **Todo**: todo lo que sabe tu Machine, en un solo archivo cifrado, para trasladarlo o guardarlo, y **Importar** para cargar un archivo. Consulta [Pasar a otro ordenador](moving.md).
  - **Conocimiento para otra IA**: lo que ha aprendido tu Machine, en archivos que puede leer cualquier IA. Consulta [Conocimiento para otra IA](knowledge-export.md).

## Versión

La versión que usa tu Machine. Las actualizaciones se instalan automáticamente. Cuando hay una versión más reciente en una Machine alojada, **Actualizar ahora** la instala al momento. Tarda unos minutos y tus datos se conservan.

En tu propio ordenador, una tarea nocturna instala cada nueva versión firmada en Linux, Windows y macOS. Si una actualización falla o lleva una semana de retraso, aparece una tarea para avisarte. Consulta [Ejecuta The Machine en tu propio ordenador](self-hosted-setup.md).

## Búsqueda por significado

En **Ajustes**, **Modelo**. Busca correos, mensajes y notas por su tema, no solo por las palabras que contienen. En una Machine alojada, lo hace una pequeña IA en la propia Machine y no se envía nada a ningún sitio. Está activada a partir de 8 GB de memoria. Con 4 GB, actívala con el interruptor. Usa aproximadamente medio gigabyte, así que puede ralentizar una Machine con mucha actividad. Si está desactivada, la preparación de una tarea sigue buscando mensajes relacionados por sus palabras.

En tu propio ordenador, es el bloque `embeddings` de `config.json`. Reinicia la Machine después de cambiarlo.

## En esta Machine

Cuando tu Machine se ejecuta en tu propio ordenador, algunas cosas se hacen allí, desde un terminal:

- El archivo de ajustes, `config.json`: contiene todos los ajustes en un solo lugar. Reinicia la Machine después de cambiarlo.
- `assistant connect`: añade una fuente, como `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: mensajes de Telegram. Consulta [Telegram](telegram.md).
- `assistant doctor`: lo comprueba todo y muestra una solución para cada problema.

## Tus direcciones

Todas las direcciones tuyas que ha encontrado la Machine: tus cuentas, alias de Gmail u Outlook, tu calendario y tus perfiles de Slack e Intercom. Los correos y las reuniones de cualquiera de ellas se consideran tuyos. **Quitar** elimina las que no sean tuyas.

Una dirección compartida, como info@ o un grupo de Google, nunca se considera tuya por sí sola. Las direcciones sobre las que la Machine no está segura aparecen en **Quizá tuyas**. Elige una opción:

- **Mía: solo yo la respondo**: se considera tuya. Los correos que recibas ahí pueden convertirse en tareas.
- **Del equipo: otros también la responden**: no se considera tuya. Los correos enviados solo a esa dirección no generan tareas ni borradores para ti. Aun así, se incluyen en el Graph.
- **No es mía**: no se considerará tuya.

Elige según quién responda hoy. Una bandeja compartida del equipo, como support@, es del equipo. Una dirección como partnerships@, que solo respondes tú, es tuya. Cámbiala cuando otras personas también empiecen a responder.

**Cambiar** en su fila permite cambiarla más adelante. La dirección que usas para iniciar sesión siempre es tuya.

### Los dominios de tu empresa

Los dominios de tus propias direcciones se consideran de tu empresa. ¿También usas otro, como acme.co además de acme.com? Escríbelo en **Los dominios de tu empresa** y pulsa **Añadir**.

A partir de entonces, las personas de esos dominios se consideran compañeros, no clientes: sus conversaciones no aparecen en Graph del equipo y no se crea ninguna organización para ellas. **Quitar** elimina el dominio. No se pueden añadir dominios de correo gratuitos, como gmail.com.

Un alias tuyo de Gmail también puede aparecer como **De** en un borrador, si Gmail confirma que puedes enviar mensajes desde esa dirección. Consulta [Gmail](gmail.md#what-it-can-send).
