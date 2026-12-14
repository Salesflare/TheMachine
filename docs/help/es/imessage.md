---
title: iMessage
area: connections
summary: Tus chats de iMessage y SMS de Mensajes en el Mac. Solo responde cuando lo apruebas.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## Qué lee

Tus chats y grupos de Mensajes en el Mac, tanto de iMessage como de SMS. Mensajes los guarda en el Mac, así que la app los lee allí y solo puede leerlos. Empieza por los mensajes de la semana anterior a la conexión y después lee los nuevos a medida que llegan.

Cada conversación aparece con su nombre: el nombre del grupo o sus miembros, el nombre de la persona en Contactos o, si no, su número o dirección. Los grupos y los chats privados aparecen identificados como tales.

En la [Bandeja de entrada](inbox.md), las marcas junto a la hora indican si se entregó y se leyó un mensaje que enviaste.

Las fotos, los mensajes de voz y los archivos aparecen como lo que son ("Envió una foto"), nunca con su contenido. Ningún archivo sale del Mac. Las reacciones aparecen en el mensaje correspondiente. Los códigos de un solo uso no se reciben. Nada aparece como leído.

## Qué puede enviar

Envía un mensaje de texto a una conversación existente a través de Mensajes en el Mac. Cada mensaje espera tu visto bueno y tiene el mismo plazo para cancelarlo que tus otros chats. Nunca inicia una conversación nueva ni puede enviar reacciones.

La primera vez, macOS pregunta si The Machine puede controlar Mensajes. Selecciona **Aceptar**.

iMessage es Personal hasta que lo cambies a Trabajo en su tarjeta. Un chat sobre trabajo también cuenta como Trabajo cuando tu Machine ya ha determinado de qué trata.

## Conectarlo

En **Conexiones**, selecciona **+ Añadir** y luego **iMessage (Mac)**.

### La app de escritorio

Para una Machine alojada o una que funciona en Linux o Windows.

1. Instala [la app de escritorio de The Machine](desktop-app.md) en el Mac e inicia sesión en tu Machine.
2. Abre sus **Ajustes** y activa **iMessage**.
3. Dale Acceso total al disco siguiendo las indicaciones.

La app lee los mensajes nuevos cada 30 segundos mientras el Mac está encendido. La app de escritorio de Mac App Store no puede leer Mensajes. Usa la que se descarga desde el sitio web.

### Una Machine en este Mac

Si tu Machine funciona en el Mac, al seleccionar **+ Añadir** aparece **Este Mac**. Dale Acceso total al disco al programa con el que funciona tu Machine y selecciona **Configurar**. También puedes ejecutar `assistant connect imessage` en un terminal.

## Acceso total al disco

macOS protege Mensajes con Acceso total al disco. Abre Ajustes del Sistema, **Privacidad y seguridad**, **Acceso total al disco** y activa The Machine (o el programa con el que funciona tu Machine). Después, vuelve a la app o selecciona **Configurar** otra vez.

## Sustituye tu propio conector

Si has creado tu propio conector de iMessage, este lo sustituye. Se conserva lo que haya importado el tuyo y no se importa nada dos veces: este empieza por el mensaje más reciente.

## Tu Mac no está conectado

Si el Mac está en reposo, apagado o con la app cerrada, la tarjeta muestra **Tu Mac no está conectado**. No se pierde nada: cuando el Mac vuelva a estar disponible, la app lee lo que haya llegado mientras tanto. Si apruebas una respuesta mientras el Mac no está disponible, no se envía. Vuelve a enviarla cuando el Mac esté disponible.

## Desconectarlo

Ve a **Conexiones**, abre iMessage y selecciona **Detalles** y luego **Desconectar**. Después, desactiva **iMessage** en **Ajustes** de la app de escritorio.
