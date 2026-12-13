---
title: Proyectos
area: graph
summary: Lo que ocurre, detectado en tus mensajes o añadido a mano, organizado en tableros con etapas como las de un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 8a8e10b9688ac34c
---
Tu Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen relacionados aparecen como «probablemente forman parte del proyecto». Si cambias el nombre de un proyecto por el de otro en su página, se unen; en cambio, **Editar** indica que ese nombre ya está en uso. También puedes crearlos a mano, como los negocios de un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre y elige un tablero y una etapa (o **+ Nuevo tablero**: ponle un nombre, revisa las etapas que te sugiere The Machine, quita alguna o añade las tuyas. Al guardar, el proyecto se coloca en la primera etapa), una organización (busca en Graph o **Añadir** una nueva), un valor, una fecha de cierre prevista, personas y notas. Primero aparecen los proyectos de Graph que ya tienen un nombre parecido.

## Editar, ganar o perder un proyecto

- **Editar** en la página de un proyecto, o **Editar** en su menú **⋯** del tablero (o pulsa E), permite cambiar todo lo anterior. **Guardar** se activa cuando haces algún cambio. Si el proyecto no está en ningún tablero, su página muestra **Ponerlo en un tablero**; si aún no hay tableros, se crea uno nuevo.
- **Ganado** o **Perdido**, con el motivo, para un negocio: se aplica a un proyecto con un valor o una fecha de cierre prevista, o que esté en un tablero que tenga alguno. Ganado lo mueve a la última etapa del tablero; Perdido, a Estancado o Rechazado. Los demás proyectos terminan con **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas; si llega un mensaje nuevo sobre el proyecto, vuelve a aparecer.
- **Eliminar** lo borra definitivamente; sus mensajes y personas se conservan.

## Descripción

Una o dos frases bajo el nombre del proyecto que explican de qué trata y en qué estado está. Tu Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, por ejemplo, si llega un mensaje, cambia de etapa o se gana o se pierde. Si aún no hay nada concreto que decir, no muestra ninguna descripción.

Puedes cambiarla en **Descripción**, dentro de **Editar** en el proyecto. A partir de ahí, es tuya: aparece «Editada por ti» y tu Machine no la modifica. **Mantenerla al día**, debajo de la descripción o en **Editar**, deja que tu Machine vuelva a actualizarla. Si la guardas vacía, no se muestra ninguna descripción.

En un proyecto de trabajo compartido, tu equipo solo ve la descripción si también se ha compartido todo lo que se usó para redactarla. Lo que edites tú seguirá siendo privado.

## Mover un proyecto

Arrástralo a cualquier otra columna de etapa, incluso muy abajo en una columna larga. Si lo acercas al borde de un tablero con desplazamiento horizontal, el tablero se desplaza. En el móvil o con el teclado, usa **⋯** y **Mover a**. El proyecto se queda donde lo muevas hasta que un mensaje más reciente lo cambie de sitio.

**Etapas**, en la parte superior de un tablero, muestra solo las etapas que elijas para ese tablero. **Borrar** vuelve a mostrarlas todas.

«4 sin respuesta desde hace más de 10 días» debajo de una etapa: tócalo para mostrar solo esos proyectos, tanto en el tablero como en la lista. Tócalo de nuevo para mostrarlos todos.

Cada tarjeta muestra el siguiente paso, el motivo del cambio y su fecha, y en una esquina, cuánto hace del último contacto, por ejemplo, «3d» o «hoy». Si el nombre empieza igual que muchos otros, como «Venta: Acme» con Acme como organización, se muestra como «Acme».

## Dividir un proyecto

Si un proyecto incluye más de un asunto, **Dividir…** en su menú **⋯** pide a tu Machine que proponga entre dos y cuatro proyectos nuevos. Cada uno incluye un nombre, una descripción breve y los hilos, tareas y personas que le corresponden. Todavía no cambia nada: puedes cambiar los nombres, mover elementos a otra parte, dejarlos en el proyecto o quitarlos, y después confirmar.

Los proyectos nuevos se crean en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. La página indica entonces en qué proyectos se dividió, con **Deshacer** para restaurarlo todo.

## Un proyecto por cada trabajo

Un proyecto es un trabajo con las mismas personas o un mismo objetivo, como un negocio con su socio y cliente, o un evento. Un mismo tipo de mensaje dirigido a varias personas distintas, como invitaciones, propuestas o candidaturas, no es un solo proyecto: cada persona que responda tendrá el suyo, y los mensajes que nadie conteste no se incluyen en ningún proyecto.

Tu Machine evita añadir una conversación nueva a un proyecto que ya agrupa varios contactos distintos que no tienen a nadie en común. Y si una comprobación asigna un proyecto nuevo a un correo o hilo de Slack que ya está incluido en un proyecto de un tablero, el hilo se queda en ese proyecto: una conversación, una tarjeta. Tus decisiones siempre prevalecen.

Si un proyecto ya mezcla muchos contactos distintos, su página lo indica, por ejemplo: «Mezcla 40 contactos distintos, 35 nunca respondieron». En ese caso, **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo a su propio proyecto si ya tiene uno y quitar los mensajes que nadie contestó. No se borra nada y **Deshacer** lo restaura. **Mantener como uno solo** lo deja como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un proyecto. Tu Machine la asigna cuando su hilo o las personas relacionadas pertenecen a un único proyecto abierto. El nombre del proyecto aparece debajo del título de la tarea. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), permite cambiar el proyecto o quitarlo. Tu elección se mantiene.

La página de un proyecto muestra sus tareas en **Tareas**, primero las abiertas; el tablero indica cuántas hay abiertas. Sus **Documentos** son los documentos enlazados en sus mensajes o que llevan su nombre ([Documentos](docs.md#on-people-and-projects)). Vincular una tarea a un proyecto compartido no comparte nada más: tu equipo sigue viendo solo lo que procede de mensajes compartidos.

Una vez a la semana, tu Machine busca proyectos que llevan tiempo sin actividad: 10 días o más sin novedades, ninguna tarea abierta ni nada prometido. Para un máximo de tres, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», vinculada al mensaje del que parte. Si no encuentra un paso claro, no añade ninguna tarea. Si descartas una, no volverá a sugerir ese proyecto durante cuatro semanas.

Si el paso consiste en algo que te han pedido por escrito, como un plan o unas respuestas, aparece como **Preparada**. No se envía nada hasta que lo apruebes. Todo lo demás, como tomar una decisión o hacer algo en persona, sigue siendo cosa tuya.

## Organización de un proyecto

Cada proyecto puede vincularse a una organización. La página del proyecto, la lista y el tablero la muestran con un enlace.

Si nadie ha elegido una, tu Machine la asigna según las personas del proyecto y sus mensajes, sin contar a tus compañeros. Solo lo hace cuando está claro quién es la otra parte: una dirección de correo personal, como Gmail, nunca cuenta, y los proyectos con varias empresas no se asignan a ninguna. En ese caso, el formulario del proyecto indica «A partir de las personas».

También espera a que hayas escrito a alguien de esa organización o te hayas reunido con esa persona, para que un correo de un desconocido nunca asigne su organización a un proyecto.

Después, una revisión comprueba si encaja con el tema del proyecto: si solo es el lugar donde trabaja alguien del proyecto, como el empleador de un amigo en un concierto, se quita.

Lo que elijas en **Editar** se mantiene, incluso si quitas la organización. **Misma organización que…** mueve juntos los proyectos de una organización, y **Separar** los vuelve a separar.

## Tableros

Proyectos del mismo tipo organizados por etapas, como un pipeline de evaluación. El menú **⋯** de un tablero incluye **Editar tablero** (nombre, etapas y proyectos incluidos), **Abrir en este tablero** y **Nuevo tablero**.

Las comprobaciones siguen añadiendo los proyectos que encajan y los colocan en una etapa. Si no están seguras, el tablero muestra «2 proyectos podrían ir aquí»: elige **Añadir** o **Omitir**. Marca varios o **Seleccionar todo** para gestionarlos de una vez; si cambias de opinión, usa **Deshacer** enseguida. Si un proyecto agrupa a varias contrapartes, al añadirlo se crea un proyecto por cada una.

Un tablero nuevo, o un tablero sugerido que guardes, revisa todo tu historial una vez. Crea un proyecto por cada organización que encaje y lo coloca en una etapa. Mientras trabaja, el encabezado indica «Revisando tu historial…» y después muestra cuántos proyectos ha añadido y cuántos esperan tu decisión. Un tablero solo para ti mantiene en privado lo que encuentra.

**Seguimientos…** en el menú **⋯** de un tablero permite hacer seguimientos automáticos cuando alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** en cualquier proyecto, esté o no en un tablero, indica en palabras sencillas qué significa terminarlo y qué lo demuestra: **Una página publicada** (The Machine abre el enlace de su mensaje y comprueba que lleva a tu sitio) o **Su mensaje**. Las comprobaciones sugieren una opción para los anuncios de socios.

Una comprobación solo mueve un proyecto a la última etapa si cuenta con esa prueba, enlazada en su página. Si el proyecto no está en ningún tablero, se marca como hecho. Puedes usar **Deshacer** en su menú **⋯**, en Cambios recientes.

Si más adelante cambias **Hecho cuando** y la prueba de un proyecto terminado ya no encaja, el proyecto se vuelve a abrir y su tarea se actualiza según el nuevo criterio. También puedes usar **Hecho** o **Ganado** a mano. La página muestra además qué lo está retrasando, por ejemplo, que no haya respuesta en más de 10 días o que haya una promesa vencida, y añade una tarea si aún no tiene ninguna. Lo comprueba cada día laborable, aunque no hayan llegado mensajes nuevos. No se envía nada sin ti.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos en cada etapa y muestra cuánto se espera cerrar cada mes, según sus fechas de cierre. Los proyectos ganados, perdidos o estancados no cuentan como abiertos; lo que hayas ganado este mes aparece por separado.

Los valores están en euros, salvo que tu Machine use otra moneda. Si filtras por **Propietario**, solo cuenta los proyectos tuyos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos, primero los que tienen más proyectos tuyos. El encabezado indica de quién es el tablero y con quién se comparte: con todo el equipo («Tablero de Ada, compartido con el equipo») o solo con los compañeros que haya elegido («Ada ha compartido este tablero contigo»).

Cada proyecto indica lo último que ocurrió y su fecha: la línea más reciente compartida con el equipo o, si es posterior, el último cambio de etapa. En los tableros con proyectos de más de un compañero, la línea termina con el nombre de la persona a quien pertenece («de Ada»).

El tablero de un compañero puede mostrar menos proyectos de los que ve esa persona: los proyectos que mantiene privados o que incluyen una conversación personal nunca salen de su Machine. Las personas que son personales para ese compañero no aparecen en los proyectos que se comparten. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos sigues viendo solo tú; esos proyectos tienen un candado.

**Míos**, **Me toca** y **Todo** eligen qué se muestra en un tablero compartido y en la lista de proyectos de Equipo. Míos muestra los proyectos en los que participas: porque tienes un hilo, eres el propietario del proyecto o tienes una tarea relacionada. Me toca muestra lo que depende de ti: una tarea abierta relacionada o un hilo cuyo mensaje más reciente te hayan enviado.

Cada proyecto aparece como en el tablero de su propietario y en el mismo orden: la organización, cuánto hace del mensaje compartido más reciente, el siguiente paso y «Sin respuesta desde hace N días». No se muestra un siguiente paso ni un motivo procedente de un mensaje que esa persona mantiene privado. El resto de una etapa se agrupa en **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, si un proyecto lleva el mismo nombre que el tablero, no se muestra el nombre del tablero («Anuncios: Acme» aparece como «Acme» en Anuncios).
