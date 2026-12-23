---
title: LeadDelta
area: connections
summary: Correos, teléfonos y cargos de tus contactos de LinkedIn, añadidos a personas que ya conoces. Solo lectura.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## Qué lee

Tus contactos de LinkedIn tal como los guarda LeadDelta: nombre, direcciones de correo, teléfono, cargo, empresa y ubicación. Lee toda la lista aproximadamente una vez al día.

Añade información a las personas que ya están en tu [Graph](graph.md), pero nunca crea personas nuevas. Primero busca coincidencias por dirección de correo o, si solo hay una persona en tu Graph y un contacto con ese nombre, por el nombre. A la persona que coincide le añade el cargo, la empresa, la ubicación, el teléfono y sus direcciones de correo. Así, cuando más adelante llegue un correo de esa persona, se la identifica desde el primer mensaje.

Si cambia el cargo o la empresa de alguien, su página lo indica una vez, con la misma frase que aparece en las actualizaciones de contactos de LinkedIn. No importa mensajes ni crea tareas.

## Qué puede hacer

Nada en LeadDelta. Solo lee y nunca modifica, etiqueta ni elimina un contacto.

## Qué necesita

Una clave de API de LeadDelta, disponible en sus planes de pago. LeadDelta no ofrece inicio de sesión para aplicaciones, solo esta clave. La clave también podría modificar tus datos de LeadDelta, así que The Machine solo solicita acceso a tu lista de contactos.

## Conectarlo

1. En LeadDelta: **Integraciones**, **Clave de API**, **Generar clave de API**. Cópiala.
2. En el panel: **Conexiones**, **Clientes**, LeadDelta. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, LeadDelta. En tu propio ordenador, `assistant connect leaddelta` también te la pide.
3. Pega la clave y pulsa **Conectar**.

La clave se comprueba al instante. Si más adelante LeadDelta la rechaza, en **Conexiones** te pedirá una clave nueva.

## Desconectarlo

- En el panel: **Conexiones**, abre LeadDelta y selecciona **Detalles** y luego **Desconectar**. Se conserva lo que ya había añadido.
- En una Machine alojada, también puedes pulsar **Quitar** junto a LeadDelta en la página de configuración.
- Al seleccionar **Eliminar definitivamente** en una persona, también se quita lo que LeadDelta había añadido a su ficha, y no se volverá a añadir en la siguiente lectura.

## Revocar la clave en LeadDelta

En LeadDelta: **Integraciones**, **Clave de API**. Después, crea una clave nueva o elimina la actual.
