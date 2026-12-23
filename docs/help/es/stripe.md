---
title: Stripe
area: connections
summary: Pagos fallidos, disputas, cancelaciones y nuevas suscripciones importantes. Solo tiene acceso de lectura.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## Qué lee

Eventos de tu cuenta de Stripe que pueden requerir tu atención: pagos fallidos, disputas, cancelaciones y nuevas suscripciones importantes, junto con el cliente al que corresponden. El correo del cliente relaciona el evento con esa persona y su organización en [Graph](graph.md).

Un pago fallido indica a qué corresponde (un primer pago, una renovación) y cuándo volverá a intentarlo Stripe. No indica por qué se rechazó la tarjeta: Stripe no incluye ese dato en el evento, así que ábrelo en Stripe para conocer el motivo.

En una cuenta de Stripe que hayas conectado tú, un pago fallido se convierte en una tarea cuando Stripe no va a volver a intentarlo, y una disputa se convierte en una tarea cuando necesita respuesta. Varias de poca cuantía pueden llegar como una sola tarea. Si Stripe sigue intentándolo o un compañero ya se está encargando, no debería aparecer ninguna tarea. Un pago fallido o una disputa nunca cambia una tarea a Hecho. Si un compañero comparte contigo una cuenta, le corresponde a él encargarse.

Tu Machine busca eventos nuevos cada 15 minutos. Para leerlos al momento, pulsa **Revisar ahora** en **Tareas**.

## Qué puede hacer

Nada en Stripe. Nunca devuelve pagos, vuelve a intentarlo ni cambia nada. Solo solicita acceso de lectura, y Stripe te lo muestra antes de que la instales.

## Conectarla

Inicia sesión con Stripe, la opción más sencilla:

1. En el panel: **Conexiones**, **Clientes**, Stripe. O, en la página de configuración de una Machine alojada en app.themachine.computer/setup: **Más fuentes**, Stripe. Si usas tu propio ordenador, primero vincúlalo a tu cuenta.
2. Pulsa **Iniciar sesión con Stripe**. Stripe te pregunta qué cuenta quieres usar y te muestra qué puede leer The Machine.
3. Pulsa **Instalar**. Volverás al lugar donde empezaste y Stripe quedará conectada.

Si usas tu propio ordenador, también puedes pegar una clave restringida:

1. En Stripe, crea una clave restringida con acceso de lectura a Events, Customers y Account, y sin acceso al resto. Añade acceso de lectura a Charges para ver de qué cliente es una disputa.
2. Busca el ID de tu cuenta (acct_...) en Ajustes, Business details.
3. Abre Stripe como se indica arriba (o ejecuta `assistant connect stripe`), abre **O pega una clave restringida**, pega el ID de la cuenta y la clave, y pulsa **Conectar**.

Si usas tu propio ordenador y todavía no está disponible la opción Iniciar sesión con Stripe, Conexiones te lo indica y abre este formulario directamente.

## Conectarla una vez para el equipo

En un Fleet de trabajo, un propietario o administrador conecta Stripe una vez y la comparte con el equipo:

1. Conecta Stripe en tu propia Machine (arriba). El recuadro **Conexiones compartidas** de la pestaña Fleet también incluye **Conectar Stripe**.
2. En la pestaña Fleet, abre **Compartir Stripe**. Todos están seleccionados; desmarca a quienes no deban tener acceso. Pulsa **Compartir**.

Así, las Machines de tus compañeros también podrán leer la cuenta. Conexiones muestra quién la ha compartido, y solo los administradores del Fleet pueden cambiarla o dejar de compartirla. Tu Machine renueva su acceso cada hora, así que, mientras esté apagada, Stripe dejará de actualizarse en sus Machines. Nadie obtiene tus credenciales de inicio de sesión. Si vuelves a iniciar sesión con Stripe, seguirá compartida. Más información: [Fleets](fleet.md).

¿Has compartido una clave pegándola? Es posible que tus compañeros aún la tengan, así que, al iniciar sesión con Stripe, se añade ese acceso y la clave sigue compartida. Para cambiarlo, pulsa **Dejar de compartir**, revoca la clave en Stripe y luego comparte el acceso de inicio de sesión.

Si un compañero también conecta por su cuenta la misma cuenta de Stripe, solo se lee una vez y la conexión compartida queda en pausa.

No se puede compartir Stripe si la has conectado mediante un servicio cuya clave también da acceso a otras aplicaciones. Conecta Stripe directamente para compartirla con el equipo.

## Quitarla

- En el panel: **Conexiones**, abre Stripe, **Detalles** y luego **Desconectar**. Lo que ya haya importado se conserva.
- En una Machine alojada, también puedes pulsar **Quitar** junto a Stripe en la página de configuración.
- Si la has compartido con un Fleet, primero pulsa **Dejar de compartir** en la pestaña Fleet.

## Revocar el acceso en Stripe

- Si has iniciado sesión con Stripe: en Stripe, abre Ajustes, Installed apps y desinstala The Machine. El acceso termina de inmediato. En una Machine alojada, Stripe se desconecta automáticamente, normalmente en unos minutos. En tu propio ordenador, o si la compartes con un Fleet, seguirá apareciendo y te pedirá que vuelvas a iniciar sesión hasta que la desconectes.
- Si usas una clave restringida: en Stripe, abre Developers, API keys y elimina o renueva la clave.
