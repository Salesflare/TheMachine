---
title: Amigos y la Network
area: fleet
summary: Añade amigos por nombre de usuario, encuentra a gente que conoces que tiene una Machine y empareja una Machine en tu propio ordenador.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: d4161294fb86b9e7
---
## Amigos

Añade a alguien con su nombre de usuario exacto, en la pestaña **Fleet**, dentro de Amigos. Tus amigos pueden preguntar quién conoce a alguien, obtener contexto sobre reuniones y presentaciones, y ver cuándo estás ocupado (solo las horas, nunca el motivo). Si el calendario no indica cómo estás un día, se muestra como desconocido, nunca como libre. Puedes eliminar o bloquear a un amigo cuando quieras.

## Encuentra a gente que conoces

En **Fleet**, dentro de **Network**:

- «Comprueba cuáles de mis contactos tienen una Machine» sugiere a gente que conoces.
- «Deja que me encuentren las personas que tienen mi correo» permite que te encuentren.

Las dos opciones están activadas de forma predeterminada y desactivadas en el nivel de seguridad Cauteloso. Puedes desactivar cualquiera cuando quieras y la elección se mantiene. Pueden encontrarte con el correo que usas para iniciar sesión (siempre activado) y con las direcciones que tengas conectadas. Cada una tiene su propio interruptor en **Localizable por**, excepto las direcciones compartidas, como info@, que permanecen desactivadas hasta que las actives.

La gente que conoces aparece enseguida como una tarea cuando activas esta opción, y también cuando se une más adelante. Cada persona incluye las opciones **Amigo** y **Familia** (**Conectar** para un compañero de trabajo), **Ahora no** y **No sugerir nunca** en el menú ⋯. Cuando ya sois amigos, dejan de aparecer como sugerencias. **Salir de la Network** te elimina de ella.

Las personas que encuentra aparecen como **Tiene una Machine** en tu lista de Personas. Comprueba las direcciones de tus mensajes y las que añadiste a una persona con **Editar**. Si alguien se registró con otra dirección, añádela a su ficha. En la página de alguien que ha encontrado, **Añadir como amigo** envía la misma solicitud que Conectar (**Añadir como familia** está en el menú ⋯).

Para alguien que no tiene una Machine, aparece **Invitar a The Machine**. Se abre el correo que recibirá en **¿Enviar este correo?**, el mismo que para cualquier tarea, y puedes cambiarlo si quieres. No se envía nada hasta que pulses **Enviar ahora**. Si cierras la ventana, la invitación queda pendiente como tarea. Si no tienes un buzón desde el que enviar correo, puedes **Copiar** o **Abrir en tu correo**.

También cuentan los números de teléfono: los de tus chats de WhatsApp con personas a las que escribiste o con las que te reuniste, y los que añadiste con **Editar**. Tu número de WhatsApp vinculado y los números de la sección Sobre ti hacen que puedan encontrarte. Cada uno tiene su propio interruptor en **Localizable por**. Un número solo permite encontrar a alguien si esa persona también te buscó o si sois amigos, así que nadie puede probar números para averiguar quién tiene una Machine.

## Organiza reuniones con otras Machines

Cuando alguien con una Machine te escribe «quedemos la semana que viene», tu Machine le pide a la suya los horarios libres y busca uno que os venga bien a los dos, dentro de vuestro horario laboral. Cada uno recibe una tarea, como «Quedar con Alex Example», con la hora debajo. Pulsa **Reservar**, **Otra hora** o **No hace falta**. La invitación solo se envía cuando los dos habéis pulsado Reservar.

Solo se comparte si estás libre u ocupado, con cifrado de extremo a extremo, durante un máximo de 14 días y en intervalos de 15 minutos. Los eventos privados cuentan como ocupados. Una Machine solo puede preguntar si os habéis enviado correos mutuamente. Configúralo en **Qué pueden preguntar otras Machines a la mía**: **Libre/ocupado para agendar** o **Desactivado**, además de la duración de las reuniones, el margen y tus horarios preferidos. Cada solicitud aparece en Actividad, en Calendario.

Una hora cuenta como libre solo si así lo indica tu calendario. Tu Machine no ofrece horarios si no hay ningún calendario conectado, si no ha podido leerlo durante un día o si son más de 30 días en el futuro. Los eventos de todo el día cuentan como ocupados si están marcados como Ocupado, y los eventos marcados como Libre nunca cuentan como ocupados. Un evento de todo el día que añade una tarea se marca como Libre, salvo que estés fuera o ya tengas esos días ocupados. En ese caso, indica «ocupado» antes de que lo añadas.

Si la otra persona no tiene una Machine o no responde, el borrador del correo incluye un enlace para que elija uno de tus horarios libres. Su elección aparece como una tarea con **Reservar**. No se reserva nada hasta que pulses el botón.

El enlace muestra solo los horarios libres según las mismas reglas, y no revela nada más sobre ti. Deja de funcionar cuando se reserva la reunión o al cabo de 14 días. En el correo aparece como «Elegir una hora». Al final de la página se lee «La Machine de Alex ha encontrado estos horarios. Consigue la tuya.», con tu nombre. Desactiva esta opción con **Pie en los enlaces de reserva**. Cada enlace y elección aparece en Actividad.

## Una Machine en tu propio ordenador

Para unirte a la Network desde una Machine que ejecutas por tu cuenta:

1. En el panel de tu Machine, abre **Ajustes** y pulsa **Unirse a la Network**.
2. En la página que se abre, inicia sesión (o crea una cuenta) y confirma. Tu Machine lo detecta automáticamente, sin necesidad de reiniciarla.

Si la Network deja de reconocer una Machine que ya habías emparejado, abre **Fleet** y pulsa **Emparejar de nuevo**. Inicia sesión y confirma en la página que se abre.

También puedes usar el método con código: pulsa **Emparejar una Machine autoalojada** en la página de tu cuenta en app.themachine.computer, ejecuta `assistant fleet-pair` con el código en tu ordenador y reinicia. El código se puede usar una sola vez y caduca a los 15 minutos.

Puedes tener hasta 5 Machines por cuenta. Puedes desconectar cada una desde allí.
