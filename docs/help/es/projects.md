---
title: Proyectos
area: graph
summary: Lo que está pasando, encontrado en tus mensajes o añadido a mano, en tableros con etapas como las oportunidades de un CRM.
code: machine/graph/core.py, crm.py, dashboard.html
order: 4
translated: 7f7b295697e98605
---
Tu Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen estar relacionados aparecen como «probablemente relacionado». Si cambias el nombre de un proyecto por el de otro desde su página, los dos se unen; en cambio, **Editar** indica que ese nombre ya está en uso. También puedes gestionarlos a mano, como las oportunidades de un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre y elige un tablero y una etapa. También puedes elegir **+ Nuevo tablero**: ponle nombre, revisa las etapas que sugiere The Machine, quita alguna o añade las tuyas. Al guardar, el proyecto pasa a la primera etapa. Añade una organización (busca en tu Graph o selecciona **Añadir** para crear una), un valor, una fecha prevista de cierre, personas y notas. Primero aparecen los proyectos que ya tienes en tu Graph con un nombre parecido.

## Editar, ganar o perder un proyecto

- **Editar** en la página del proyecto, o **Editar** en el menú **⋯** del tablero (o pulsa E), permite cambiar todo lo anterior. **Guardar** se activa cuando haces algún cambio. Si un proyecto no está en ningún tablero, en su página aparece **Ponerlo en un tablero**. Si aún no tienes tableros, puedes crear uno.
- Para una oportunidad, elige **Ganado** o **Perdido** e indica el motivo. Esto se aplica a proyectos con un valor o una fecha prevista de cierre, o que estén en un tablero que tenga alguno. Si lo ganas, pasa a la última etapa del tablero. Si lo pierdes, pasa a «Estancado» o «Rechazado». Los demás proyectos terminan con **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas. Si llega un mensaje nuevo sobre el proyecto, vuelve a aparecer.
- **Eliminar** lo borra definitivamente. Sus mensajes y personas se conservan.

## Descripción

Una o dos frases debajo del nombre del proyecto que explican de qué se trata y en qué estado está. Tu Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, por ejemplo, cuando llega un mensaje, cambia de etapa o se gana o se pierde. Si aún no hay nada concreto que decir, no muestra ninguna descripción.

Puedes cambiarla en **Descripción**, dentro de **Editar** en el proyecto. A partir de ahí, es tuya: aparece «Editada por ti» y tu Machine no la modifica. Selecciona **Mantenerla al día**, debajo de la descripción o en **Editar**, para volver a dejarla en sus manos. Si la guardas vacía, no se muestra ninguna descripción.

En un proyecto de trabajo compartido, tu equipo solo ve la descripción si también se ha compartido todo aquello en lo que se basa. Las ediciones que hagas tú solo las ves tú.

## Mover un proyecto

Arrástralo a cualquier columna de otra etapa, incluso si está muy abajo en una columna larga. Si lo acercas al borde de un tablero que se desplaza horizontalmente, el tablero se moverá. En el móvil o con el teclado, usa **⋯** y **Mover a**. La etapa que elijas se mantiene hasta que un mensaje más reciente haga que cambie.

**Etapas**, en la parte superior de un tablero, permite mostrar solo las etapas que elijas para ese tablero. Selecciona **Borrar** para volver a mostrarlas todas.

Debajo de una etapa puede aparecer «4 sin respuesta en más de 10 días». Tócalo para mostrar solo esos proyectos en el tablero y en la lista. Tócalo de nuevo para volver a mostrarlos todos.

Cada tarjeta muestra el siguiente paso, el motivo del cambio de etapa y su fecha. En una esquina indica cuánto tiempo ha pasado desde el último contacto, por ejemplo, «3d» o «hoy». Si muchos proyectos empiezan con el mismo nombre, como «Venta: Acme», con Acme como organización, se muestran como «Acme».

Cuando se reserva una llamada para este proyecto, su fecha sustituye al siguiente paso anterior. Después de la llamada, tu Machine revisa las notas y los mensajes más recientes para encontrar el siguiente paso. El paso anterior no se muestra mientras lo comprueba. Si cambias el proyecto de etapa manualmente, se mantiene la etapa que elegiste, aunque la comprobación aún puede actualizar el siguiente paso.

El recuento de mensajes sin respuesta empieza con el último mensaje que enviaste sobre el proyecto. Si recibes una respuesta más reciente, el recuento se reinicia.

## Dividir un proyecto

Si un proyecto incluye más de una cosa, **Dividir…** en el menú **⋯** le pide a tu Machine que cree entre dos y cuatro proyectos nuevos. Cada uno tendrá un nombre, una frase que lo describa y una lista de los hilos, las tareas y las personas que le corresponden. Todavía no se hace ningún cambio: puedes cambiar los nombres, mover elementos a otra parte, dejarlos en el proyecto o quitarlos y, después, confirmar.

Los proyectos nuevos se crean en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. Después, la página indica en qué proyectos se dividió e incluye **Deshacer**, que lo devuelve todo a su estado anterior.

## Un proyecto por cada trabajo

Un proyecto representa un trabajo con las mismas personas o un mismo objetivo, como una oportunidad con su socio y cliente, o una fiesta. Los mensajes del mismo tipo dirigidos a varias personas distintas, como invitaciones, propuestas o candidaturas, no forman un solo proyecto: cada persona que responde tiene su propio proyecto, y los mensajes sin respuesta no se incluyen en ninguno.

Tu Machine no añade una conversación nueva a un proyecto que ya incluya varios de esos contactos independientes con los que no comparte a nadie. Además, cuando una comprobación asigna un proyecto nuevo a un hilo de correo o de Slack que ya está en un proyecto del tablero, el hilo se queda ahí: una conversación, una tarjeta. Las decisiones que tomes tú siempre se respetan.

Si dos proyectos de un tablero parecen ser el mismo, elige **Fusionar** o **Mantener ambos**. Al fusionarlos, se combinan sus mensajes, personas, tareas y cambios de etapa. Se mantiene la etapa que hayas elegido y el siguiente paso más reciente. **Deshacer** restaura los dos proyectos.

Si un proyecto ya mezcla muchos contactos distintos, en su página se indica, por ejemplo, «Mezcla 40 contactos distintos, 35 nunca respondieron». **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo al proyecto propio de esa persona si ya tiene uno y quitar los mensajes sin respuesta. No se borra nada, y **Deshacer** lo restaura. **Mantener como uno solo** lo deja como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un solo proyecto. Tu Machine la asigna cuando su hilo o las personas relacionadas forman parte de un único proyecto abierto. El nombre del proyecto aparece debajo del título de la tarea. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), permite cambiarlo o quitarlo. Tu elección se mantiene.

La página del proyecto muestra sus tareas en **Tareas**, primero las que siguen abiertas. En el tablero aparece el número de tareas abiertas. Sus **Documentos** son los documentos enlazados en sus mensajes o que llevan su nombre ([Documentos](docs.md#on-people-and-projects)). Vincular una tarea a un proyecto compartido no comparte nada más: tu equipo sigue viendo solo lo que procede de mensajes compartidos.

Una vez a la semana, tu Machine busca proyectos que llevan tiempo sin actividad: no hay nada nuevo desde hace 10 días o más, ni tareas abiertas ni nada prometido. Para un máximo de tres proyectos, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», vinculada al mensaje del que lo ha sacado. Si no encuentra un paso claro, no añade ninguno. Si descartas una sugerencia, no volverá a proponerla para ese proyecto durante cuatro semanas.

Si el paso consiste en algo que te han pedido por escrito, como un plan o unas respuestas, aparece como **Preparada**. No se envía nada hasta que lo apruebes. Cualquier otra cosa, como tomar una decisión o hacer algo en persona, queda en tus manos.

## Organización de un proyecto

Cada proyecto puede estar vinculado a una organización. La organización aparece con un enlace en la página del proyecto, en la lista y en el tablero.

Si nadie ha elegido una, tu Machine la asigna a partir de las personas del proyecto y sus mensajes, sin incluir a tus compañeros. Solo lo hace cuando está claro cuál es la otra parte: los correos personales, como Gmail, nunca cuentan, y los proyectos con varias empresas no se vinculan a ninguna. El formulario del proyecto indica «De las personas del proyecto».

También espera hasta que hayas escrito a alguien de esa organización o te hayas reunido con esa persona, para que el correo de un desconocido nunca asigne su organización a un proyecto.

Después, una revisión contrasta la organización con el tema del proyecto y la quita si solo es el lugar donde trabaja alguien del proyecto, como la empresa de un amigo en un concierto.

Lo que elijas en **Editar** siempre se mantiene, incluso si quitas la organización. **Misma organización que…** agrupa los proyectos de una organización, y **Separar** los vuelve a dividir.

## Tableros

Reúne proyectos del mismo tipo y sus etapas, como un pipeline de evaluación. El menú **⋯** de un tablero incluye **Editar tablero** (nombre, etapas y proyectos que incluye), **Abrir en este tablero** y **Nuevo tablero**.

Las comprobaciones siguen añadiendo proyectos que encajan y los colocan en una etapa. Si no están seguras, el tablero muestra «2 proyectos podrían ir aquí»: selecciona **Añadir** o **Omitir**. Marca algunos o selecciona **Seleccionar todo** para hacerlo de una vez. Si cambias de opinión, puedes usar **Deshacer** justo después. Si un proyecto agrupa a varias contrapartes, al añadirlo se crea un proyecto por cada una.

Al crear un tablero, o al guardar uno sugerido, se revisa todo tu historial una vez. Se crea un proyecto por cada organización que encaje y se coloca en una etapa. Mientras se procesa, el encabezado muestra «Revisando tu historial…» y, cuando termina, indica cuántos proyectos se han añadido y cuántos esperan a que los revises. En un tablero Solo para ti, los resultados solo se muestran a ti.

**Seguimientos…**, en el menú **⋯** de un tablero, envía seguimientos automáticamente si alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** de cualquier proyecto, esté o no en un tablero, permite describir en palabras sencillas qué lo da por terminado y qué prueba se necesita: **Una página publicada** (The Machine abre el enlace del mensaje y comprueba que te menciona) o **Su mensaje**. Las comprobaciones sugieren una opción para los perfiles de socios.

Una comprobación solo mueve un proyecto a la última etapa si encuentra esa prueba, que queda enlazada en su página. Si el proyecto no está en ningún tablero, lo marca como hecho. Puedes usar **Deshacer** en el menú **⋯** del proyecto, en Cambios recientes.

Si más adelante cambias **Hecho cuando** y la prueba ya no coincide con un proyecto terminado, este vuelve a abrirse y su tarea se actualiza para ajustarse al nuevo requisito. También puedes marcarlo manualmente como **Hecho** o **Ganado**. La página indica además qué lo está retrasando, como no tener respuesta en más de 10 días o una promesa vencida, y añade una tarea para solucionarlo si no hay ninguna. La comprobación se realiza cada día laborable, aunque no haya llegado ningún mensaje nuevo. No se envía nada sin tu aprobación.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos en cada etapa y muestra el importe que se espera cerrar cada mes según sus fechas de cierre. Los proyectos ganados, perdidos o estancados no se consideran abiertos. El valor de los que hayas ganado este mes se muestra por separado.

Los valores se indican en euros, salvo que hayas configurado otra moneda en tu Machine. Si seleccionas **Propietario** en Filtro, solo se cuentan los tuyos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos. Los que tienen más proyectos tuyos se muestran primero. El encabezado indica de quién es el tablero y con quién se comparte: con todo el equipo («Tablero de Ada, compartido con el equipo») o solo con los compañeros que ha elegido («Ada ha compartido este tablero contigo»).

Cada proyecto muestra lo último que ha ocurrido, con la fecha: la línea más reciente que se ha compartido con el equipo o, si es posterior, su último cambio de etapa. Si el tablero tiene proyectos de varios compañeros, la línea indica al final quién es su responsable («de Ada»).

Es posible que el tablero de un compañero tenga menos proyectos de los que ve esa persona. Los proyectos que haya mantenido privados o que incluyan una conversación personal nunca salen de su Machine. Las personas que son personales para ese compañero no aparecen en los proyectos que se comparten. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos solo ves tú. Estos proyectos tienen un candado.

**Míos**, **Me toca** y **Todo** permiten elegir qué muestra un tablero compartido y qué proyectos aparecen en la lista del equipo. «Míos» muestra los proyectos en los que participas: porque hay un hilo relacionado, eres su propietario o tienes una tarea sobre ellos. «Me toca» muestra los que dependen de ti: porque tienen una tarea abierta para ti o porque el mensaje más reciente de un hilo iba dirigido a ti.

Cada proyecto aparece igual que en el tablero de su propietario y en el mismo orden: organización, tiempo transcurrido desde su última actividad compartida, siguiente paso y «Sin respuesta en N días». No se muestra el siguiente paso ni el motivo si procede de un mensaje que solo ve esa persona. El resto de una etapa se recoge en **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, si un proyecto tiene el mismo nombre que el tablero, el nombre del tablero no se muestra («Anuncios: Acme» aparece como «Acme» en Anuncios).
