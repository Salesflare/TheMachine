---
title: Amigos y la Network
area: fleet
summary: Añade amigos por nombre de usuario, encuentra a gente que conoces y que tiene una Machine, y empareja una Machine en tu propio ordenador.
covers: friends
code: friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 4f82081fc7f80489
---
## Amigos

Añade a alguien con su nombre de usuario exacto, en la pestaña **Fleet**, dentro de Amigos. Tus amigos pueden preguntar quién conoce a alguien, obtener contexto sobre reuniones y presentaciones, y ver cuándo estás ocupada (solo los horarios, nunca el contenido). Los días que el calendario no informa aparecen como desconocidos, nunca como libres. Puedes eliminar o bloquear a un amigo cuando quieras.

## Encuentra a gente que conoces

En **Fleet**, dentro de **Network**:

- «Comprueba cuáles de mis contactos tienen una Machine» sugiere a gente que conoces.
- «Permite que me encuentren las personas que tienen mi correo» permite que te encuentren.

Las dos opciones están activadas de forma predeterminada y desactivadas en el nivel de seguridad Cuidadoso. Puedes desactivar cualquiera cuando quieras y la elección se mantiene. Pueden encontrarte por el correo de inicio de sesión (siempre activado) y por tus direcciones conectadas, cada una con su propio interruptor en **Localizable por**, salvo las direcciones compartidas, como info@, que permanecen desactivadas hasta que las actives.

La gente que conoces aparece enseguida como una tarea cuando activas esta opción, y también cuando se une más adelante. Para cada persona tienes **Amigo** y **Familia** (**Conectar** para un compañero de trabajo), **Ahora no** y **No sugerir nunca** en el menú ⋯. Cuando ya sois amigos, dejan de aparecer como sugerencias. **Salir de la Network** te elimina de ella.

Las personas que encuentra aparecen con **Tiene una Machine** en tu lista de Personas. Comprueba las direcciones de tus mensajes y las que añadiste a una persona con **Editar**. Si alguien se registró con otra dirección, añádela a su ficha. En la página de alguien que haya encontrado, **Añadir como amigo** envía la misma solicitud que Conectar (**Añadir como familia** está en el menú ⋯).

Si alguien no tiene una Machine, aparece **Invitar a The Machine**. Se abre el correo que recibirá en **¿Enviar este correo?**, el mismo que para cualquier tarea, y puedes cambiarlo si quieres. No se envía nada hasta que pulses **Enviar ahora**. Si cierras la ventana, la invitación queda pendiente como tarea. Si no tienes un buzón desde el que enviar: **Copiar** o **Abrir en tu correo**.

También se usan los números de teléfono: los números de tus chats de WhatsApp con personas a las que escribiste o con las que te reuniste, y los que añadiste con **Editar**. Tu número de WhatsApp vinculado y los números de la sección Sobre ti permiten que te encuentren, cada uno con su propio interruptor en **Localizable por**. Un número solo permite encontrar a alguien si esa persona también te buscó o si sois amigos, así nadie puede probar números para ver quién tiene una Machine.

## Cómo programar con otras Machines

Cuando alguien con una Machine escribe «quedemos la semana que viene», tu Machine pregunta a la suya por los horarios libres y encuentra uno que os vaya bien a ambos, dentro de tu horario laboral. Cada uno recibe una tarea, como «Quedar con Alex Ejemplo», con la hora debajo. Pulsa **Reservar**, **Otra hora** o **No hace falta**. La invitación solo se envía cuando ambos habéis pulsado Reservar.

Solo se comparte si estás libre u ocupada, cifrado de extremo a extremo, durante un máximo de 14 días y con una precisión de 15 minutos. Los eventos privados cuentan como ocupados. Una Machine solo puede preguntar cuando os habéis enviado correos mutuamente. Configúralo en **Qué pueden preguntar otras Machines a la mía**: **Libre/ocupado para agendar** o **Desactivado**, junto con la duración de las reuniones, el margen y los horarios que prefieres. Cada solicitud aparece en Actividad, dentro de Calendario.

Una hora solo cuenta como libre si así lo indica tu calendario. Tu Machine no ofrece horarios si no hay ningún calendario conectado, si no se pudo leer durante un día o si son para más de 30 días después. Los eventos de todo el día cuentan como ocupados si están marcados como Ocupado, y los eventos marcados como Libre nunca cuentan como ocupados. Un evento de todo el día que añade una tarea aparece como Libre, salvo que estés fuera o ya tengas esos días ocupados: en ese caso, antes de añadirlo, indica que estás «ocupada».

Si la otra persona no tiene una Machine o no responde, el borrador del correo incluye un enlace para que elija uno de tus horarios libres. La elección aparece como una tarea con **Reservar**. No se reserva nada hasta que pulses el botón.

El enlace solo muestra los horarios libres, según las mismas reglas, y no revela nada más sobre ti. Deja de funcionar cuando se reserva la reunión o al cabo de 14 días. En el correo aparece como «Elegir una hora». Al final, la página dice «La Machine de Alex ha encontrado estos horarios. Consigue la tuya», con tu nombre. Puedes desactivar esta opción con **Pie en los enlaces de reserva**. Cada enlace y cada elección aparecen en Actividad.

## Una Machine en tu propio ordenador

Para unirte a la Network desde una Machine que ejecutas por tu cuenta:

1. En el panel de control de tu Machine, abre **Ajustes** y pulsa **Unirse a la Network**.
2. En la página que se abre, inicia sesión (o crea una cuenta) y confirma. Tu Machine la detecta automáticamente, sin reiniciarse.

Si la Network deja de reconocer una Machine que ya habías emparejado, abre **Fleet** y pulsa **Emparejar de nuevo**. Inicia sesión y confirma en la página que se abre.

También puedes seguir usando el método del código: pulsa **Emparejar una Machine autoalojada** en la página de tu cuenta, en app.themachine.computer. Después, ejecuta `assistant fleet-pair` con el código en tu ordenador y reinicia. El código solo funciona una vez y durante 15 minutos.

Puedes tener hasta 5 Machines por cuenta. Puedes desconectar cada una desde allí.
