---
title: iMessage
area: connections
summary: Tus chats de iMessage y SMS de Mensajes en el Mac. Solo responde cuando das tu visto bueno.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1d22eee6bb1ec0bf
---
## Qué lee

Tus chats y grupos de Mensajes en el Mac, tanto de iMessage como de SMS. Mensajes los guarda en el Mac, así que los lee allí y solo puede leerlos. Empieza por la semana anterior a la conexión y, después, lee los mensajes nuevos a medida que llegan.

Cada conversación aparece identificada por un nombre: el nombre del grupo o el de sus miembros, el nombre de una persona tal como aparece en Contactos o, si no, su número o dirección. Los grupos y los chats privados se identifican como tales.

En la [Bandeja de entrada](inbox.md), las marcas junto a la hora indican si se ha entregado y leído un mensaje que enviaste.

Las fotos, los mensajes de voz y los archivos se muestran como lo que son («Envió una foto»), nunca con su contenido. Ningún archivo sale del Mac. Las reacciones aparecen en el mensaje correspondiente. Los códigos de un solo uso nunca se reciben. No se marca nada como leído.

## Qué puede enviar

Envía un mensaje de texto a una conversación existente a través de Mensajes en el Mac. Cada mensaje espera tu visto bueno y tiene el mismo plazo para cancelarlo que tus otros chats. Nunca inicia una conversación nueva ni puede enviar reacciones.

La primera vez, macOS te pregunta si The Machine puede controlar Mensajes. Selecciona **Aceptar**.

iMessage es Personal hasta que lo cambias a Trabajo en su tarjeta. Un chat sobre trabajo también cuenta como Trabajo en cuanto tu Machine determina de qué trata.

## Conéctalo

En **Conexiones**, selecciona **+ Añadir** y, después, **iMessage (Mac)**.

### La app de escritorio

Para una Machine alojada o que se ejecuta en Linux o Windows.

1. Instala [la app de escritorio de The Machine](desktop-app.md) en el Mac e inicia sesión en tu Machine.
2. Abre **Ajustes** y activa **iMessage**.
3. Dale Acceso total al disco, como te indica la app.

La app lee los mensajes nuevos cada 30 segundos mientras el Mac está encendido. La app de escritorio de Mac App Store no puede leer Mensajes. Usa la que se descarga desde el sitio web.

### Una Machine en este Mac

Si tu Machine se ejecuta en el propio Mac, **+ Añadir** muestra **Este Mac**. Dale Acceso total al disco al programa con el que se ejecuta tu Machine y, después, selecciona **Configurar**. También puedes ejecutar `assistant connect imessage` en un terminal.

## Acceso total al disco

macOS protege Mensajes con Acceso total al disco. Abre Ajustes del Sistema, **Privacidad y seguridad**, **Acceso total al disco** y activa The Machine (o el programa con el que se ejecuta tu Machine). Después, vuelve a la app o selecciona **Configurar** otra vez.

## Sustituye tu propio conector

Si creaste tu propio conector de iMessage, este lo sustituye. Se conserva lo que importó tu conector y no se importa nada dos veces: este empieza por el mensaje más reciente.

## Tu Mac no está conectado

Cuando el Mac está en reposo, apagado o con la app cerrada, la tarjeta muestra **Tu Mac no está conectado**. No se pierde nada: cuando el Mac vuelva a estar disponible, la app lee los mensajes que hayan llegado mientras tanto. Las respuestas que apruebes mientras el Mac no está disponible no se envían. Vuelve a enviarlas cuando el Mac esté disponible.

## Eliminarlo

Ve a **Conexiones**, abre iMessage y selecciona **Detalles** y, después, **Desconectar**. Luego, desactiva **iMessage** en **Ajustes** de la app de escritorio.
