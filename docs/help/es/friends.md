---
title: Amigos y la Network
area: fleet
summary: Añade amigos por nombre de usuario, encuentra a gente que conoces que tenga una Machine y empareja una Machine en tu propio ordenador.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 8690138bf0dcdb78
---
## Amigos

Añade a alguien con su nombre de usuario exacto, en la pestaña **Fleet**, dentro de Amigos. Tus amigos pueden preguntar quién conoce a alguien, obtener contexto sobre reuniones y presentaciones de confianza, y ver cuándo estás ocupado (solo los horarios ocupados, nunca el motivo). Los días que el calendario no indica aparecen como desconocidos, nunca como libres. Puedes eliminar o bloquear a un amigo cuando quieras.

## Encuentra a gente que conoces

En **Fleet**, dentro de **Network**:

- «Comprobar qué contactos tienen una Machine» sugiere a gente que conoces.
- «Permitir que me encuentren quienes tienen mi correo» permite que te encuentren.

Las dos opciones están activadas de forma predeterminada y desactivadas en el nivel de seguridad Cuidadoso. Puedes desactivar cualquiera cuando quieras. Tu elección se mantiene. La gente puede encontrarte con el correo con el que inicias sesión (siempre activado) y con las direcciones que tienes conectadas, cada una con su propio interruptor en **Localizable por**, excepto las compartidas, como info@, que permanecen desactivadas hasta que las actives.

La gente que conoces aparece enseguida como una tarea cuando activas esta opción, y también cuando se une más adelante. Cada persona incluye **Amigo** y **Familia** (**Conectar** para un compañero de trabajo), **Ahora no** y **No sugerir nunca** en el menú ⋯. Cuando ya sois amigos, deja de aparecer como sugerencia. **Salir de la Network** te elimina de ella.

Las personas que encuentra aparecen como **Tiene una Machine** en tu lista de Personas. Comprueba las direcciones de tus mensajes y las que has añadido a una persona con **Editar**. Si alguien se registró con otra dirección, añádela a su ficha. En la página de alguien que ha encontrado, **Añadir como amigo** envía la misma solicitud que Conectar (**Añadir como familia** está en el menú ⋯).

Para quien no tenga una Machine, aparece **Invitar a The Machine**. Se abre el correo que recibirá, en **¿Enviar este correo?**, el mismo que se usa para cualquier tarea, y puedes cambiarlo si quieres. No se envía nada hasta que pulses **Enviar ahora**. Si cierras la ventana, la invitación queda pendiente como tarea. Si no tienes un buzón desde el que enviar: **Copiar** o **Abrir en tu correo**.

También cuentan los números de teléfono: los números de tus chats de WhatsApp con personas a las que has escrito o con las que te has reunido, y los que has añadido con **Editar**. Tu número de WhatsApp vinculado y los números de la sección Sobre ti permiten que te encuentren, cada uno con su propio interruptor en **Localizable por**. Un número solo permite encontrar a alguien si esa persona también te ha buscado o si sois amigos. Así, nadie puede probar números para ver quién tiene una Machine.

## Cómo programar reuniones con otras Machines

Cuando alguien que tiene una Machine escribe «quedemos la semana que viene», tu Machine le pregunta a la suya por los horarios libres y encuentra uno que os venga bien a los dos, dentro de tu horario laboral. Cada uno recibe una tarea, como «Quedar con Alex Example», con la hora debajo. Pulsa **Reservar**, **Otra hora** o **No hace falta**. La invitación solo se envía cuando los dos habéis pulsado Reservar.

Solo se comparte si estás libre u ocupado, con cifrado de extremo a extremo, durante un máximo de 14 días y con intervalos de 15 minutos. Los eventos privados cuentan como ocupados. Una Machine solo puede preguntar si os habéis enviado correos mutuamente. Configúralo en **Qué pueden preguntar otras Machines a la mía**: **Libre/ocupado para agendar** o **Desactivado**, junto con la duración de la reunión, el margen entre reuniones y los horarios que prefieres. Cada solicitud aparece en Actividad, dentro de Calendario.

Una hora solo cuenta como libre si tu calendario así lo indica. Tu Machine no ofrece horarios si no hay ningún calendario conectado, si no ha podido leerlo durante un día o si son con más de 30 días de antelación. Los eventos de todo el día cuentan como ocupados si están marcados como Ocupado, y los marcados como Libre nunca cuentan. Un evento de todo el día que añade una tarea se marca como Libre, a menos que estés de viaje o hayas reservado esos días. En ese caso, se indica «ocupado» antes de que lo añadas.

Si la otra persona no tiene una Machine o no responde, el borrador del correo incluye un enlace para que elija uno de tus horarios libres. Su elección aparece como una tarea con **Reservar**. No se reserva nada hasta que pulses el botón.

El enlace solo muestra los horarios libres, según las mismas reglas, y no revela nada más sobre ti. Caduca cuando se reserva la reunión o al cabo de 14 días. En el correo aparece como «Elegir una hora». En la parte inferior, la página dice «La Machine de Alex ha encontrado estos horarios. Consigue la tuya.», con tu nombre. Desactiva esta opción con **Pie en los enlaces de reserva**. Cada enlace y cada elección aparecen en Actividad.

## Una Machine en tu propio ordenador

Para unirte a la Network desde una Machine que ejecutas por tu cuenta:

1. En el panel de control de tu Machine, abre **Ajustes** y pulsa **Unirse a la Network**.
2. En la página que se abre, inicia sesión (o crea una cuenta) y confirma. Tu Machine lo detecta automáticamente, sin reiniciarse.

Si la Network deja de reconocer una Machine que ya habías emparejado, abre **Fleet** y pulsa **Emparejar de nuevo**. Inicia sesión y confirma en la página que se abre.

También puedes hacerlo con código: pulsa **Emparejar una Machine autoalojada** en la página de tu cuenta, en app.themachine.computer, luego ejecuta `assistant fleet-pair` con el código en tu ordenador y reinicia. El código solo funciona una vez y caduca a los 15 minutos.

Puedes tener hasta 5 Machines por cuenta. Puedes desconectar cada una desde ahí.
