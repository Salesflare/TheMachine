---
title: Stripe
area: connections
summary: Pagos fallidos, disputas, cancelaciones y suscripciones nuevas de importe elevado. Solo tiene acceso de lectura.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## Qué lee

Eventos de tu cuenta de Stripe que pueden requerir tu atención: pagos fallidos, disputas, cancelaciones y suscripciones nuevas de importe elevado, junto con el cliente al que corresponden. El correo del cliente vincula el evento con esa persona y su organización en [Graph](graph.md).

Un pago fallido indica qué se estaba pagando (un primer pago o una renovación) y cuándo Stripe volverá a intentarlo. No indica por qué se rechazó la tarjeta: Stripe no incluye ese dato en el evento, así que ábrelo en Stripe para averiguar el motivo.

## Qué puede hacer

No puede hacer nada en Stripe. Nunca emite reembolsos, vuelve a intentar pagos ni modifica nada. Solo solicita acceso de lectura, algo que Stripe muestra antes de instalarla.

## Conectarla

Inicia sesión con Stripe, la forma más sencilla:

1. En el panel de control: **Conexiones**, **Clientes**, Stripe. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Stripe. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Stripe**. Stripe te pregunta qué cuenta quieres usar y muestra qué puede leer The Machine.
3. Pulsa **Instalar**. Volverás al punto de partida y Stripe quedará conectada.

Si usas tu propio ordenador, también puedes pegar una clave restringida:

1. En Stripe, crea una clave restringida con acceso de lectura a Events, Customers y Account, y sin acceso al resto.
2. Busca el ID de tu cuenta (acct_...) en Ajustes, Detalles de la empresa.
3. Abre Stripe como antes (o ejecuta `assistant connect stripe`), abre **O pega una clave restringida**, pega el ID de la cuenta y la clave, y pulsa **Conectar**.

Si usas tu propio ordenador y todavía no está disponible la opción Iniciar sesión con Stripe, Conexiones te lo indica y abre directamente este formulario.

## Conectarla una vez para el equipo

En un Fleet de trabajo, una persona propietaria o administradora conecta Stripe una vez y la comparte con el equipo:

1. Conecta Stripe en tu propia Machine (arriba). El cuadro **Conexiones compartidas** de la pestaña del Fleet también incluye **Conectar Stripe**.
2. En la pestaña del Fleet, abre **Compartir Stripe**. Todo el mundo aparece seleccionado; desmarca a quien no deba tener acceso. Pulsa **Compartir**.

Las Machines de tus compañeros de equipo también podrán leer sus datos. Conexiones indica quién la ha compartido, y solo los administradores del Fleet pueden cambiarlo o dejar de compartirla. Tu Machine renueva su acceso cada hora, así que, cuando está apagada, se pausa su acceso a Stripe. Nadie obtiene tus datos de inicio de sesión. Si vuelves a iniciar sesión con Stripe, seguirá compartida. Más información: [Fleets](fleet.md).

¿Has compartido una clave pegada? Es posible que tus compañeros de equipo aún la tengan. Al iniciar sesión con Stripe, se añade el inicio de sesión y la clave sigue compartida. Para cambiarlo, pulsa **Dejar de compartir**, revoca la clave en Stripe y luego comparte el inicio de sesión.

Si un compañero de equipo también conecta por su cuenta la misma cuenta de Stripe, solo se lee una vez: la conexión compartida queda en segundo plano.

No se puede compartir una conexión de Stripe hecha a través de un servicio cuya clave también da acceso a otras aplicaciones. En su lugar, conecta Stripe directamente para el equipo.

## Quitarla

- En el panel de control: **Conexiones**, abre Stripe y pulsa **Detalles** y luego **Desconectar**. Lo que ya haya importado se conserva.
- En una Machine alojada, Stripe muestra **Desconectar ↗** si has iniciado sesión. Se abrirá tu página de configuración: pulsa **Quitar** junto a Stripe.
- Si la has compartido con un Fleet, primero pulsa **Dejar de compartir** en la pestaña del Fleet.

## Revocar el acceso en Stripe

- Si has iniciado sesión con Stripe: en Stripe, abre Ajustes, Aplicaciones instaladas y quita The Machine.
- Si has usado una clave restringida: en Stripe, abre Developers, API keys y elimina o renueva la clave.
