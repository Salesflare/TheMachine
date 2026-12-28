---
title: Amigos y la Network
area: fleet
summary: Añade amigos por nombre de usuario, encuentra a gente que conoces y que tiene una Machine, y vincula una Machine en tu propio ordenador.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, machine/fleet/meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 91652e76e1d13cf1
---
## Amigos

Añade a alguien con su nombre de usuario exacto, en la pestaña **Fleet**, en Amigos. Tus amigos pueden preguntar quién conoce a alguien, obtener contexto para reuniones y presentaciones cercanas, y ver cuándo estás ocupado (solo las horas, nunca los detalles). Los días que el calendario no permite determinar se muestran como desconocidos, nunca como libres. Puedes eliminar o bloquear a un amigo cuando quieras.

## Encuentra a gente que conoces

En **Fleet**, dentro de **Network**:

- «Comprobar cuáles de mis contactos tienen una Machine» sugiere a gente que conoces.
- «Permitir que me encuentren quienes tienen mi correo» permite que te encuentren.

Ambas opciones están activadas de forma predeterminada y desactivadas en el nivel de seguridad Prudente. Puedes desactivar cualquiera cuando quieras; se mantiene tu elección. Pueden encontrarte por el correo con el que inicias sesión (siempre activado) y por las direcciones que has conectado. Cada una tiene su propio interruptor en **Localizable por**, excepto las direcciones compartidas, como info@, que permanecen desactivadas hasta que las actives.

Cuando activas esta opción, la gente que conoces aparece enseguida como una tarea, y también lo hace más adelante cuando se une. Cada persona incluye las opciones **Amigo** y **Familia** (**Conectar** para un compañero de trabajo), **Ahora no** y **No sugerir nunca** en el menú ⋯. Cuando ya sois amigos, deja de aparecer como sugerencia. **Salir de la Network** te elimina de ella.

Las personas que encuentra aparecen con **Tiene una Machine** en tu lista de Personas. Comprueba las direcciones de tus mensajes y las que hayas añadido a una persona con **Editar**: si alguien se registró con otra dirección, añádela a su ficha. En la página de alguien a quien ha encontrado, **Añadir como amigo** envía la misma solicitud que Conectar (**Añadir como familia** está en el menú ⋯).

Para alguien que no tiene una Machine, aparece **Invitar a The Machine**: abre el correo que recibirá en **¿Enviar este correo?**, el mismo que para cualquier tarea, para que puedas cambiarlo si quieres. No se envía nada hasta que pulses **Enviar ahora**. Si cierras la ventana, la invitación queda pendiente como tarea. Si no tienes un buzón desde el que enviar: **Copiar** o **Abrir en tu correo**.

También cuentan los números de teléfono: los de tus chats de WhatsApp con personas a las que has escrito o con las que te has reunido, y los que hayas añadido con **Editar**. El número de WhatsApp que has vinculado y los números de la sección Sobre ti permiten que te encuentren. Cada uno tiene su propio interruptor en **Localizable por**. Un número solo permite encontrar a alguien si esa persona también te ha buscado o si sois amigos, así nadie puede probar números para averiguar quién tiene una Machine.

## Organiza reuniones con otras Machines

Cuando alguien con una Machine escribe «quedemos la semana que viene», tu Machine pide a la suya los horarios libres y encuentra uno que os venga bien a ambos, dentro de vuestro horario laboral. Cada uno recibe una tarea, como «Quedar con Alex Example», con la hora debajo. Pulsa **Reservar**, **Otra hora** o **No hace falta**. La invitación solo se envía cuando ambos habéis pulsado Reservar.

Solo se comparte si estás libre u ocupado, cifrado de extremo a extremo, durante un máximo de 14 días y en intervalos de 15 minutos. Los eventos privados cuentan como ocupado. Una Machine solo puede preguntar si os habéis enviado correos en ambos sentidos. Configúralo en **Qué pueden preguntar otras Machines a la mía**: **Libre/ocupado para agendar** o **Desactivado**, junto con la duración de las reuniones, el margen y los horarios que prefieras. Cada solicitud aparece en Actividad, en Calendario.

Un horario solo cuenta como libre si así lo indica tu calendario. Tu Machine no ofrece horarios si no hay ningún calendario conectado, si no se ha podido leer durante un día o si son a más de 30 días vista. Los eventos de todo el día cuentan como ocupados si están marcados como Ocupado, y los eventos marcados como Libre nunca cuentan como ocupados. Un evento de todo el día que añade una tarea cuenta como Libre, a menos que estés de viaje o tengas esos días ocupados: en ese caso, lo indica antes de que lo añadas.

Si la otra persona no tiene una Machine o no responde, el borrador del correo incluye un enlace para que elija uno de tus horarios libres. La hora que elija aparecerá como una tarea con **Reservar**. No se reserva nada hasta que pulses el botón.

Un inicio de sesión de Google que [solo lee tu calendario](google-calendar.md#what-it-can-do) no puede reservar. En ese caso, tu Machine no le pregunta a la suya y el borrador del correo incluye el enlace. Al pulsar **Reservar** en el horario que elija la otra persona, recibirás un correo con la hora para revisarlo y enviarlo.

El enlace solo muestra horarios libres según las mismas reglas, y ningún otro dato sobre ti. Deja de funcionar cuando se reserva la reunión o al cabo de 14 días. En el correo aparece como «Elegir una hora». Al pie de la página pone «La Machine de Alex ha encontrado estos horarios. Consigue la tuya.», con tu nombre. Desactiva esta opción con **Pie en los enlaces de reserva**. Cada enlace y cada elección aparecen en Actividad.

## Una Machine en tu propio ordenador

Para unirte a la Network desde una Machine que ejecutas tú:

1. En el panel de tu Machine, abre **Ajustes** y pulsa **Unirse a la Network**.
2. En la página que se abre, inicia sesión (o crea una cuenta) y confirma. Tu Machine lo detecta automáticamente, sin necesidad de reiniciarla.

Si la Network deja de reconocer una Machine que ya habías vinculado, abre **Fleet** y pulsa **Emparejar de nuevo**. Inicia sesión y confirma en la página que se abre.

También puedes hacerlo con código: pulsa **Vincular una Machine autoalojada** en la página de tu cuenta en app.themachine.computer y ejecuta `assistant fleet-pair` con el código en tu ordenador. Después, reinicia. El código solo se puede usar una vez y dura 15 minutos.

Puedes tener hasta 5 Machines por cuenta. Puedes desconectar cada una desde esa página.
