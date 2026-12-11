---
title: Salesflare CRM
area: connections
summary: Cuentas, contactos y acuerdos para saber quién importa. Lee tus datos con tu clave de API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## Qué lee

Tus cuentas, contactos y acuerdos en Salesflare, y la actividad de cada cuenta: correos de compañeros en los que no estabas incluido y reuniones con notas.

En la [Bandeja de entrada](inbox.md), las conversaciones de correo de Salesflare aparecen bajo el nombre del cliente y muestran el asunto, como en Gmail. Abre una conversación para leer lo que se envió. Si el correo más reciente dio lugar a una tarea que se marcó como hecha o como que no hacía falta, su fila conserva ese vínculo. Las tareas que se cierran como **Parece hecha** no aparecen en la fila de la Bandeja de entrada.

## Qué puede cambiar

Nada. (En tu propio ordenador, el ajuste `join_pipelines` puede añadirte a cuentas de los procesos que elijas. Está desactivado de forma predeterminada.)

## Conectarlo

1. En Salesflare, abre [Ajustes, Claves de API](https://app.salesflare.com/#/settings/apikeys) y crea una clave.
2. En una Machine alojada: abre tu página de configuración en app.themachine.computer/setup, ve a **Más fuentes**, abre Salesflare CRM, pega la clave y pulsa **Conectar**.
3. En el panel: **Conexiones**, **Clientes**, Salesflare CRM, pega la clave y pulsa **Conectar**. La tarjeta te muestra hasta dónde ha llegado la sincronización.

## Detalles de sincronización

En **Conexiones**, **Clientes**, Salesflare muestra hasta dónde ha llegado: las cuentas revisadas en esta ronda, las que se han omitido porque Salesflare iba demasiado lento y las que no se pueden abrir con tu clave de API (**sin acceso**). Si una ronda tarda horas, se indica que puede haberse quedado bloqueada.

Los recuadros cuentan las cuentas que ha leído esta semana y los correos y reuniones que ha añadido.

No pasa nada si algunas cuentas no tienen acceso: el resto se importa con normalidad. Si tu clave de API no puede abrir ninguna cuenta, la tarjeta muestra **Necesita tu ayuda**: usa la clave de un usuario que pueda verlas. Una clave nueva empieza desde cero y vuelve a leer la última semana. Si Salesflare sigue agotando el tiempo de espera, pero cada reintento consigue avanzar, indica que Salesflare va **lento a veces**.

Si Salesflare no ha activado el acceso a la actividad para las claves de API de tu equipo, la tarjeta te lo indica. No se importarán correos ni reuniones hasta que el equipo de soporte de Salesflare lo active. Lo comprueba de nuevo cada 10 minutos durante el primer día y, después, aproximadamente cada hora. Cuando funciona, continúa por sí sola.

- **Detener**: no se importará nada nuevo hasta que pulses **Empieza**. Continúa desde donde se quedó.
- **Reiniciar sincronización**: empieza desde cero y vuelve a leer la última semana. No se pierde nada de lo que ya había importado.
- **Claves de API**: abre la página de claves de API de Salesflare para crear una nueva.

## Quitarla

- En el panel: **Conexiones**, abre Salesflare y pulsa **Detalles** y luego **Desconectar**. Se conserva lo que ya había importado.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Salesflare en tu página de configuración.

## Revocar el acceso en Salesflare

Elimina la clave de API en Salesflare, en Ajustes, Claves de API.
