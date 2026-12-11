---
title: Salesflare CRM
area: connections
summary: Cuentas, contactos y oportunidades para saber quién importa. Lee los datos con tu clave de API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## Qué lee

Tus cuentas, contactos y oportunidades en Salesflare, y el feed de cada cuenta: los correos de tus compañeros en los que no estabas incluido y las reuniones con notas.

En la [Bandeja de entrada](inbox.md), las conversaciones de correo de Salesflare aparecen bajo el nombre del cliente y muestran el asunto, igual que en Gmail. Abre la conversación para leer lo que se envió.

## Qué puede cambiar

Nada. (En tu propio ordenador, el ajuste `join_pipelines` puede añadirte a cuentas en los pipelines que elijas. Está desactivado de forma predeterminada.)

## Conectarlo

1. En Salesflare, abre [Ajustes, claves de API](https://app.salesflare.com/#/settings/apikeys) y crea una clave.
2. En una Machine alojada: abre la página de configuración en app.themachine.computer/setup, ve a **Más fuentes**, abre Salesflare CRM, pega la clave y pulsa **Conectar**.
3. En el panel: **Conexiones**, **Clientes**, Salesflare CRM, pega la clave y pulsa **Conectar**. Después, su tarjeta muestra el progreso.

## Detalles de sincronización

En **Conexiones**, **Clientes**, Salesflare muestra el progreso: las cuentas revisadas en esta ronda, las que se han omitido porque Salesflare iba demasiado lento y aquellas que tu clave de API no puede abrir (**sin acceso**). Si una ronda tarda horas, se indica que puede haberse atascado.

Sus indicadores muestran cuántas cuentas ha leído esta semana y cuántos correos y reuniones ha incorporado.

No hace falta que hagas nada si hay algunas cuentas sin acceso: el resto se incorpora como siempre. Si tu clave de API no puede abrir ninguna cuenta, la tarjeta muestra **Necesita tu ayuda**: usa la clave de un usuario que pueda verlas. Una clave nueva empieza desde cero y vuelve a leer la última semana. Si Salesflare sigue agotando el tiempo de espera, pero cada reintento lo consigue, indica que Salesflare **a veces va lento**.

Si Salesflare no ha activado el acceso al feed con claves de API para tu equipo, la tarjeta te lo indica: no se incorporarán correos ni reuniones hasta que el equipo de soporte de Salesflare lo active. Lo comprueba cada 10 minutos durante el primer día y, después, más o menos cada hora. Cuando funciona, continúa automáticamente.

- **Detener**: no se incorpora nada nuevo hasta que pulses **Iniciar**. La sincronización continúa donde se quedó.
- **Reiniciar sincronización**: vuelve a empezar y lee otra vez la última semana. No se pierde nada de lo que ya incorporó.
- **Claves de API**: abre la página de claves de API de Salesflare para crear una nueva.

## Quitarla

- En el panel: **Conexiones**, abre Salesflare, **Detalles** y, después, **Desconectar**. Se conserva todo lo que ya incorporó.
- En una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revocar el acceso en Salesflare

Elimina la clave de API en Salesflare, en Ajustes, claves de API.
