---
title: Proyectos
area: graph
summary: Lo que pasa con los proyectos, detectado en tus mensajes o añadido a mano, en tableros con etapas como las de un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 896b0887ab069929
---
Tu Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen estar relacionados aparecen como «probablemente forma parte del proyecto». Si cambias el nombre de un proyecto por el de otro en su página, los dos se unen; **Editar** te avisa de que ese nombre ya está en uso. También puedes gestionarlos a mano, como las oportunidades en un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre y elige un tablero y una etapa (o **+ Nuevo tablero**: ponle un nombre, revisa las etapas que te sugiere The Machine, quita alguna o añade las tuyas. Al guardar, el proyecto se coloca en la primera etapa), una organización (búscala en el Graph o **Añadir** una nueva), un valor, una fecha prevista de cierre, personas y notas. Los proyectos del Graph con nombres parecidos aparecen primero.

## Editar, ganar o perder un proyecto

- **Editar** en la página de un proyecto, o **Editar** en su menú **⋯** del tablero (o pulsa E), permite cambiar todo lo anterior. **Guardar** se activa cuando haces algún cambio. Si el proyecto no está en ningún tablero, en su página aparece **Ponerlo en un tablero**; si todavía no tienes tableros, se crea uno nuevo.
- **Ganado** o **Perdido**, con el motivo, para una oportunidad: un proyecto con un valor o una fecha prevista de cierre, o que esté en un tablero que tenga uno. Al ganar un proyecto, pasa a la última etapa del tablero; al perderlo, pasa a Estancado o rechazado. Los demás proyectos se marcan como **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas; un mensaje nuevo sobre el proyecto lo recupera.
- **Eliminar** lo borra definitivamente, pero sus mensajes y personas se conservan.

## Descripción

Una o dos frases bajo el nombre del proyecto que explican qué es y en qué punto está. Tu Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, por ejemplo, cuando llega un mensaje nuevo, cambia de etapa o se gana o se pierde. Si todavía no hay nada concreto que decir, no muestra ninguna descripción.

Puedes cambiarla en **Descripción**, dentro de **Editar** en el proyecto. A partir de entonces, es tuya: aparece «Editada por ti» y tu Machine no la modifica. Con **Mantenerla al día**, debajo de la descripción o en **Editar**, vuelves a dejar que se encargue tu Machine. Si la guardas vacía, no se muestra ninguna descripción.

En un proyecto de trabajo compartido, el equipo solo ve la descripción si también se ha compartido todo lo que se usó para redactarla. Lo que edites tú solo lo ves tú.

## Mover un proyecto

Arrástralo a cualquier otra columna de etapa, incluso más abajo en una columna larga. Si lo acercas al borde de un tablero con desplazamiento horizontal, el tablero se desplaza. En el móvil o con el teclado, usa **⋯** y **Mover a**. El proyecto se queda donde lo pongas hasta que un mensaje más reciente lo mueva.

**Etapas**, en la parte superior de un tablero, muestra solo las etapas que elijas para ese tablero. **Borrar** vuelve a mostrarlas todas.

«4 sin respuesta en más de 10 días» debajo de una etapa: tócalo para ver solo esos proyectos en el tablero y en la lista. Tócalo otra vez para verlos todos.

Cada tarjeta muestra el siguiente paso, el motivo del cambio de etapa con la fecha y, en una esquina, cuánto hace que no tienes contacto, por ejemplo, «3d» o «hoy». Si un nombre empieza igual que muchos otros, como «Venta: Acme», y Acme es su organización, se muestra como «Acme».

Cuando se reserva una llamada para este proyecto, su fecha sustituye al siguiente paso anterior. Después de la llamada, tu Machine revisa las notas y los mensajes más recientes para buscar el siguiente paso. El paso anterior no se muestra mientras lo revisa. Si mueves el proyecto tú, se queda en la etapa que has elegido, y la revisión aún puede actualizar el siguiente paso.

El recuento de mensajes sin respuesta empieza con el último mensaje que enviaste sobre el proyecto. Una respuesta más reciente lo reinicia.

## Dividir un proyecto

Si un proyecto incluye varias cosas, **Dividir…** en el menú **⋯** le pide a tu Machine que cree entre dos y cuatro proyectos nuevos, cada uno con un nombre, una descripción y una indicación de dónde van los hilos, las tareas y las personas. Todavía no cambia nada: cambia los nombres si quieres, mueve elementos a otras partes, déjalos en el proyecto o quítalos y, después, confirma.

Los proyectos nuevos se crean en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. Después, la página indica en qué proyectos se ha dividido, con la opción **Deshacer**, que lo restaura todo. Los dos se muestran de inmediato. Mientras tu Machine busca otros mensajes relacionados, el proyecto indica «todavía se está integrando en tu Graph»; el aviso desaparece por sí solo.

## Un proyecto por cada trabajo

Un proyecto corresponde a un trabajo con las mismas personas o al mismo objetivo, como una venta con su socio y su cliente, o una fiesta. Un mismo tipo de mensaje dirigido a muchas personas distintas, como invitaciones, propuestas o candidaturas, no constituye un único proyecto: cada persona que responde tiene su propio proyecto, y los mensajes sin respuesta no se incluyen en ninguno.

Tu Machine no añade una conversación nueva a un proyecto que ya reúne varios contactos distintos y con el que no comparte a ninguna persona. Además, cuando una revisión propone crear un proyecto para un correo o hilo de Slack que ya está en un proyecto del tablero, el hilo se queda en ese proyecto: una conversación, una tarjeta. Tus decisiones siempre prevalecen.

Si dos proyectos de un tablero parecen ser el mismo, elige **Fusionar** o **Mantener ambos**. Al fusionarlos, se combinan sus mensajes, personas, tareas y cambios de etapa. Se conserva la etapa que hayas elegido, si la hay, y el siguiente paso más reciente. **Deshacer** restaura los dos proyectos.

Cuando un proyecto ya incluye muchos contactos distintos, su página lo indica, por ejemplo: «Agrupa 40 contactos distintos; 35 nunca respondieron». **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo a su propio proyecto si ya tiene uno y quitar los mensajes sin respuesta. No se borra nada y **Deshacer** lo restaura. **Mantener como uno solo** lo deja como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un proyecto. Tu Machine la asigna cuando su hilo o las personas relacionadas solo aparecen en un proyecto abierto, y el nombre del proyecto se muestra debajo del título de la tarea. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), permite cambiar el proyecto o quitarlo. Tu elección se conserva.

La página de un proyecto muestra sus tareas en **Tareas**, primero las abiertas, y el tablero indica cuántas hay abiertas. En **Documentos** aparecen los archivos y enlaces de sus mensajes, además de los documentos y notas que llevan su nombre o tratan sobre el proyecto ([Documentos](docs.md#on-people-and-projects)). Vincular una tarea a un proyecto compartido no comparte nada más: el equipo sigue viendo solo lo que proviene de mensajes compartidos.

Una vez a la semana, tu Machine busca proyectos que se hayan quedado parados: sin nada nuevo desde hace 10 días o más, sin tareas abiertas y sin nada prometido. Para un máximo de tres proyectos, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», con un enlace al mensaje del que lo ha sacado. Si no encuentra un paso claro, no añade nada. Si descartas una sugerencia, ese proyecto no vuelve a aparecer durante cuatro semanas.

Si el paso consiste en escribir algo que te han pedido, como un plan o unas respuestas, la tarea aparece como **Preparada**; no se envía nada hasta que lo apruebes. Todo lo demás, como una decisión o algo que haces en persona, sigue siendo cosa tuya.

## Organización de un proyecto

Cada proyecto puede estar vinculado a una organización. La página, la lista y el tablero la muestran con un enlace.

Si nadie ha elegido una, tu Machine la asigna a partir de las personas y los mensajes del proyecto, sin contar a tus compañeros. Solo lo hace cuando está claro que una organización es la otra parte. Una dirección de correo personal, como Gmail, nunca cuenta, y los proyectos con varias empresas no se asignan a ninguna. El formulario del proyecto indica «De su gente».

También espera a que hayas escrito a alguien de esa organización o te hayas reunido con esa persona, para que un correo de alguien desconocido nunca asigne su organización a un proyecto.

Después, una revisión comprueba si la organización encaja con el tema del proyecto: si solo es el lugar donde trabaja una de las personas (la empresa de un amigo en un concierto, por ejemplo), se quita.

Lo que elijas en **Editar** siempre se conserva, incluso si quitas la organización. **Misma organización que…** mueve los proyectos de una organización con ella, y **Separar** los desvincula.

## Tableros

Proyectos del mismo tipo organizados por etapas, como un pipeline de evaluación. En el menú **⋯** de un tablero: **Editar tablero** (nombre, etapas y proyectos incluidos), **Abrir en este tablero** y **Nuevo tablero**.

Las revisiones siguen añadiendo los proyectos que encajan y los colocan en una etapa. Cuando no hay certeza, el tablero muestra «2 proyectos podrían ir aquí»: **Añadir** u **Omitir**. Marca algunos o **Seleccionar todo** para gestionarlos de una vez. Si cambias de opinión, puedes **Deshacer** justo después. Si un proyecto reúne a varias personas de la otra parte, al añadirlo se crea un proyecto por cada una.

Un tablero nuevo, o uno sugerido que guardes, revisa todo tu historial una vez. Crea un proyecto por cada organización que encaje y coloca cada uno en una etapa. Mientras trabaja, el encabezado muestra «Revisando tu historial…»; después indica cuántos proyectos ha añadido y cuántos esperan que los revises. En un tablero solo para ti, los resultados solo se muestran a ti.

**Seguimientos…** en el menú **⋯** de un tablero permite hacer seguimientos automáticamente cuando alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** de cualquier proyecto, esté o no en un tablero, indica con palabras sencillas qué lo da por terminado y qué prueba lo demuestra: **Una página publicada** (The Machine abre el enlace de su mensaje y comprueba que la página enlaza contigo) o **Su mensaje**. Las revisiones sugieren una opción para los anuncios de socios.

Una revisión solo mueve un proyecto a la última etapa si encuentra esa prueba, enlazada en su página. Si el proyecto no está en ningún tablero, se marca como hecho. Puedes usar **Deshacer** en su menú **⋯**, en Cambios recientes.

Si más adelante cambias **Hecho cuando** y un proyecto terminado ya no cumple la nueva prueba, vuelve a abrirse; su tarea también se actualiza. También puedes marcarlo manualmente como **Hecho** o **Ganado**. La página muestra además qué lo está retrasando (ninguna respuesta en más de 10 días o una promesa vencida) y añade una tarea si no tiene ninguna. Tu Machine lo revisa cada día laborable, aunque no hayan llegado mensajes nuevos. No se envía nada sin que tú lo apruebes.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos de cada etapa y muestra cuánto se espera cerrar cada mes, según sus fechas de cierre. Los proyectos ganados, perdidos y estancados no cuentan como abiertos; el valor ganado este mes se muestra aparte.

Los valores se expresan en euros, salvo que hayas configurado otra moneda en tu Machine. Si filtras por **Propietario**, solo cuenta los proyectos tuyos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos. Primero se muestran los que tienen más proyectos tuyos. El encabezado indica de quién es el tablero y con quién lo comparte: con todo el equipo («Tablero de Ada, compartido con el equipo») o solo con los compañeros que haya elegido («Ada ha compartido este tablero contigo»).

Cada proyecto indica qué pasó más recientemente y en qué fecha: la última línea compartida con el equipo o, si es más reciente, el último cambio de etapa. En un tablero con proyectos de más de un compañero, la línea termina con el nombre de la persona a la que pertenece el proyecto («por Ada»).

El tablero de un compañero puede mostrar menos proyectos de los que esa persona ve: los proyectos que mantiene en privado o que incluyen una conversación personal nunca salen de su Machine. Las personas que son Personal para esa persona no aparecen en los proyectos que se comparten. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos solo ves tú. Esos proyectos llevan un candado.

**Míos**, **Me toca** y **Todo** permiten elegir qué muestra un tablero compartido y qué proyectos aparecen en la lista de Equipo. Míos muestra los proyectos en los que participas: un hilo, un proyecto del que eres responsable o una tarea tuya relacionada. Me toca muestra los que dependen de ti: un proyecto con una tarea abierta relacionada o un hilo cuyo mensaje más reciente te hayan enviado.

Cada proyecto aparece como en el tablero de quien lo tiene, en el mismo orden: organización, tiempo desde la última línea compartida, siguiente paso y «Sin respuesta en N días». No se muestra un siguiente paso ni un motivo que proceda de un mensaje que esa persona mantiene en privado. El resto de una etapa se pliega bajo **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, si un proyecto lleva el nombre del tablero, el nombre del tablero no se muestra («Anuncios: Acme» aparece como «Acme» en Anuncios).
