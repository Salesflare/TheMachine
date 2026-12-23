---
title: Stripe
area: connections
summary: Pagos fallidos, disputas, cancelaciones y suscripciones nuevas de importe elevado. Solo lee.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## Qué lee

Eventos de tu cuenta de Stripe que pueden requerir tu atención: pagos fallidos, disputas, cancelaciones y suscripciones nuevas de importe elevado, junto con el cliente al que corresponden. El correo del cliente vincula el evento con esa persona y su organización en [Graph](graph.md).

Un pago fallido indica a qué corresponde (un primer pago, una renovación) y cuándo volverá a intentarlo Stripe. No indica por qué se rechazó la tarjeta: Stripe no incluye ese dato en el evento, así que ábrelo en Stripe para saber el motivo.

Tu Machine lee los eventos nuevos cada 15 minutos. Para leerlos al momento, pulsa **Revisar ahora** en **Tareas**.

## Qué puede hacer

Nada en Stripe. Nunca emite reembolsos, reintenta pagos ni cambia nada. Solo solicita acceso de lectura, y Stripe te lo muestra antes de que la instales.

## Conectarla

Inicia sesión con Stripe, la forma más fácil:

1. En el dashboard: **Conexiones**, **Clientes**, Stripe. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Stripe. En tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Stripe**. Stripe te pregunta qué cuenta quieres usar y te muestra qué puede leer The Machine.
3. Pulsa **Instalar**. Volverás al punto de partida y Stripe quedará conectado.

En tu propio ordenador, también puedes pegar una clave restringida:

1. En Stripe, crea una clave restringida con acceso de lectura a Events, Customers y Account, y sin acceso a nada más.
2. Busca el ID de tu cuenta (acct_...) en Ajustes, Datos de la empresa.
3. Abre Stripe como antes (o ejecuta `assistant connect stripe`), abre **O pega una clave restringida**, pega el ID de la cuenta y la clave, y pulsa **Conectar**.

En tu propio ordenador, si todavía no está disponible Iniciar sesión con Stripe, Conexiones te lo indica y abre directamente este formulario.

## Conectarla una vez para el equipo

En un Fleet de trabajo, una persona propietaria o administradora conecta Stripe una vez y la comparte con el equipo:

1. Conecta Stripe en tu propia Machine (arriba). El cuadro **Conexiones compartidas** de la pestaña Fleet también incluye **Conectar Stripe**.
2. En la pestaña Fleet, abre **Compartir Stripe**. Todo el mundo está seleccionado; desmarca a quien no deba tener acceso. Pulsa **Compartir**.

Las Machines de tus compañeros también podrán leer los datos. En Conexiones se muestra quién la compartió, y solo los administradores del Fleet pueden cambiarla o dejar de compartirla. Tu Machine renueva su acceso cada hora, así que, mientras está apagada, su conexión a Stripe se pausa. Nadie obtiene tus credenciales de inicio de sesión. Si vuelves a iniciar sesión con Stripe, seguirá compartida. Más información: [Fleets](fleet.md).

¿Has compartido una clave pegada? Puede que tus compañeros aún la tengan, así que, al iniciar sesión con Stripe, se añade ese acceso y la clave sigue compartida. Para cambiarlo, pulsa **Dejar de compartir**, revoca la clave en Stripe y luego comparte el acceso de inicio de sesión.

Si un compañero también conecta por su cuenta esa misma cuenta de Stripe, los datos se leen una sola vez y la conexión compartida queda en pausa.

No se puede compartir una conexión a Stripe hecha mediante un servicio cuya clave también da acceso a otras aplicaciones. En su lugar, conecta Stripe directamente para el equipo.

## Quitarla

- En el dashboard: **Conexiones**, abre Stripe, **Detalles** y luego **Desconectar**. Los datos que ya haya importado se conservan.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Stripe en la página de configuración.
- Si la compartiste con un Fleet, primero pulsa **Dejar de compartir** en la pestaña Fleet.

## Revocar el acceso en Stripe

- Si iniciaste sesión con Stripe: en Stripe, abre Ajustes, Aplicaciones instaladas y desinstala The Machine. El acceso termina de inmediato. En una Machine alojada, Stripe se desconecta por sí sola, normalmente en unos minutos. En tu propio ordenador, o si la compartes con un Fleet, seguirá apareciendo y te pedirá que vuelvas a iniciar sesión hasta que la desconectes.
- Si usaste una clave restringida: en Stripe, abre Desarrolladores, Claves de API y elimina o rota la clave.
