---
title: LeadDelta
area: connections
summary: Añade los correos, teléfonos y cargos de tus contactos de LinkedIn a personas que ya conoces. Solo lee.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## Qué lee

Tus contactos de LinkedIn, tal como los tiene LeadDelta: nombre, direcciones de correo, teléfono, cargo, empresa y ubicación. Lee toda la lista aproximadamente una vez al día.

Añade información a personas que ya están en tu [Graph](graph.md), pero nunca añade personas nuevas. Primero busca coincidencias por dirección de correo. Si no, busca por nombre, siempre que solo haya una persona en tu Graph y una conexión con ese nombre. La coincidencia recibe el cargo, la empresa, la ubicación, el teléfono y sus direcciones de correo. Así, si más adelante recibes un correo suyo, podrás identificar a esa persona desde el primer mensaje.

Si cambia el cargo o la empresa de alguien, su página lo indica una vez, con la misma frase que usan las conexiones de LinkedIn. No importa mensajes ni crea tareas.

## Qué puede hacer

Nada en LeadDelta. Solo lee y nunca modifica, etiqueta ni elimina un contacto.

## Qué necesita

Una clave de API de LeadDelta, disponible en sus planes de pago. LeadDelta no permite iniciar sesión desde aplicaciones, solo usar esta clave. La clave también podría modificar tus datos de LeadDelta, así que The Machine solo le pide a LeadDelta tu lista de contactos.

## Conectar

1. En LeadDelta, ve a **Integraciones**, **Clave de API** y **Generar clave de API**. Cópiala.
2. En el panel, ve a **Conexiones**, **Clientes** y LeadDelta. También puedes ir a **Más fuentes** y elegir LeadDelta en la página de configuración de una Machine alojada, en app.themachine.computer/setup. En tu ordenador, `assistant connect leaddelta` también te la pide.
3. Pega la clave y pulsa **Conectar**.

La clave se comprueba enseguida. Si LeadDelta deja de aceptarla, LeadDelta en **Conexiones** te pedirá una clave nueva.

## Desconectarla

- En el panel, ve a **Conexiones**, abre LeadDelta y selecciona **Detalles** y **Desconectar**. La información que ya haya añadido se conserva.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** junto a LeadDelta en la página de configuración.
- **Eliminar definitivamente** a una persona también elimina la información que LeadDelta había añadido sobre ella. No se volverá a añadir en la siguiente lectura.

## Revocar la clave en LeadDelta

En LeadDelta, ve a **Integraciones** y **Clave de API**. Después, crea una clave nueva o elimina la actual.
