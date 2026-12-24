---
title: Stripe
area: connections
summary: Pagos fallidos, disputas, cancelaciones y suscripciones nuevas de importe elevado. Solo tiene acceso de lectura.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## Qué lee

Eventos de tu cuenta de Stripe que pueden requerir tu atención: pagos fallidos, disputas, cancelaciones y suscripciones nuevas de importe elevado, junto con el cliente al que corresponden. El correo del cliente vincula el evento con esa persona y su organización en [Graph](graph.md).

Un pago fallido indica qué pago era (el primero, una renovación) y cuándo volverá a intentarlo Stripe. No indica por qué se rechazó la tarjeta: Stripe omite ese dato del evento, así que ábrelo en Stripe para averiguarlo.

En una cuenta de Stripe que hayas conectado tú, un pago fallido se convierte en una tarea cuando Stripe ya no vuelve a intentarlo, y una disputa, cuando necesita una respuesta. Varias pequeñas pueden agruparse en una sola tarea. No debería aparecer ninguna mientras Stripe siga reintentando el pago o si un compañero ya se está ocupando del asunto. Un pago fallido o una disputa nunca marca una tarea como hecha. Si un compañero comparte una cuenta contigo, le corresponde a él actuar.

Tu Machine lee los eventos nuevos cada 15 minutos. Para leerlos al momento, pulsa **Revisar ahora** en **Tareas**.

## Qué puede hacer

Nada en Stripe. Nunca emite reembolsos, reintenta pagos ni cambia nada. Solo solicita acceso de lectura, algo que Stripe te muestra antes de instalarla.

## Conectar

Inicia sesión con Stripe, la forma más fácil:

1. En el panel: **Conexiones**, **Clientes**, Stripe. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Stripe. Si usas tu propio ordenador, primero vincula tu Machine a tu cuenta.
2. Pulsa **Iniciar sesión con Stripe**. Stripe te pregunta qué cuenta quieres usar y te muestra a qué puede acceder The Machine.
3. Pulsa **Instalar**. Volverás al punto de partida y Stripe quedará conectado.

Si usas tu propio ordenador, también puedes pegar una clave restringida:

1. En Stripe, crea una clave restringida con acceso de lectura a Events, Customers y Account, y sin acceso al resto. Añade acceso de lectura a Charges para ver de qué cliente es una disputa.
2. Busca el ID de tu cuenta (acct_...) en Ajustes, Datos de la empresa.
3. Abre Stripe como se indica arriba (o ejecuta `assistant connect stripe`), abre **O pega una clave restringida**, pega el ID de la cuenta y la clave, y pulsa **Conectar**.

Si usas tu propio ordenador y todavía no está disponible la opción de iniciar sesión con Stripe, Conexiones te lo indica y abre este formulario directamente.

## Conectarlo una vez para tu equipo

En un Fleet de trabajo, el propietario o un administrador conecta Stripe una vez y lo comparte con el equipo:

1. Conecta Stripe en tu Machine (arriba). El cuadro **Conexiones compartidas** de la pestaña **Fleet** también incluye **Conectar Stripe**.
2. En la pestaña **Fleet**, abre **Compartir Stripe**. Todo el mundo aparece seleccionado; desmarca a quien no deba tener acceso. Pulsa **Compartir**.

Las Machines de tus compañeros también podrán acceder. En Conexiones se muestra quién lo ha compartido, y solo los administradores del Fleet pueden cambiarlo o dejar de compartirlo. Tu Machine renueva su acceso cada hora, así que, si se desconecta, se interrumpirá su acceso a Stripe. Nadie obtiene tus datos de inicio de sesión. Si vuelves a iniciar sesión con Stripe, seguirá compartido. Más información: [Fleets](fleet.md).

¿Has compartido una clave pegada? Es posible que tus compañeros aún la tengan, así que, al iniciar sesión con Stripe, se añade ese acceso y la clave sigue compartida. Para cambiarlo, pulsa **Dejar de compartir**, revoca la clave en Stripe y luego comparte el acceso con inicio de sesión.

Si un compañero también conecta por su cuenta la misma cuenta de Stripe, solo se lee una vez: la conexión compartida queda en pausa.

No se puede compartir Stripe si está conectado a través de un servicio cuya clave permite acceder también a otras aplicaciones. En su lugar, conecta Stripe directamente para el equipo.

## Quitar la conexión

- En el panel: **Conexiones**, abre Stripe y pulsa **Detalles** y luego **Desconectar**. Se conservará lo que ya se haya importado.
  Si vuelves a conectar la misma cuenta, continuará donde lo dejó: no se importará nada dos veces.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Stripe en la página de configuración.
- Si lo compartiste con un Fleet, primero pulsa **Dejar de compartir** en la pestaña **Fleet**.

## Revocar el acceso en Stripe

- Si iniciaste sesión con Stripe: en Stripe, abre Ajustes, Aplicaciones instaladas y desinstala The Machine. El acceso terminará de inmediato. En una Machine alojada, Stripe se desconectará automáticamente, normalmente en unos minutos. Si usas tu propio ordenador o compartes la conexión con un Fleet, seguirá apareciendo y te pedirá que vuelvas a iniciar sesión hasta que la desconectes.
- Si usaste una clave restringida: en Stripe, abre Developers, API keys y elimina o renueva la clave.
