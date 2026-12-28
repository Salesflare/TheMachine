---
title: Salesforce
area: connections
summary: Oportunidades, tareas y actividad de Salesforce en tus personas y proyectos. Puede mantener actualizados los datos de contacto, si activas esa opción.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## Qué lee

Las nuevas oportunidades y las que cambian de etapa o de importe. Tus tareas abiertas, llamadas y otras tareas marcadas como hechas con notas, además de reuniones con descripción. Lee los últimos 7 días al conectarlo y, después, los datos nuevos cada 15 minutos.

Cada oportunidad se convierte en un proyecto de tu Graph, y los contactos asociados aparecen en las páginas de las personas correspondientes como contactos de Salesforce en su cuenta.

## Qué puede cambiar

Nada, hasta que actives **Actualizar los datos de contacto**. El inicio de sesión de Salesforce se queda en tu Machine.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Salesforce y pulsa **Conectar Salesforce**.
3. Inicia sesión en Salesforce y da permiso a The Machine (creada por Salesflare).

También puedes hacerlo desde el panel: **Conexiones**, **Clientes**, selecciona Salesforce y pulsa **Iniciar sesión con Salesforce**. En tu propio ordenador, primero vincúlalo a tu cuenta.

Tu usuario de Salesforce necesita acceso a la API, incluido en la mayoría de las ediciones.

## Actualizar los datos de contacto

Si tu Machine encuentra datos más recientes de uno de tus contactos de Salesforce, puede actualizar el contacto allí: el cargo, el teléfono y el enlace de LinkedIn, si tu organización tiene un campo de LinkedIn en los contactos.

1. En **Conexiones**, abre Salesforce y pulsa **Actualizar los datos de contacto** en su tarjeta. Después, pulsa **Ver qué cambiaría**.
2. Revisa la lista y pulsa **Activar** o **Ahora no**.

Esto es lo que tiene en cuenta:

- Solo los datos escritos por la propia persona, como los de sus perfiles de LinkedIn o Slack, o los que hayas añadido en su página. Nunca hace suposiciones.
- Solo si el dato es más reciente que el último cambio del contacto en Salesforce. Si se ha editado allí, prevalece esa versión.
- Solo los campos que hayan cambiado, y nunca un campo vacío. No modifica la dirección de correo ni la cuenta.
- Cada cambio aparece como una línea con fecha en la página de la persona.

Pulsa **Desactivar** para detenerlo. Una conexión compartida por tu Fleet solo permite leer datos.

## Quitar la conexión

- En el panel: **Conexiones**, abre Salesforce, pulsa **Detalles** y, después, **Desconectar**. Los datos que ya haya importado se quedan.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Salesforce en tu página de configuración.

## Revocar el acceso en Salesforce

En Salesforce, abre tus ajustes personales y ve a Connected Apps OAuth Usage, o pídeselo a tu administrador. Después, revoca el acceso de The Machine. Ya no podrá leer ni cambiar nada.
