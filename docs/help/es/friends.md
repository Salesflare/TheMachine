---
title: Amigos y la Network
area: fleet
summary: Añade amigos por su nombre de usuario exacto, encuentra a personas que conoces y tienen una Machine, y empareja una Machine en tu propio ordenador.
covers: friends
code: friends.py, network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 3bc4e8662c75de25
---
## Amigos

Añade a alguien con su nombre de usuario exacto, en la pestaña **Fleet**, dentro de Amigos. Tus amigos pueden preguntar quién conoce a alguien, recibir contexto sobre reuniones y presentaciones de confianza, y ver cuándo estás ocupado (solo las horas ocupadas, nunca los detalles). Los días que el calendario no permite consultar aparecen como desconocidos, nunca como libres. Puedes eliminar o bloquear a un amigo cuando quieras.

## Encuentra a personas que conoces

En **Fleet**, dentro de **Network**:

- «Comprobar cuáles de mis contactos tienen una Machine» sugiere personas que conoces.
- «Permitir que me encuentren quienes tienen mi correo» permite que te encuentren.

Ambas opciones están activadas de forma predeterminada y desactivadas en el nivel de seguridad Cuidadoso. Puedes desactivar cualquiera cuando quieras; se guardará tu elección. Pueden encontrarte con el correo con el que inicias sesión (siempre activado) y con las direcciones que hayas conectado. Cada una tiene su propio interruptor en **Localizable por**, excepto las direcciones compartidas, como info@, que permanecen desactivadas hasta que las actives.

Las personas que conoces aparecen como una tarea en cuanto activas la opción y, más adelante, cuando se unan. Para cada una tienes **Amigo** y **Familia** (**Conectar** para un compañero de trabajo), **Ahora no** y **No sugerir nunca** en el menú ⋯. Cuando ya sois amigos, dejan de aparecer como sugerencia. **Salir de la Network** te elimina de ella.

En tu lista de Personas, las personas que encuentra aparecen con la etiqueta **Tiene una Machine**. Comprueba las direcciones de tus mensajes y las que hayas añadido a una persona con **Editar**: si alguien se registró con otra dirección, añádela a esa persona. En la página de una persona que haya encontrado, **Añadir como amigo** envía la misma solicitud que **Conectar** (**Añadir como familia** está en el menú ⋯).

Para alguien que no tiene una Machine, aparece **Invitar a The Machine**: se abre el correo que recibirá, con el contenido que aparece en **¿Enviar este correo?**. Es el mismo que para cualquier tarea y puedes cambiarlo si quieres. No se envía nada hasta que pulses **Enviar ahora**. Si cierras el correo, la invitación queda pendiente como tarea. Si no tienes un buzón desde el que enviar: **Copiar** o **Abrir en tu correo**.

También se tienen en cuenta los números de teléfono: los números de tus chats de WhatsApp con personas a las que has escrito o con las que te has reunido, y los que hayas añadido con **Editar**. El número de WhatsApp que has vinculado y los números de la sección Sobre ti permiten que te encuentren. Cada uno tiene su propio interruptor en **Localizable por**. Un número solo permite encontrar a alguien si esa persona también te ha buscado o si sois amigos. Así nadie puede probar números para ver quién tiene una Machine.

## Organiza reuniones con otras Machines

Cuando alguien con una Machine escribe «quedemos la semana que viene», tu Machine pregunta a la suya cuándo tienes disponibilidad y busca una hora que os venga bien a ambos, dentro de vuestro horario laboral. Cada uno recibe una tarea, como «Quedar con Alex Example», con la hora debajo. Toca **Reservar**, **Otra hora** o **No hace falta**. La invitación solo se envía cuando ambos habéis tocado Reservar.

Solo se comparte si estás libre o ocupado, con cifrado de extremo a extremo, durante un máximo de 14 días y en intervalos de 15 minutos. Los eventos privados cuentan como ocupado. Una Machine solo puede preguntar si os habéis enviado correos en ambos sentidos. Configúralo en **Qué pueden preguntar otras Machines a la mía**: **Libre/ocupado para agendar** o **Desactivado**, junto con la duración de las reuniones, el margen entre ellas y tus horas preferidas. Cada solicitud aparece en Actividad, dentro de Calendario.

Una hora solo cuenta como libre si tu calendario lo indica. Tu Machine no ofrece horas si no hay ningún calendario conectado, si no se ha podido leer durante un día o para más de 30 días en el futuro. Los eventos de todo el día cuentan como ocupados si están marcados como Ocupado, y los marcados como Libre nunca cuentan como ocupados. Un evento de todo el día que añade una tarea es Libre, salvo que estés de viaje o hayas reservado esos días: en ese caso, indica «ocupado» antes de que lo añadas.

Si la otra persona no tiene una Machine o no responde, el borrador del correo incluye un enlace para que elija una de tus horas libres. La hora que elija aparecerá como una tarea con **Reservar**. No se reserva nada hasta que lo pulses.

El enlace solo muestra las horas libres, según las mismas reglas, y no revela nada más sobre ti. Deja de funcionar cuando se reserva la reunión o al cabo de 14 días. En el correo aparece como «Elegir una hora». En la parte inferior, la página dice «La Machine de Alex ha encontrado estas horas. Consigue la tuya.», con tu nombre. Puedes desactivar esta opción con **Pie en los enlaces de reserva**. Cada enlace y cada elección aparecen en Actividad.

## Una Machine en tu propio ordenador

Para unirte a la Network desde una Machine que ejecutas por tu cuenta:

1. En el panel de control de tu Machine, abre **Ajustes** y pulsa **Unirse a la Network**.
2. En la página que se abre, inicia sesión (o crea tu cuenta) y confirma. Tu Machine se conectará automáticamente, sin reiniciarse.

Si la Network deja de reconocer una Machine que ya habías emparejado, abre **Fleet** y pulsa **Emparejar de nuevo**. Inicia sesión y confirma en la página que se abre.

También puedes usar el método con código: pulsa **Emparejar una Machine alojada por tu cuenta** en la página de tu cuenta en app.themachine.computer, ejecuta `assistant fleet-pair` con el código en tu ordenador y reinicia. El código se puede usar una sola vez durante 15 minutos.

Puedes tener hasta 5 Machines por cuenta. Puedes desconectar cada una desde ahí.
