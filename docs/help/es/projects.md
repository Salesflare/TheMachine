---
title: Proyectos
area: graph
summary: Lo que está pasando, detectado en tus mensajes o añadido a mano, en tableros con etapas como las oportunidades de un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c9ab2b2aeaccae70
---
Tu Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen estar relacionados aparecen como «probablemente forma parte». Si cambias el nombre de un proyecto por el de otro en su página, se unen; **Editar** te avisa de que ese nombre ya está en uso. También puedes gestionarlos a mano, como las oportunidades de un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre, asígnale un tablero y una etapa (o pulsa **+ Nuevo tablero**: ponle un nombre, revisa las etapas que te sugiere The Machine, quita alguna o añade las tuyas, y el proyecto irá a la primera etapa al guardarlo), una organización (búscala en Graph o pulsa **Añadir** para crear una), un valor, una fecha prevista de cierre, personas y notas. Los proyectos que ya están en tu Graph y tienen un nombre parecido aparecen primero.

## Editar, ganar o perder un proyecto

- **Editar** en la página de un proyecto, o **Editar** en su menú **⋯** del tablero (o pulsa E), permite cambiar todo lo anterior. **Guardar** se activa cuando haces algún cambio. Si el proyecto no está en ningún tablero, en su página aparece **Ponerlo en un tablero**; si aún no tienes tableros, se crea uno nuevo.
- **Ganado** o **Perdido**, con el motivo, para una oportunidad: un proyecto con un valor o una fecha prevista de cierre, o que esté en un tablero que tenga uno. Si se gana, pasa a la última etapa del tablero; si se pierde, pasa a Estancado o Rechazado. Los demás proyectos terminan con **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas; si llega un mensaje nuevo sobre él, vuelve a aparecer.
- **Eliminar** lo borra definitivamente; sus mensajes y personas se conservan.

## Descripción

Una o dos frases debajo del nombre del proyecto que explican qué es y en qué punto está. Tu Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, como al llegar un mensaje nuevo, cambiar de etapa o ganar o perder. Si aún no hay nada concreto que decir, no muestra ninguna descripción.

Puedes cambiarla en **Descripción**, dentro de **Editar** en el proyecto. A partir de ahí, es tuya: aparece «Editada por ti» y tu Machine no la modifica. **Mantenerla al día**, debajo de la descripción o en **Editar**, vuelve a dejarla en manos de tu Machine. Si la guardas vacía, no se muestra ninguna descripción.

En un proyecto de trabajo compartido, tu equipo solo ve la descripción si también se ha compartido todo aquello en lo que se basa. Lo que edites tú sigue siendo privado.

## Mover un proyecto

Arrástralo a cualquier columna de otra etapa, incluso si está muy abajo en una columna larga. Cerca del borde de un tablero con desplazamiento horizontal, el tablero se desplaza contigo. En el móvil o con el teclado, usa **⋯** y **Mover a**. El cambio que hagas se mantiene hasta que un mensaje más reciente lo mueva.

**Etapas**, en la parte superior de un tablero, muestra solo las etapas que elijas para ese tablero. **Borrar** vuelve a mostrarlas todas.

«4 sin respuesta en más de 10 días» debajo de una etapa: tócalo para mostrar solo esos proyectos, tanto en el tablero como en la lista. Tócalo otra vez para mostrarlos todos.

Cada tarjeta muestra el siguiente paso, el motivo del cambio y su fecha. En una esquina también indica cuánto hace del último contacto, como «3d» o «hoy». Si el nombre empieza como muchos otros, como «Venta: Acme», y Acme es su organización, se muestra como «Acme».

## Dividir un proyecto

Si un proyecto contiene más de una cosa, **Dividir…** en su menú **⋯** pide a tu Machine que cree de dos a cuatro proyectos nuevos. Cada uno incluye un nombre, una descripción breve y los hilos, las tareas y las personas que le corresponden. Todavía no cambia nada: puedes cambiarles el nombre, mover elementos a otra parte, dejarlos en el proyecto o quitarlos, y después confirmar.

Los proyectos nuevos quedan en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. Después, la página indica en qué proyectos se dividió, con la opción **Deshacer**, que lo devuelve todo a su estado anterior.

## Un proyecto por cada trabajo

Un proyecto corresponde a un trabajo con las mismas personas o un mismo objetivo, como una oportunidad con su socio y cliente, o una celebración. Los mensajes del mismo tipo enviados a muchas personas distintas, como invitaciones, propuestas o candidaturas, no forman un único proyecto: cada persona que responde tiene su propio proyecto, y los mensajes que nadie responde no se incluyen en los proyectos.

Tu Machine no añade una conversación nueva a un proyecto que ya reúne varios contactos distintos que no tienen a nadie en común. Y cuando una revisión asigna un proyecto nuevo a un correo o hilo de Slack que ya está en un proyecto de un tablero, el hilo se queda en ese proyecto: una conversación, una tarjeta. Tus decisiones siempre prevalecen.

Si un proyecto ya mezcla muchos contactos distintos, su página lo indica, por ejemplo: «Mezcla 40 contactos distintos, 35 no han respondido». En ese caso, **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo al proyecto propio de esa persona si ya tiene uno y quitar los mensajes que nadie haya respondido. No se borra nada y **Deshacer** lo devuelve todo a su estado anterior. **Mantener como uno solo** lo deja tal como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un proyecto. Tu Machine la asigna cuando su hilo o las personas relacionadas con ella están en un único proyecto abierto. La tarea muestra el nombre del proyecto debajo del título. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), permite cambiar el proyecto o quitarlo. Tu elección se mantiene.

La página del proyecto muestra sus tareas en **Tareas**, primero las que siguen abiertas. El tablero indica cuántas están abiertas. Vincular una tarea a un proyecto compartido no comparte nada más: tu equipo sigue viendo solo lo que procede de mensajes compartidos.

Una vez por semana, tu Machine busca proyectos que se han quedado parados: no hay novedades desde hace 10 días o más, no hay tareas abiertas ni nada prometido. En un máximo de tres proyectos, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», vinculada al mensaje en el que se basa. Si no encuentra un paso claro, no añade ninguno. Si descartas una sugerencia, ese proyecto no volverá a aparecer durante cuatro semanas.

Si el paso consiste en algo que te han pedido por escrito, como un plan o unas respuestas, aparece como **Preparada**; no se envía nada hasta que lo apruebes. Todo lo demás, como una decisión o algo que tengas que hacer en persona, queda en tus manos.

## Organización de un proyecto

Cada proyecto puede vincularse a una organización. La página, la lista y el tablero la muestran con un enlace.

Si nadie ha elegido una, tu Machine la asigna a partir de las personas del proyecto y sus mensajes, sin incluir a tus compañeros. Solo lo hace si está claro que una organización es la otra parte: las direcciones de correo personales, como Gmail, nunca cuentan, y los proyectos relacionados con varias empresas se quedan sin organización. En ese caso, el formulario del proyecto indica «A partir de sus personas».

También espera hasta que hayas escrito a alguien de esa organización o te hayas reunido con esa persona. Así, el correo de un desconocido nunca asigna su organización a un proyecto.

Después, una revisión comprueba si la organización encaja con el proyecto: si solo es el lugar donde trabaja alguien del proyecto, como la empresa donde trabaja un amigo en un concierto, se quita.

Lo que elijas en **Editar** siempre se mantiene, incluso si quitas la organización. **Misma organización que…** agrupa los proyectos de una organización, y **Separar** los vuelve a separar.

## Tableros

Proyectos de un mismo tipo organizados por etapas, como un pipeline de evaluación. En **⋯** de un tablero: **Editar tablero** (nombre, etapas y proyectos incluidos), **Abrir en este tablero** y **Nuevo tablero**.

Las revisiones siguen añadiendo proyectos que encajan y los colocan en una etapa. Si no hay seguridad, el tablero muestra «2 proyectos podrían ir aquí»: **Añadir** u **Omitir**. Marca algunos o usa **Seleccionar todo** para gestionarlos de una vez. Si cambias de opinión, usa **Deshacer** enseguida. Al añadir un proyecto que agrupa varias partes, se crea un proyecto por cada una.

Al crear un tablero nuevo, o guardar uno sugerido, se revisa todo tu historial una vez. Se crea un proyecto por cada organización que encaje y cada proyecto se coloca en una etapa. Mientras se procesa, el encabezado muestra «Revisando tu historial…»; al terminar, indica cuántos proyectos se han añadido y cuántos esperan a que los revises. Los proyectos de un tablero Solo tú se quedan contigo.

**Seguimientos…** en el menú **⋯** de un tablero permite hacer seguimientos automáticamente si alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** de cualquier proyecto, esté o no en un tablero, indica en palabras sencillas qué lo da por terminado y qué prueba lo confirma: **Una página publicada** (The Machine abre el enlace del mensaje y comprueba que lleva a ti) o **Su mensaje**. Las revisiones sugieren una opción para las fichas de socios.

Una revisión solo mueve el proyecto a la última etapa si encuentra esa prueba, que queda vinculada en su página. Si el proyecto no está en ningún tablero, se marca como terminado. Puedes usar **Deshacer** en su menú **⋯**, en Cambios recientes.

Si más adelante cambias **Hecho cuando** y la prueba de un proyecto terminado deja de encajar, el proyecto se vuelve a abrir y su tarea sigue el nuevo criterio. **Hecho** o **Ganado** siguen funcionando si los marcas a mano. La página también muestra qué lo está retrasando (ninguna respuesta en más de 10 días, una promesa vencida) y añade una tarea para resolverlo si aún no tiene una. Tu Machine lo revisa cada día laborable, aunque no hayan llegado mensajes nuevos. No se envía nada sin tu permiso.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos por etapa y muestra cuánto se espera cerrar cada mes según sus fechas de cierre. Los proyectos ganados, perdidos y estancados no están abiertos; el valor ganado este mes aparece por separado.

Los valores se muestran en euros, salvo que tu Machine tenga configurada otra moneda. Si seleccionas **Propietario** en Filtro, solo cuenta los proyectos tuyos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos, ordenados primero por los que tienen más proyectos en común contigo. El encabezado indica de quién es el tablero y con quién lo comparte: con todo el equipo («Tablero de Ada, compartido con el equipo») o solo con los compañeros que haya elegido («Ada ha compartido este tablero contigo»).

Cada proyecto indica qué ha pasado más recientemente y la fecha: la línea más reciente compartida con el equipo o, si es posterior, el último cambio de etapa. En un tablero con proyectos de más de un compañero, la línea termina indicando de quién es («por Ada»).

El tablero de un compañero puede tener menos proyectos de los que esa persona ve: los proyectos que haya mantenido privados o que incluyan una conversación personal nunca salen de su Machine. Las personas marcadas como Personales para ese compañero no aparecen en los proyectos que se comparten. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos se quedan contigo. Esos proyectos tienen un candado.

**Míos**, **Me toca** y **Todo** permiten elegir qué muestra un tablero compartido y qué proyectos aparecen con él en la lista de Equipo. Míos muestra los proyectos en los que participas: porque hay un hilo del proyecto, eres su propietario o tienes una tarea relacionada. Me toca muestra lo que está pendiente de ti: una tarea abierta sobre el proyecto o un hilo cuyo mensaje más reciente te hayan escrito a ti.

Cada proyecto se muestra como en el tablero de su propietario y en el mismo orden: su organización, cuánto hace del último mensaje compartido, el siguiente paso y «Sin respuesta en N días». No se muestra un siguiente paso ni un motivo que provenga de un mensaje que la otra persona no ha compartido. El resto de una etapa se recoge en **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, si un proyecto tiene el mismo nombre que el tablero, se muestra sin el nombre del tablero («Anuncios: Acme» aparece como «Acme» en Anuncios).
