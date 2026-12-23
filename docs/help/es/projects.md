---
title: Proyectos
area: graph
summary: Lo que ocurre, detectado en tus mensajes o añadido a mano, en tableros con etapas como las de un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 15f12f6a021257ba
---
Tu Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen estar relacionados aparecen como «probablemente forma parte del proyecto». Si cambias el nombre de un proyecto por el de otro en su página, se fusionan. En cambio, **Editar** te avisa de que ese nombre ya está en uso. También puedes gestionarlos a mano, como las operaciones en un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre, elige un tablero y una etapa (o **+ Nuevo tablero**: ponle nombre, revisa las etapas que te sugiere The Machine, quita alguna o añade las tuyas. Al guardar, el proyecto se añade a la primera etapa), una organización (busca en tu Graph o **Añadir** una nueva), un valor, una fecha de cierre prevista, personas y notas. Primero aparecen los proyectos de tu Graph con un nombre parecido.

## Editar, ganar o perder un proyecto

- **Editar** en la página de un proyecto o **Editar** en su menú **⋯** del tablero (o pulsa E) permite cambiar todo lo anterior. **Guardar** se activa cuando haces algún cambio. Si el proyecto no está en ningún tablero, su página muestra **Ponerlo en un tablero**. Si aún no tienes tableros, se crea uno nuevo.
- **Ganado** o **Perdido**, indicando el motivo, para una operación: un proyecto con un valor o una fecha de cierre prevista, o en un tablero que tenga uno. Si lo ganas, pasa a la última etapa del tablero; si lo pierdes, pasa a Estancado o Rechazado. Para los demás proyectos, usa **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas. Un nuevo mensaje sobre el proyecto lo recupera.
- **Eliminar** lo borra definitivamente. Sus mensajes y personas se conservan.

## Descripción

Una o dos frases debajo del nombre del proyecto que explican de qué va y en qué punto está. Tu Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, por ejemplo, al llegar un mensaje nuevo, al cambiar de etapa o al ganar o perder el proyecto. Si aún no hay nada concreto que decir, no muestra ninguna descripción.

Cámbiala en **Descripción**, dentro de **Editar** en el proyecto. A partir de ahí, es tuya: aparece «Editada por ti» y tu Machine no la modifica. Si seleccionas **Mantenerla al día**, debajo de la descripción o en **Editar**, vuelves a dejarla en manos de tu Machine. Si la guardas vacía, no se muestra ninguna descripción.

En un proyecto de trabajo compartido, tu equipo solo ve la descripción si también se ha compartido todo lo que se ha usado para redactarla. Lo que edites tú solo lo ves tú.

## Cambiar de etapa un proyecto

Arrástralo a cualquier otra columna, incluso si está muy abajo en una lista larga. Si lo acercas al borde de un tablero con desplazamiento horizontal, el tablero se desplaza. En el móvil o con el teclado, usa **⋯** y **Mover a**. El cambio que hagas se mantiene hasta que un mensaje más reciente lo mueva.

**Etapas**, en la parte superior de un tablero, muestra solo las etapas que selecciones para ese tablero. **Borrar** vuelve a mostrarlas todas.

«4 sin respuesta en más de 10 días» debajo de una etapa: tócalo para mostrar solo esos proyectos en el tablero y en la lista. Tócalo otra vez para mostrarlos todos.

Cada tarjeta muestra el siguiente paso, el motivo del cambio y la fecha. En una esquina indica cuánto hace que contactaste por última vez, por ejemplo, «3 d» o «hoy». Si el nombre empieza igual que muchos otros, como «Venta: Acme» cuando Acme es la organización, se muestra como «Acme».

Cuando se reserva una llamada para este proyecto, su fecha sustituye al siguiente paso anterior. Después de la llamada, tu Machine revisa sus notas y los mensajes más recientes para determinar el siguiente paso. El paso anterior no se muestra mientras lo revisa. Si cambias de etapa el proyecto, se mantiene la etapa que has elegido, aunque la revisión todavía puede actualizar el siguiente paso.

El contador de mensajes sin respuesta empieza en el último mensaje que enviaste sobre el proyecto. Una respuesta más reciente lo pone a cero.

## Dividir un proyecto

Si un proyecto reúne más de un asunto, **Dividir…** en el menú **⋯** pide a tu Machine entre dos y cuatro proyectos nuevos. Para cada uno propone un nombre, una descripción breve y los hilos, las tareas y las personas que le corresponden. Todavía no cambia nada: puedes cambiarles el nombre, mover elementos de una parte a otra, dejarlos en el proyecto o quitarlos y, después, confirmar.

Los proyectos nuevos se crean en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. Después, la página indica en qué se ha dividido el proyecto y muestra **Deshacer**, que lo devuelve todo a su estado anterior.

## Un proyecto por cada trabajo

Un proyecto corresponde a un trabajo con las mismas personas o un mismo objetivo, como una operación con su socio y cliente, o un único interlocutor. Un mismo tipo de mensaje enviado a muchas personas distintas, como invitaciones, propuestas o candidaturas, no constituye un solo proyecto: cada persona que responde tiene su propio proyecto, y los mensajes sin respuesta no se incluyen en ningún proyecto.

Tu Machine no añade una conversación nueva a un proyecto que ya reúne a varios contactos distintos que no tienen a nadie en común. Además, cuando una revisión asigna un proyecto nuevo a un hilo de correo o Slack que ya está incluido en un proyecto de un tablero, el hilo se queda en ese proyecto: una conversación, una tarjeta. Siempre prevalecen las decisiones que tomes tú.

Si dos proyectos de un tablero parecen ser el mismo, elige **Fusionar** o **Mantener ambos**. Al fusionarlos, se reúnen sus mensajes, personas, tareas y cambios de etapa. Se mantiene la etapa que hayas elegido y el siguiente paso más reciente. **Deshacer** restaura los dos proyectos.

Si un proyecto ya mezcla muchos contactos distintos, su página lo indica, por ejemplo: «Mezcla 40 contactos distintos, 35 no han respondido nunca». **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo a su propio proyecto si ya tiene uno y quitar los mensajes sin respuesta. No se elimina nada y **Deshacer** lo restaura. **Mantener como uno solo** lo deja tal como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un solo proyecto. Tu Machine la asigna cuando su hilo o las personas a las que se refiere están en un único proyecto abierto. El nombre del proyecto aparece debajo del título de la tarea. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), permite cambiar el proyecto o quitar la tarea de él. Tu elección se mantiene.

La página de un proyecto muestra sus tareas en **Tareas**, primero las que siguen abiertas. El tablero indica cuántas están abiertas. En **Documentos** aparecen los documentos enlazados en sus mensajes o que llevan el nombre del proyecto ([Documentos](docs.md#on-people-and-projects)). Vincular una tarea a un proyecto compartido no comparte nada más: tu equipo sigue viendo solo lo que procede de mensajes compartidos.

Una vez por semana, tu Machine busca proyectos sin actividad: no hay nada nuevo desde hace 10 días o más, ninguna tarea abierta ni ninguna promesa pendiente. Para un máximo de tres proyectos, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», vinculada al mensaje del que lo ha sacado. Si no encuentra un paso claro, no añade ninguna tarea. Si descartas una sugerencia, ese proyecto no vuelve a aparecer durante cuatro semanas.

Si el paso es algo que te han pedido por escrito, como un plan o unas respuestas, la tarea aparece como **Preparada**. No se envía nada hasta que lo apruebes. Cualquier otra cosa, como una decisión o algo que tengas que hacer en persona, queda en tus manos.

## Organización de un proyecto

Cada proyecto puede estar vinculado a una organización. La página, la lista y el tablero la muestran con un enlace.

Si nadie ha elegido una organización, tu Machine la asigna a partir de las personas del proyecto y sus mensajes, sin contar a tus compañeros. Solo lo hace si está claro cuál es la otra organización implicada: las direcciones de correo personales, como Gmail, no cuentan, y los proyectos con varias empresas se quedan sin organización. En ese caso, el formulario del proyecto indica «A partir de las personas».

También espera a que hayas escrito a alguien de esa organización o te hayas reunido con esa persona, para que un correo de alguien desconocido nunca asigne su organización a un proyecto.

Después, una revisión comprueba si la organización encaja con el proyecto. Si solo es el lugar donde trabaja alguien del proyecto, como la empresa de un amigo que participa en un concierto, se quita.

Lo que elijas en **Editar** siempre se mantiene, incluso si quitas la organización. **Misma organización que…** asigna la organización a los proyectos que correspondan, y **Separar** los vuelve a dejar sin ella.

## Tableros

Proyectos del mismo tipo organizados por etapas, como las de un pipeline de evaluación. En el menú **⋯** de un tablero: **Editar tablero** (nombre, etapas y proyectos que incluye), **Abrir en este tablero** y **Nuevo tablero**.

Las revisiones siguen añadiendo los proyectos que encajan y los asignan a una etapa. Si no está claro, el tablero muestra «2 proyectos podrían encajar aquí»: elige **Añadir** o **Omitir**. Marca algunos o elige **Seleccionar todo** para gestionarlos a la vez. Si cambias de opinión, puedes usar **Deshacer** justo después. Al añadir un proyecto que agrupa a varias personas con las que trabajas, se crea un proyecto por cada una.

Un tablero nuevo, o uno sugerido que guardes, revisa todo tu historial una vez. Crea un proyecto por cada organización que encaje y lo asigna a una etapa. Mientras trabaja, el encabezado muestra «Revisando tu historial…». Cuando termina, indica cuántos proyectos ha añadido y cuántos esperan que los revises. En un tablero solo para ti, lo que encuentre solo se muestra para ti.

**Seguimientos…** en el menú **⋯** de un tablero hace seguimientos automáticamente cuando alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** en cualquier proyecto, esté o no en un tablero, indica en palabras sencillas qué significa terminarlo y qué prueba lo demuestra: **Una página publicada** (The Machine abre el enlace del mensaje de la otra persona y comprueba que enlaza contigo) o **Su mensaje**. Las revisiones sugieren una opción para los perfiles de socios.

Una revisión solo mueve un proyecto a la última etapa cuando encuentra esa prueba, que aparece enlazada en su página. Si el proyecto no está en ningún tablero, lo marca como hecho. Puedes usar **Deshacer** en su menú **⋯**, en Cambios recientes.

Si más adelante cambias **Hecho cuando** y la prueba de un proyecto completado ya no encaja, el proyecto se vuelve a abrir y su tarea se adapta al nuevo criterio. También puedes marcarlo manualmente como **Hecho** o **Ganado**. La página muestra además qué lo está frenando, como no haber recibido respuesta en más de 10 días o tener una promesa vencida, y añade una tarea si aún no tiene ninguna. La revisión se hace todos los días laborables, aunque no hayan llegado mensajes nuevos. No se envía nada sin ti.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos por etapa y muestra cuánto se espera cerrar cada mes según sus fechas de cierre. Los proyectos ganados, perdidos o estancados no cuentan como abiertos. Lo que hayas ganado este mes se muestra aparte.

Los valores se muestran en euros, salvo que hayas configurado otra moneda en tu Machine. Si filtras por **Propietario**, solo se cuentan tus proyectos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos. Primero se muestran los que tienen más proyectos tuyos. El encabezado indica de quién es el tablero y con quién se comparte: con todo el equipo («Tablero de Ada, compartido con el equipo») o solo con los compañeros que haya elegido («Ada ha compartido este tablero contigo»).

Cada proyecto muestra el último cambio y su fecha: la línea compartida más reciente con el equipo o, si es posterior, su último cambio de etapa. En un tablero con proyectos de más de un compañero, la línea termina con el nombre de la persona a la que corresponde («de Ada»).

El tablero de un compañero puede mostrar menos proyectos de los que ve esa persona: un proyecto que haya mantenido en privado o que incluya una conversación personal nunca sale de su Machine. Los proyectos compartidos tampoco incluyen a las personas que tenga marcadas como personales. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos siguen siendo solo tuyos. Esos proyectos tienen un candado.

**Míos**, **Me toca** y **Todo** determinan qué muestra un tablero compartido y la lista de proyectos de **Equipo**. Míos muestra los proyectos en los que participas: los que tienen un hilo tuyo, los que tienes asignados o aquellos a los que corresponde una tarea tuya. Me toca muestra los que dependen de ti: los que tienen una tarea abierta para ti o un hilo cuyo mensaje más reciente te han enviado a ti.

Cada proyecto aparece tal como está en el tablero de su propietario y en el mismo orden: su organización, cuánto hace que se compartió la línea más reciente, el siguiente paso y «Sin respuesta en N días». No se muestra el siguiente paso ni el motivo si proceden de un mensaje que sigue siendo privado para esa persona. El resto de una etapa se oculta tras **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, si un proyecto lleva el nombre del tablero, no se muestra el nombre del tablero («Anuncios: Acme» aparece como «Acme» en Anuncios).
