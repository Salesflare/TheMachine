---
title: Proyectos
area: graph
summary: Lo que pasa con tus proyectos, detectado en tus mensajes o añadido a mano, en tableros con etapas como los de un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: c7aba56e6076f28e
---
La Machine pone nombre a los proyectos según el tema de tus mensajes. Los mensajes que parecen relacionados aparecen como «probablemente forma parte». Si cambias el nombre de un proyecto por el de otro en su página, se unen; en cambio, **Editar** te avisa de que ese nombre ya está en uso. También puedes gestionarlos a mano, como los tratos de un CRM.

## Añadir un proyecto

**Nuevo proyecto** en la parte superior de un tablero, **+ Añadir** debajo de una etapa, **Nuevo proyecto** en la parte superior de la lista, **+** en la barra superior del móvil o desde la página de una persona o una organización.

Ponle un nombre, elige un tablero y una etapa (o **+ Nuevo tablero**: ponle un nombre, revisa las etapas que sugiere The Machine, quita alguna o añade las tuyas. Al guardar, el proyecto pasa a la primera etapa), una organización (busca en tu Graph o **Añadir** una nueva), un valor, una fecha de cierre prevista, personas y notas. Los proyectos que ya estén en tu Graph y tengan un nombre parecido aparecen primero.

## Editar, ganar o perder un proyecto

- **Editar** en la página de un proyecto o en su **⋯** en el tablero (o pulsa E) permite cambiar todo lo anterior. **Guardar** se activa cuando haces algún cambio. Si un proyecto no está en ningún tablero, aparece **Ponerlo en un tablero** en su página; si aún no tienes tableros, se crea uno.
- **Ganado** o **Perdido**, con el motivo, para un trato: un proyecto con un valor o una fecha de cierre prevista, o que esté en un tablero donde haya uno. Ganado lo mueve a la última etapa del tablero; Perdido, a Estancado o rechazado. Los demás proyectos terminan con **Hecho**. **Reabrir** deshace el cambio.
- **Archivar** lo quita del tablero y de las listas; un mensaje nuevo sobre el proyecto lo recupera.
- **Eliminar** lo borra definitivamente; sus mensajes y personas se conservan.

## Descripción

Una o dos frases debajo del nombre del proyecto que explican de qué va y en qué estado está. La Machine la redacta a partir de los mensajes, las tareas, las promesas, los datos y la etapa del proyecto, y la actualiza cuando algo cambia, por ejemplo, cuando llega un mensaje nuevo, cambia de etapa o se gana o se pierde. Si aún no hay nada concreto que decir, no muestra ninguna.

Puedes cambiarla en **Descripción**, dentro de **Editar** en el proyecto. A partir de ahí, es tuya: aparece «Editada por ti» y la Machine no la modifica. **Mantenerla al día**, debajo de la descripción o en **Editar**, vuelve a dejarla en manos de la Machine. Si la guardas vacía, no se muestra ninguna.

En un proyecto de trabajo compartido, tu equipo solo ve la descripción si también se ha compartido todo lo que se ha usado para redactarla. Los cambios que hagas tú solo los ves tú.

## Mover un proyecto

Arrástralo a cualquier otra columna para cambiarlo de etapa, incluso si está muy abajo en una lista larga. Si lo acercas al borde de un tablero que se desplaza en horizontal, el tablero se desplazará. En el móvil o con el teclado, usa **⋯** y **Mover a**. El proyecto se queda donde lo muevas hasta que un mensaje más reciente lo cambie de sitio.

**Etapas**, en la parte superior de un tablero, muestra solo las etapas que elijas para ese tablero. **Borrar** vuelve a mostrarlas todas.

Debajo de una etapa, «4 sin respuesta en más de 10 días»: tócalo para mostrar solo esos proyectos, tanto en el tablero como en la lista. Tócalo de nuevo para mostrarlos todos.

Cada tarjeta muestra el siguiente paso, el motivo y la fecha del cambio de etapa, y en una esquina cuánto tiempo ha pasado desde tu último contacto, como «3d» o «hoy». Si varios nombres empiezan igual, como «Venta: Acme», y Acme es la organización, se muestra «Acme».

Cuando se programa una llamada para el proyecto, su fecha sustituye al siguiente paso anterior. Después de la llamada, la Machine revisa sus notas y los mensajes más recientes para buscar el siguiente paso. El anterior deja de mostrarse mientras lo comprueba. Si mueves el proyecto tú, se mantiene la etapa que elegiste, y la comprobación aún puede actualizar el siguiente paso.

El recuento de mensajes sin respuesta empieza con el último mensaje que enviaste sobre el proyecto. Una respuesta más reciente lo reinicia.

## Dividir un proyecto

Si un proyecto reúne varias cosas, **Dividir…** en su **⋯** le pide a la Machine que cree de dos a cuatro proyectos, cada uno con un nombre, una frase que explique de qué va y una indicación de dónde van las conversaciones, las tareas y las personas. Todavía no cambia nada: puedes cambiarles el nombre, mover cualquier elemento a otra parte, dejarlo en el proyecto o quitarlo, y después confirmar.

Los proyectos nuevos se quedan en el mismo tablero y etapa, y se comparten con las mismas personas que el original, nunca con más. Después, la página indica en qué proyectos se ha dividido, con **Deshacer**, que lo restaura todo.

## Un proyecto por cada trabajo

Un proyecto representa un trabajo con las mismas personas o un mismo objetivo, como un trato con su socio y cliente, o una fiesta. Los mensajes del mismo tipo enviados a muchas personas distintas, como invitaciones, propuestas o candidaturas, no forman un solo proyecto: cada persona que responde tiene su propio proyecto, y los mensajes sin respuesta no se incluyen en ninguno.

La Machine no añade una conversación nueva a un proyecto que ya reúne varios contactos distintos que no tienen a nadie en común. Y cuando una comprobación asigna una conversación de correo o Slack a un proyecto nuevo, pero esa conversación ya está en un proyecto del tablero, se queda en ese proyecto: una conversación, una tarjeta. Las decisiones que tomes tú siempre prevalecen.

Si dos proyectos de un tablero parecen iguales, elige **Fusionar** o **Mantener ambos**. Al fusionarlos, se reúnen sus mensajes, personas, tareas y cambios de etapa. Se conserva la etapa que hayas elegido, si la hay, y el siguiente paso más reciente. **Deshacer** restaura los dos proyectos.

Si un proyecto ya reúne muchos contactos distintos, su página lo indica, por ejemplo: «Reúne 40 contactos distintos, 35 no han respondido». **Dividir…** propone crear un proyecto por cada contacto que haya respondido, añadirlo a su propio proyecto si ya tiene uno y quitar los mensajes sin respuesta. No se borra nada y **Deshacer** lo restaura. **Mantener como uno solo** lo deja tal como está.

## Tareas de un proyecto

Una tarea puede pertenecer a un solo proyecto. La Machine la asigna cuando su conversación o las personas relacionadas están en un único proyecto abierto, y el nombre del proyecto aparece debajo del título de la tarea. **Proyecto**, en **Detalles** de la tarea, o **Asignar a un proyecto** en el menú de comandos (Ctrl K), permite cambiar el proyecto o quitarlo. La elección se mantiene.

La página de un proyecto muestra sus tareas en **Tareas**, primero las que siguen abiertas, y el tablero indica cuántas hay abiertas. En **Documentos** aparecen los archivos y enlaces de sus mensajes, además de los documentos y notas que llevan su nombre o tratan sobre el proyecto ([Documentos](docs.md#on-people-and-projects)). Vincular una tarea a un proyecto compartido no comparte nada más: tu equipo solo ve lo que procede de mensajes compartidos.

Una vez a la semana, la Machine busca proyectos que llevan un tiempo inactivos: no hay novedades desde hace 10 días o más, no tienen tareas abiertas ni promesas pendientes. En un máximo de tres, añade una tarea con un siguiente paso concreto, como «Enviar a Sam el formulario de pedido firmado», vinculada al mensaje del que parte. Si no encuentra un paso claro, no añade ninguna. Si descartas una, no volverá a sugerir ese proyecto durante cuatro semanas.

Si el paso consiste en algo que te han pedido por escrito, como un plan o unas respuestas, aparece como **Preparada**; no se envía nada hasta que lo apruebes. El resto, como tomar una decisión o hacer algo en persona, depende de ti.

## Organización de un proyecto

Cada proyecto puede estar vinculado a una organización. La organización aparece en la página del proyecto, en la lista y en el tablero, con un enlace.

Si nadie ha elegido una organización, la Machine la asigna a partir de las personas del proyecto y sus mensajes, sin incluir a tus compañeros. Solo lo hace si está claro cuál es la otra parte: una dirección de correo personal, como Gmail, nunca cuenta, y los proyectos con varias empresas se quedan sin organización. El formulario del proyecto muestra entonces «Según las personas».

También espera a que hayas escrito a alguien de esa organización o te hayas reunido con esa persona, para que un correo de un desconocido nunca asigne su organización a un proyecto.

Después, una revisión comprueba si la organización encaja con el tema del proyecto: si solo es el lugar donde trabaja una de las personas, como la empresa de un amigo que participa en un concierto, se quita.

La organización que elijas en **Editar** siempre se mantiene, también cuando la quitas. **Misma organización que…** agrupa los proyectos de una organización, y **Separar** los vuelve a separar.

## Tableros

Proyectos del mismo tipo organizados por etapas, como un pipeline de ventas. **⋯** en un tablero: **Editar tablero** (nombre, etapas y proyectos que incluye), **Abrir en este tablero** y **Nuevo tablero**.

Las comprobaciones siguen añadiendo los proyectos que encajan y los colocan en una etapa. Si no están seguras, el tablero muestra «2 proyectos podrían encajar aquí»: **Añadir** u **Omitir**. Marca algunos o **Seleccionar todo** para gestionarlos de una vez. Si cambias de opinión, puedes **Deshacer** justo después. Si añades un proyecto que reúne a varias contrapartes, se convierte en un proyecto por cada una.

Un tablero nuevo, o uno sugerido que guardes, revisa todo tu historial una vez. Crea un proyecto por cada organización que encaje y lo coloca en una etapa. Mientras trabaja, el encabezado muestra «Revisando tu historial…»; después indica cuántos proyectos ha añadido y cuántos esperan a que los revises. En un tablero Solo para ti, solo tú ves lo que encuentra.

**Seguimientos…** en el **⋯** de un tablero hace seguimientos automáticamente cuando alguien no responde. Consulta [Seguimientos](follow-ups.md).

## Hecho cuando

**Hecho cuando**, en **Editar** de cualquier proyecto, esté o no en un tablero, indica con palabras sencillas qué lo completa y qué prueba lo demuestra: **Una página publicada** (The Machine abre el enlace del mensaje y comprueba que te mencione) o **Su mensaje**. Las comprobaciones sugieren una opción para los directorios de socios.

Una comprobación solo mueve un proyecto a la última etapa cuando encuentra esa prueba, que queda enlazada en su página. Si el proyecto no está en ningún tablero, se marca como hecho y aparece **Deshacer** en su **⋯**, dentro de Cambios recientes.

Si más adelante cambias **Hecho cuando** y un proyecto marcado como hecho ya no cumple la condición, se vuelve a abrir y su tarea se actualiza para reflejar la nueva condición. También puedes marcarlo como **Hecho** o **Ganado** a mano. La página también muestra qué lo frena (sin respuesta en más de 10 días o una promesa vencida) y añade una tarea para resolverlo si no tiene ninguna. La comprobación se hace cada día laborable, aunque no hayan llegado mensajes nuevos. No se envía nada sin tu aprobación.

## Pipeline

**Pipeline**, en la parte superior de un tablero, suma el valor de los proyectos abiertos por etapa y muestra cuánto se espera cerrar cada mes según las fechas de cierre. Los proyectos ganados, perdidos o estancados no se consideran abiertos; los que has ganado este mes se muestran aparte.

Los valores se expresan en euros, a menos que la Machine esté configurada con otra moneda. Si filtras por **Propietario**, solo cuenta los proyectos tuyos.

## Tablero de un compañero

En **Equipo**, los tableros que comparten tus compañeros aparecen junto a los tuyos, primero los que tienen más proyectos tuyos. El encabezado indica de quién es el tablero y con quién lo comparte: con todo el equipo («Tablero de Ada, compartido con el equipo») o solo con los compañeros que haya elegido («Ada ha compartido este tablero contigo»).

Cada proyecto indica lo último que ha pasado y su fecha: la línea más reciente compartida con el equipo o, si ocurrió después, el último cambio de etapa. En un tablero con proyectos de varios compañeros, la línea termina con el nombre de su responsable («por Ada»).

Un tablero de un compañero puede mostrar menos proyectos de los que ve esa persona: los proyectos que haya mantenido privados o que incluyan una conversación personal nunca salen de su Machine. Las personas que sean personales para ese compañero tampoco aparecen en los proyectos que comparte. En tu propio tablero, el encabezado indica «Compartido con el equipo» y cuántos proyectos siguen siendo privados; esos proyectos tienen un candado.

**Míos**, **Me toca** y **Todo** permiten elegir qué muestra un tablero compartido y qué proyectos aparecen con él en la lista de Equipo. Míos muestra los proyectos en los que participas: porque estás en una conversación, eres responsable del proyecto o tienes una tarea relacionada. Me toca muestra los que esperan algo de ti: una tarea abierta relacionada con el proyecto o una conversación cuyo mensaje más reciente te hayan enviado a ti.

Cada proyecto aparece como en el tablero de su propietario y en el mismo orden: su organización, cuánto tiempo ha pasado desde la última línea compartida, el siguiente paso y «Sin respuesta en N días». No se muestra el siguiente paso ni el motivo si procede de un mensaje que solo ve esa persona. El resto de una etapa se oculta en **Mostrar N más**. Nada de esto cambia lo que se comparte.

En cualquier tablero, si un proyecto lleva el nombre del tablero, no se muestra el nombre del tablero («Anuncios: Acme» aparece como «Acme» en Anuncios).
