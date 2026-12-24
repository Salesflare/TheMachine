---
title: Stripe
area: connections
summary: Pagos fallidos, disputas, cancelaciones y nuevas suscripciones de gran importe. Solo lee.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: cc1d97a4e09c2569
---
## Qué lee

Eventos de tu cuenta de Stripe que pueden requerir tu atención: pagos fallidos, disputas, cancelaciones y nuevas suscripciones de gran importe, junto con el cliente al que corresponden. El correo del cliente vincula el evento con esa persona y su organización en [Graph](graph.md).

Un pago fallido indica para qué era (un primer pago o una renovación) y cuándo Stripe volverá a intentarlo. No indica por qué se rechazó la tarjeta: Stripe no incluye ese dato en el evento, así que ábrelo en Stripe para averiguarlo.

En una cuenta de Stripe que hayas conectado tú, un pago fallido se convierte en una tarea cuando Stripe ya no vaya a volver a intentarlo, y en una disputa cuando necesite una respuesta. Varios pagos pequeños pueden llegar en una sola tarea. Mientras Stripe siga reintentando el pago o un compañero ya se esté ocupando, no debería aparecer ninguna. Un pago fallido o una disputa nunca marca una tarea como hecha. En una cuenta que comparte contigo un compañero, le corresponde a esa persona ocuparse del asunto.

Tu Machine lee los eventos nuevos cada 15 minutos. Para leerlos de inmediato, pulsa **Revisar ahora** en **Tareas**.

## Qué puede hacer

No hace nada en Stripe. Nunca emite reembolsos, vuelve a intentar pagos ni modifica nada. Solo solicita acceso de lectura, y Stripe te lo indica antes de que la instales.

## Conectarla

Inicia sesión con Stripe, la forma más sencilla:

1. En el panel: **Conexiones**, **Clientes**, Stripe. O en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Stripe. Si usas tu propio ordenador, primero vincula tu cuenta.
2. Pulsa **Iniciar sesión con Stripe**. Stripe te pregunta qué cuenta quieres usar y te muestra qué puede leer The Machine.
3. Pulsa **Instalar**. Volverás al lugar donde empezaste y Stripe estará conectada.

Si usas tu propio ordenador, también puedes pegar una clave restringida:

1. En Stripe, crea una clave restringida con permiso de lectura para Events, Customers y Account, y sin permisos para todo lo demás. Añade permiso de lectura para Charges para ver de qué cliente es una disputa.
2. Busca el ID de tu cuenta (acct_...) en Ajustes, Datos de la empresa.
3. Abre Stripe como se indica arriba (o ejecuta `assistant connect stripe`), abre **O pega una clave restringida**, pega el ID de la cuenta y la clave, y pulsa **Conectar**.

Si usas tu propio ordenador y la opción Iniciar sesión con Stripe aún no está disponible, Conexiones te lo indica y abre directamente este formulario.

## Conectarla una vez para tu equipo

En un Fleet de trabajo, el propietario o administrador conecta Stripe una vez y la comparte con el equipo:

1. Conecta Stripe en tu propia Machine (arriba). En la pestaña Fleet también encontrarás **Conectar Stripe** en el cuadro **Conexiones compartidas**.
2. En la pestaña Fleet, abre **Compartir Stripe**. Todos aparecen seleccionados; desmarca a quien no deba tener acceso. Pulsa **Compartir**.

Las Machines de tus compañeros también podrán leer los datos. En Conexiones se indica quién la ha compartido, y solo los administradores del Fleet pueden cambiarla o dejar de compartirla. Tu Machine renueva su acceso cada hora, así que, mientras esté desconectada, Stripe se pausará para ellos. Nadie obtiene tus credenciales de inicio de sesión. Si vuelves a iniciar sesión con Stripe, seguirá compartida. Más información: [Fleets](fleet.md).

¿Has compartido una clave pegada? Puede que tus compañeros aún la tengan, así que al iniciar sesión con Stripe se añade esa forma de acceso junto a la clave, que seguirá compartida. Para cambiarlo, pulsa **Dejar de compartir**, revoca la clave en Stripe y luego comparte el inicio de sesión.

Si un compañero también conecta por su cuenta la misma cuenta de Stripe, solo se lee una vez: la conexión compartida queda en pausa.

No se puede compartir una conexión de Stripe a través de un servicio cuya clave también da acceso a otras aplicaciones. Conecta Stripe directamente para el equipo.

## Quitarla

- En el panel: **Conexiones**, abre Stripe, **Detalles** y, después, **Desconectar**. Se conserva todo lo que ya se haya importado.
  Si vuelves a conectar la misma cuenta, continuará donde lo dejó: no se importará nada dos veces.
- Si usas una Machine alojada, también puedes pulsar **Quitar** junto a Stripe en la página de configuración.
- Si la has compartido con un Fleet, primero pulsa **Dejar de compartir** en la pestaña Fleet.

## Revocar el acceso en Stripe

- Si has iniciado sesión con Stripe: en Stripe, abre Ajustes, Aplicaciones instaladas y desinstala The Machine. El acceso se revoca de inmediato. Si usas una Machine alojada, Stripe se desconectará automáticamente, normalmente en unos minutos. Si usas tu propio ordenador o la compartes con un Fleet, seguirá apareciendo y te pedirá que vuelvas a iniciar sesión hasta que la desconectes.
- Si usas una clave restringida: en Stripe, abre Desarrolladores, Claves de API y elimina o rota la clave.
