---
title: Salesflare CRM
area: connections
summary: Cuentas, contactos y oportunidades para saber quién importa. Lee los datos con tu clave de API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 364dc0cd354a00f2
---
## Qué lee

Tus cuentas, contactos y oportunidades de Salesflare, y el feed de cada cuenta: correos de compañeros en los que no estabas incluido y reuniones con notas.

En la [Bandeja de entrada](inbox.md), las conversaciones de correo de Salesflare aparecen con el nombre del cliente y muestran el asunto, igual que en Gmail. Abre una conversación para leer lo que se envió. Si el último correo dio lugar a una tarea marcada como hecha o como No hace falta, la fila conserva el enlace. Las tareas que se cierran con el estado **Parece hecha** no aparecen en la fila de la Bandeja de entrada.

Los correos conservan el espacio entre párrafos y los saltos de línea sencillos, con una línea en blanco entre la firma y el mensaje citado debajo. Los correos antiguos recuperan el espaciado cuando se reciben mediante una sincronización normal.

## Qué puede cambiar

Nada. (En tu propio ordenador, el ajuste `join_pipelines` puede añadirte a cuentas de los pipelines que elijas. Está desactivado de forma predeterminada.)

## Conectarlo

1. En Salesflare, abre [Ajustes, Claves de API](https://app.salesflare.com/#/settings/apikeys) y crea una clave.
2. En una Machine alojada: abre la página de configuración en app.themachine.computer/setup, ve a **Más fuentes**, abre Salesflare CRM, pega la clave y pulsa **Conectar**.
3. En el panel: **Conexiones**, **Clientes**, Salesflare CRM, pega la clave y pulsa **Conectar**. La tarjeta te mostrará el progreso.

## Detalles de sincronización

En **Conexiones**, **Clientes**, Salesflare muestra el progreso: las cuentas revisadas en esta ronda, las que se hayan omitido porque Salesflare iba demasiado lento y aquellas a las que no puede acceder tu clave de API (**sin acceso**). Si una ronda dura horas, te avisará de que puede haberse bloqueado.

Sus recuentos muestran las cuentas que ha leído esta semana y los correos y reuniones que ha incorporado.

Que algunas cuentas no estén accesibles no es motivo de preocupación: el resto se importa con normalidad. Si tu clave de API no puede abrir ninguna cuenta, la tarjeta indica **Necesita tu ayuda**: usa la clave de un usuario que pueda verlas. Una clave nueva empieza desde cero y vuelve a leer la última semana. Si Salesflare agota el tiempo de espera, pero cada reintento consigue conectarse, indica que Salesflare va **lento a veces**.

Si Salesflare no ha activado el acceso al feed mediante claves de API para tu equipo, la tarjeta te lo indicará: no se recibirán correos ni reuniones hasta que el equipo de soporte de Salesflare lo active. Lo comprueba cada 10 minutos durante el primer día, luego aproximadamente cada hora, y se reanuda automáticamente cuando funciona.

- **Detener**: no se importará nada nuevo hasta que pulses **Empieza**. Continuará desde donde se quedó.
- **Reiniciar sincronización**: vuelve a empezar y lee de nuevo la última semana. No se pierde nada de lo que ya se había importado.
- **Claves de API**: abre la página de claves de API de Salesflare para crear una nueva.

## Desconectarlo

- En el panel: **Conexiones**, abre Salesflare, **Detalles** y luego **Desconectar**. Se conserva todo lo que ya se había importado.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Salesflare en la página de configuración.

## Revocar el acceso en Salesflare

Elimina la clave de API en Salesflare, en Ajustes, Claves de API.
