---
title: Salesforce
area: connections
summary: Oportunidades, tareas y actividad de Salesforce en tus contactos y proyectos. También puede mantener actualizados los datos de contacto, si activas esa opción.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## Qué lee

Oportunidades nuevas y oportunidades que pasan a otra fase o cuyo importe cambia. Tus tareas abiertas, llamadas y otras tareas registradas como completadas con notas, además de reuniones con descripción. Lee los últimos 7 días al conectarlo y, después, los elementos nuevos cada 15 minutos.

Cada oportunidad se convierte en un proyecto de tu Graph, y los contactos asociados aparecen en las páginas de sus personas como contactos de Salesforce de su cuenta.

## Qué puede cambiar

Nada, hasta que actives **Actualizar los datos de contacto**. La sesión de Salesforce se mantiene en tu Machine.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Salesforce y pulsa **Conectar Salesforce**.
3. Inicia sesión en Salesforce y autoriza a The Machine (de Salesflare).

También puedes hacerlo en el panel: **Conexiones**, **Clientes**, elige Salesforce y pulsa **Iniciar sesión con Salesforce**. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.

Tu usuario de Salesforce necesita acceso a la API, que está incluido en la mayoría de las ediciones.

## Actualizar los datos de contacto

Cuando tu Machine tiene datos más recientes sobre uno de tus contactos de Salesforce, puede actualizar allí su cargo, teléfono y enlace de LinkedIn, si tu organización tiene un campo de LinkedIn para los contactos.

1. En **Conexiones**, abre Salesforce y pulsa **Actualizar los datos de contacto** en su tarjeta. Después, pulsa **Ver qué cambiaría**.
2. Revisa la lista y pulsa **Activar** o **Ahora no**.

Esto es lo que tiene en cuenta:

- Solo datos expresados por la propia persona, como los de su perfil de LinkedIn o Slack, o los que hayas añadido a su página. Nunca hace suposiciones.
- Solo actualiza un dato si es más reciente que el último cambio del contacto en Salesforce. Si lo editas allí, prevalece ese cambio.
- Solo actualiza los campos que hayan cambiado y nunca los deja en blanco. No cambia la dirección de correo ni la cuenta.
- Cada cambio aparece como una línea fechada en la página de la persona.

Pulsa **Desactivar** para detenerlo. Si una conexión se comparte desde tu Fleet, solo lee datos.

## Quitar la conexión

- En el panel: abre **Conexiones**, Salesforce y **Detalles**. Después, pulsa **Desconectar**. La información que ya haya importado se conserva.
- En una Machine alojada, al pulsar **Desconectar ↗** se abre tu página de configuración. Pulsa **Quitar** junto a Salesforce.

## Revocar el acceso en Salesforce

En Salesforce, abre tus ajustes personales y ve a Connected Apps OAuth Usage, o pídeselo a tu administrador. Después, revoca el acceso de The Machine. Ya no podrá leer ni cambiar nada.
