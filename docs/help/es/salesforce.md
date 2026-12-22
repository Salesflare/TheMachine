---
title: Salesforce
area: connections
summary: Oportunidades, tareas y actividad de Salesforce en tus personas y proyectos. Puede mantener actualizados los datos de contacto, si activas esta opción.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## Qué lee

Oportunidades nuevas y oportunidades que pasan a otra fase o cambian de importe. Tus tareas abiertas, llamadas y otras tareas marcadas como hechas con notas, además de reuniones con descripción. Lee los últimos 7 días al conectarlo y, después, los nuevos datos cada 15 minutos.

Cada oportunidad se convierte en un proyecto de tu Graph, y los contactos que incluye aparecen en sus páginas de persona como contactos de Salesforce de la cuenta correspondiente.

## Qué puede cambiar

Nada, hasta que actives **Actualizar los datos de contacto**. Tu inicio de sesión de Salesforce permanece en tu Machine.

## Conectarlo

En una Machine alojada:

1. Abre la página de configuración en app.themachine.computer/setup y ve a **Más fuentes**.
2. Abre Salesforce y pulsa **Conectar Salesforce**.
3. Inicia sesión en Salesforce y autoriza a The Machine (creada por Salesflare).

También puedes hacerlo desde el panel: **Conexiones**, **Clientes**, elige Salesforce y pulsa **Iniciar sesión con Salesforce**. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.

Tu usuario de Salesforce necesita acceso a la API, que incluyen la mayoría de las ediciones.

## Actualizar los datos de contacto

Cuando tu Machine encuentra datos más recientes sobre uno de tus contactos de Salesforce, puede actualizar allí el contacto: el puesto, el teléfono y el enlace de LinkedIn, si tu organización tiene un campo de LinkedIn en los contactos.

1. En **Conexiones**, abre Salesforce y, en su tarjeta, pulsa **Actualizar los datos de contacto**. Después, pulsa **Ver qué cambiaría**.
2. Revisa la lista y pulsa **Activar** o **Ahora no**.

Qué tiene en cuenta:

- Solo datos compartidos por la propia persona, como los de su perfil de LinkedIn o Slack, o los que hayas añadido a su página. Nunca hace suposiciones.
- Solo si el dato es más reciente que el último cambio del contacto en Salesforce. Si se modifica allí, prevalece el cambio de Salesforce.
- Solo los campos que tengan un valor distinto, nunca los vacíos. No cambia nunca el correo electrónico ni la cuenta.
- Cada cambio aparece como una línea con fecha en la página de la persona.

Pulsa **Desactivar** para detenerlo. Una conexión que comparta tu Fleet solo tiene acceso de lectura.

## Quitar la conexión

- En el panel: ve a **Conexiones**, abre Salesforce y pulsa **Detalles** y luego **Desconectar**. Los datos que ya haya importado se mantienen.
- En una Machine alojada, pulsa **Desconectar ↗** para abrir la página de configuración y, junto a Salesforce, pulsa **Quitar**.

## Revocar el acceso en Salesforce

En Salesforce, abre tus ajustes personales y ve a Connected Apps OAuth Usage, o pídeselo a tu administrador. Después, revoca el acceso de The Machine. Ya no podrá leer ni cambiar nada.
