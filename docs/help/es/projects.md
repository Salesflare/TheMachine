---
title: Proyectos
area: graph
summary: Lo que está pasando, detectado en tus mensajes o añadido a mano, en tableros con etapas como las de un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c75d7347b2b70ced
---
Tu Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen estar relacionados aparecen como «probablemente relacionado». Si cambias el nombre de un proyecto por el de otro en su página, se unen; **Editar** te avisa si ese nombre ya está en uso. También puedes gestionarlos a mano, como las oportunidades de un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre y elige un tablero y una etapa (o **+ Nuevo tablero**: ponle un nombre, revisa las etapas que te sugiere The Machine, quita alguna o añade las tuyas. Al guardar, el proyecto pasa a la primera etapa), una organización (búscala en tu Graph o **Añadir** una nueva), un valor, una fecha de cierre prevista, personas y notas. Los proyectos de tu Graph que tengan un nombre parecido aparecen primero.

## Editar, ganar o perder un proyecto

- **Editar** en la página de un proyecto, o **Editar** en su menú **⋯** del tablero (o pulsa E), te permite cambiar todo lo anterior. **Guardar** se activa cuando cambias algo. Si el proyecto no está en ningún tablero, en su página aparece **Ponerlo en un tablero**; si todavía no hay tableros, se crea uno nuevo.
- **Ganado** o **Perdido**, con el motivo, para una oportunidad: un proyecto con un valor o una fecha de cierre prevista, o que esté en un tablero donde haya uno. Si lo ganas, pasa a la última etapa del tablero; si lo pierdes, pasa a «Estancado» o «Rechazado». El resto de proyectos terminan con **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas; un mensaje nuevo sobre el proyecto hace que vuelva a aparecer.
- **Eliminar** lo borra definitivamente; sus mensajes y personas se conservan.

## Descripción

Una o dos frases debajo del nombre del proyecto: qué es y en qué punto está. Tu Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, como al recibir un mensaje, cambiar de etapa o ganar o perder el proyecto. Si todavía no hay nada concreto que decir, no muestra ninguna descripción.

Puedes cambiarla en **Descripción**, dentro de **Editar** en el proyecto. A partir de entonces, es tuya: aparece «Editada por ti» y tu Machine no la modifica. Con **Mantenerla al día**, debajo de la descripción o en **Editar**, vuelves a dejarla en sus manos. Si la guardas vacía, no se muestra ninguna descripción.

En un proyecto de trabajo compartido, tu equipo solo ve la descripción si también se ha compartido todo lo que se ha usado para redactarla. La descripción que escribas tú solo la ves tú.

## Mover un proyecto

Arrástralo a cualquier columna de otra etapa, incluso si está muy abajo en una lista larga. Si lo acercas al borde de un tablero que se desplaza en horizontal, el tablero se desplaza contigo. En el móvil o con el teclado, usa **⋯** y **Mover a**. Tu cambio se mantiene hasta que un mensaje más reciente lo mueva.

**Etapas**, en la parte superior de un tablero, muestra solo las etapas que elijas para ese tablero. **Borrar** vuelve a mostrarlas todas.

«4 sin respuesta en más de 10 días» debajo de una etapa: tócalo para ver solo esos proyectos en el tablero y en la lista. Tócalo otra vez para verlos todos.

Cada tarjeta muestra el siguiente paso, el motivo del cambio y su fecha, y cuánto tiempo ha pasado desde el último contacto en la esquina, como «3 d» o «hoy». Si el nombre empieza igual que muchos otros, como «Venta: Acme» cuando Acme es la organización, aparece como «Acme».

Cuando se programa una llamada para este proyecto, su fecha sustituye al siguiente paso anterior. Después de la llamada, tu Machine revisa sus notas y los mensajes más recientes para encontrar el siguiente paso. El paso anterior no se muestra mientras lo comprueba. Si mueves el proyecto tú, se mantiene la etapa que has elegido, pero la comprobación puede actualizar el siguiente paso.

El recuento de mensajes sin respuesta empieza con el último mensaje que enviaste sobre el proyecto. Una respuesta más reciente lo reinicia.

## Dividir un proyecto

Si un proyecto abarca más de una cosa, **Dividir…** en su menú **⋯** le pide a tu Machine que proponga de dos a cuatro proyectos nuevos, cada uno con un nombre, una descripción breve y una indicación de qué conversaciones, tareas y personas van en cada uno. Todavía no cambia nada: puedes cambiarles el nombre, mover elementos a otra parte, dejarlos en el proyecto o quitarlos, y después confirmar.

Los proyectos nuevos se crean en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. Después, la página indica en qué proyectos se ha dividido y muestra **Deshacer**, que lo devuelve todo a su estado anterior.

## Un proyecto por cada trabajo

Un proyecto corresponde a un trabajo con las mismas personas o un mismo objetivo, como una oportunidad con su socio y cliente, o una fiesta. Los mismos tipos de mensajes dirigidos a muchas personas distintas, como invitaciones, propuestas o candidaturas, no son un solo proyecto: cada persona que responde tiene su propio proyecto, y los mensajes que nadie responde no se incluyen en ninguno.

Tu Machine no añade una conversación nueva a un proyecto que ya incluye a varios contactos distintos con los que no comparte a nadie. Además, cuando una comprobación propone crear un proyecto para un correo o una conversación de Slack que ya está en un proyecto de un tablero, la conversación se queda ahí: una conversación, una tarjeta. Tus decisiones siempre prevalecen.

Si dos proyectos de un tablero parecen ser el mismo, elige **Fusionar** o **Mantener ambos**. Al fusionarlos, se combinan sus mensajes, personas, tareas y cambios de etapa. Se mantiene la etapa que hayas elegido, si la hay, y el siguiente paso más reciente. **Deshacer** restaura los dos proyectos.

Cuando un proyecto ya mezcla muchos contactos distintos, su página lo indica, por ejemplo: «Mezcla 40 contactos distintos, 35 no han respondido». **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo a su propio proyecto si ya tiene uno y quitar los mensajes que nadie haya respondido. No se elimina nada y **Deshacer** lo restaura. **Mantener como uno solo** lo deja como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un proyecto. Tu Machine se la asigna cuando su conversación o las personas de las que trata están en un único proyecto abierto; el nombre del proyecto aparece debajo del título de la tarea. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), te permite cambiarlo o quitarlo. Tu elección se mantiene.

La página de un proyecto muestra sus tareas en **Tareas**, primero las que están abiertas, y el tablero indica cuántas hay abiertas. En **Documentos** aparecen los documentos enlazados desde sus mensajes o que llevan su nombre ([Documentos](docs.md#on-people-and-projects)). Vincular una tarea a un proyecto compartido no comparte nada más: tu equipo sigue viendo solo lo que procede de mensajes compartidos.

Una vez a la semana, tu Machine busca proyectos que llevan tiempo sin actividad: no hay novedades desde hace 10 días o más, ni tareas abiertas ni promesas. En un máximo de tres, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», con un enlace al mensaje del que lo ha sacado. Si no encuentra un paso claro, no añade ninguna tarea. Si descartas una, ese proyecto no volverá a aparecer como sugerencia durante cuatro semanas.

Si el paso consiste en algo que te han pedido por escrito, como un plan o unas respuestas, aparece como **Preparada**; no se envía nada hasta que des tu visto bueno. El resto, como tomar una decisión o hacer algo en persona, queda en tus manos.

## Organización de un proyecto

Cada proyecto puede estar vinculado a una organización. La página del proyecto, la lista y el tablero la muestran con un enlace.

Si nadie ha elegido una organización, tu Machine la determina a partir de las personas del proyecto y sus mensajes, sin contar a tus compañeros. Solo lo hace cuando está claro cuál es la otra parte: el correo personal, como Gmail, nunca cuenta, y los proyectos con varias empresas se quedan sin organización. En ese caso, el formulario del proyecto indica «De las personas del proyecto».

También espera hasta que hayas escrito a alguien de esa organización o te hayas reunido con esa persona. Así, el correo de un desconocido nunca asigna su organización al proyecto.

Después, una revisión comprueba si encaja con el tema del proyecto y quita las que solo indican dónde trabaja una de las personas, como la empresa de un amigo en un concierto.

Lo que elijas en **Editar** se mantiene, incluso si quitas la organización. **Misma organización que…** agrupa los proyectos de una organización y **Separar** los vuelve a separar.

## Tableros

Proyectos del mismo tipo organizados por etapas, como un pipeline de evaluación. El menú **⋯** de un tablero incluye **Editar tablero** (nombre, etapas y proyectos incluidos), **Abrir en este tablero** y **Nuevo tablero**.

Las comprobaciones siguen añadiendo los proyectos que encajan y los colocan en una etapa. Cuando no está claro, el tablero muestra «2 proyectos podrían ir aquí»: **Añadir** u **Omitir**. Marca algunos o **Seleccionar todo** para hacerlo de una vez. Si cambias de opinión, puedes usar **Deshacer** justo después. Si un proyecto agrupa a varias partes interesadas, al añadirlo se crea un proyecto por cada una.

Un tablero nuevo, o uno sugerido que guardes, revisa todo tu historial una vez. Crea un proyecto por cada organización que encaje y lo coloca en una etapa. Mientras trabaja, el encabezado muestra «Revisando tu historial…»; cuando termina, indica cuántos proyectos ha añadido y cuántos esperan a que decidas. En un tablero Solo tú, lo que encuentra solo se muestra para ti.

**Seguimientos…**, en el menú **⋯** de un tablero, envía seguimientos automáticamente cuando alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** de cualquier proyecto, esté o no en un tablero, permite explicar con palabras sencillas qué lo da por terminado y qué prueba lo confirma: **Una página publicada** (The Machine abre el enlace de su mensaje y comprueba que lleva a ti) o **Su mensaje**. Las comprobaciones sugieren una opción para los directorios de socios.

Una comprobación solo mueve un proyecto a la última etapa cuando encuentra esa prueba, que queda enlazada en su página. Si el proyecto no está en ningún tablero, se marca como hecho; puedes usar **Deshacer** en su menú **⋯**, en Cambios recientes.

Si más adelante cambias **Hecho cuando** y la prueba del proyecto terminado ya no encaja, el proyecto se vuelve a abrir y su tarea sigue el nuevo criterio. También puedes usar **Hecho** o **Ganado** manualmente. La página también muestra qué lo está bloqueando, como no haber recibido respuesta en más de 10 días o una promesa vencida, y añade una tarea para resolverlo si no tiene ninguna. Lo comprueba todos los días laborables, aunque no haya llegado ningún mensaje nuevo. No se envía nada sin tu visto bueno.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos en cada etapa y muestra cuánto se espera cerrar cada mes según sus fechas de cierre. Los proyectos ganados, perdidos o estancados no cuentan como abiertos; lo que has ganado este mes aparece por separado.

Los valores se muestran en euros, a menos que hayas configurado otra moneda en tu Machine. Si eliges **Propietario** en Filtro, solo cuenta los tuyos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos, primero los que tienen más proyectos tuyos. El encabezado indica de quién es el tablero y quién puede verlo: todo el equipo («Tablero de Ada, compartido con el equipo») o solo los compañeros que haya elegido («Ada ha compartido este tablero contigo»).

Cada proyecto indica qué ha pasado más recientemente y la fecha: la última novedad compartida con el equipo o, si es posterior, el último cambio de etapa. En un tablero con proyectos de varios compañeros, al final de esa línea aparece quién es el propietario («de Ada»).

Es posible que veas menos proyectos en el tablero de un compañero que los que ve esa persona: los proyectos que haya mantenido privados o que incluyan una conversación personal nunca salen de su Machine. Si una persona es Personal para ese compañero, no aparecerá en los proyectos que comparte. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos solo ves tú; esos proyectos muestran un candado.

**Míos**, **Me toca** y **Todo** sirven para elegir qué muestra un tablero compartido y qué proyectos aparecen en la lista de Equipo. Míos muestra los proyectos en los que participas: tienes una conversación, eres el propietario o tienes una tarea relacionada. Me toca muestra los proyectos que dependen de ti: tienen una tarea abierta relacionada o una conversación cuyo mensaje más reciente te han enviado.

Cada proyecto aparece como en el tablero de su propietario, en el mismo orden: su organización, el tiempo transcurrido desde la última novedad compartida, el siguiente paso y «Sin respuesta en N días». No se muestran los siguientes pasos ni los motivos que proceden de mensajes que esa persona mantiene privados. El resto de una etapa se oculta tras **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, los proyectos que llevan el nombre del tablero se muestran sin él («Anuncios: Acme» aparece como «Acme» en Anuncios).
