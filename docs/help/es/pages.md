---
title: Páginas
area: graph
summary: Páginas privadas que puedes crear a tu gusto con gente que conoces, tus tableros y tareas, datos de servicios conectados, tablas de tus mensajes y tus propias palabras.
covers: tab:pages
<<<<<<< HEAD
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_kept.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
=======
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/page_kept.py, machine/knowledge/page_work.py, machine/knowledge/page_fill.py, machine/knowledge/page_answer.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
>>>>>>> origin/main
order: 8
translated: 02eb3786e8234f4e
---
**Páginas** es una función experimental. Cuando está activada en tu Machine, aparece en la barra lateral. Las páginas son privadas.

## Crear una página

Elige **Nueva página**. Escribe en el campo de abajo qué quieres que muestre, en cualquier idioma, por ejemplo, «nuestra visibilidad en IA frente a dos competidores» o «una tabla de presupuestos para el jardín». También puedes empezar a escribir directamente. Puedes pedir una página en el chat de una tarea.

Tu Machine crea la mejor página posible a partir de lo que escribas y luego puedes corregirla. «Nuestros dos mayores competidores» se busca en los datos. Si te pregunta algo, responde en el mismo campo.

La página consulta primero lo que tu Machine guarda por su cuenta: tus tableros, proyectos, personas, organizaciones, cumpleaños, promesas, documentos compartidos, tareas, objetivos, rutinas y calendario. Solo busca en tus mensajes lo que no guarda por su cuenta.

Pregunta por personas u organizaciones y contará o enumerará a todas las que conoces: «mis contactos de LinkedIn por puesto», «empresas por sector», «con quién no he hablado en tres meses». Puede filtrar por puesto, organización, país, sector, etiqueta, aplicación, último contacto o el año en que conectaste.

Pide una sola respuesta y aparecerá destacada arriba, con las filas de las que sale debajo: «cuántos cumpleaños conozco», «qué semana tuve más reuniones», «cuándo es mi próximo vuelo», «cuánto nos saca nuestro mayor competidor». Tu Machine lo calcula a partir de esas filas, nunca se lo inventa.

Las facturas y otras cosas que encuentra en tus mensajes aparecen en una lista, cada una con su mensaje, pero no las suma ni las cuenta: si se dejara alguna, el total sería incorrecto. Si no puede calcular algo, la página te lo indica.

Menciona un proyecto, una etapa o una persona y solo aparecerá eso, junto con el total.

Pulsa un número para ver quién está incluido. También cuenta a quienes no conoce, así que los totales cuadran. Las listas muestran los primeros 30 resultados e indican cuántos hay en total, con **Mostrar todo**.

Di «quién avanza por el proceso de selección de testers» y encontrará el tablero adecuado, aunque tenga otro nombre. La página mostrará:

- cuántos proyectos hay en cada etapa y cuánto tiempo llevan ahí, de media
- quién cambió de etapa, de cuál a cuál y cuándo
- quién no cambió de etapa durante todo el periodo
- quién llegó a la última etapa, con su valor, o cuántos días tardó en un tablero sin valores

Si tienes más tableros, elige otro junto al periodo y toda la página se actualizará para mostrarlo. Si la página eligió su propio nombre, este cambiará también; el que le hayas puesto tú se mantendrá. El nombre de un proyecto abre el proyecto.

Lo que ya sabe aparece en la página de inmediato. Lo que tiene que buscar en tus mensajes, notas y reuniones tarda más: normalmente unos diez segundos, aunque a veces unos minutos. La página muestra enseguida su nombre y sus secciones, y cada una se completa en cuanto está lista. Encima del campo verás qué está haciendo, junto con **Detener**.

Puedes salir de la página, cerrar la aplicación o seguir editándola mientras tanto. Escribe otra cosa en el campo y también la tendrá en cuenta. En la lista, la página aparecerá como **Se está creando**. Recibirás una notificación cuando esté lista si no la estás viendo. Solo se crea una página a la vez.

Busca con tus palabras, con otras que significan lo mismo y en los demás idiomas en los que te escriben. Si pides algo como felicitaciones de cumpleaños, también cuenta cuántas llegaron por cada aplicación y a quién aún no has respondido: es decir, si contestaste en la misma conversación.

Antes de indicar que no encuentra algo, tu Machine vuelve a comprobar lo que guarda por su cuenta. Si puede haber más resultados de los que ha encontrado, la página te lo indica. **Volver a buscar** busca más, pero tarda más.

Debajo de cada tabla se indica cuántos mensajes ha leído y de qué fechas. Si se detiene antes de completar todas las secciones, conservará lo que haya encontrado y **Continuar** completará el resto. Si alcanzas el límite de tu plan de IA, esperará y continuará automáticamente más tarde. Los cambios que no requieren búsquedas seguirán funcionando.

El campo solo modifica la página. Si pides consejo o algo que hacer, como «envía esto por correo todos los lunes», te ofrecerá **Abrir en el chat**: creará una tarea nueva con tu frase, que no se ejecutará hasta que la añadas.

## Modificar la página

Escribe en el mismo campo qué quieres cambiar: «últimos 90 días», «pon la tabla primero», «quita las fuentes». También puedes hacerlo a mano:

- **Periodo**: elígelo debajo del nombre de la página. Un gráfico puede tener su propio periodo en el menú ⋯.
- **Comparar**: añade hasta tres competidores a un gráfico. Pulsa × para quitar uno.
- **⋯** en un bloque: arrástralo para moverlo o púlsalo para moverlo, cambiarle el nombre o quitarlo, o para mostrar un gráfico como tabla.
- **Tus propias palabras**: escribe debajo del último bloque. Las líneas que empiezan con un guion se convierten en una lista. **Añadir las pendientes a Tareas** en el menú ⋯ de la lista las convierte en tareas.
- **Tablas**: pulsa una celda de una tabla creada a partir de tus mensajes para corregirla. Tu versión se mantendrá.
- **Pedido**: di «ordenar por fecha». Primero aparecerán los elementos más recientes, o los más próximos si aún no ha llegado la fecha de todos. Di «primero los más antiguos» para invertir el orden.

**Marcas en respuestas de IA** y **Por modelo de IA** muestran el promedio del periodo que has elegido y si ha subido o bajado respecto al periodo anterior. Si no hay suficientes días para comparar de forma fiable, la celda lo indica. Si un servicio solo ofrece el dato más reciente por modelo de IA, solo se muestra ese.

Si no se puede hacer ningún cambio, el campo explica por qué: la página ya lo muestra, la página no puede hacerlo (e indica qué sí puede hacer) o no ha encontrado nada al respecto.

Puedes **Deshacer** cada cambio. Si en ese momento no puede interpretar lo que escribiste, no cambiará nada y el texto seguirá en el campo para que puedas intentarlo de nuevo.

## De dónde salen los datos

Tu Machine calcula lo que guarda por su cuenta a partir de tus datos cada vez que abres la página, sin IA. La IA solo ordena los puestos de trabajo, una vez por puesto y sin nombres, porque «Founder» y «Oprichter» son el mismo trabajo.

Los cambios en un tablero se conocen desde el primer movimiento que se guardó. La línea debajo del nombre de la página indica desde cuándo. Si el periodo empieza antes, no hay nada con qué comparar y solo se muestra lo que se guardó.

Los datos numéricos proceden de los servicios que has conectado, como Rankshift, Trakkr, Stripe o Salesforce, y se consultan cada vez que abres la página. Si un servicio solo repite los últimos datos, el gráfico termina en el último día en que hubo un cambio y lo indica. Las tablas se crean a partir de tus mensajes, notas y reuniones, y se encuentran por sus palabras y su significado.

Cada fila procede de mensajes que tu Machine puede volver a encontrar. Si un dato no aparece en ellos, no se incluye. Al abrir una página, se vuelve a consultar cualquier tabla de más de un día si sus mensajes han cambiado. Crear una página solo consulta datos: nunca envía, modifica ni abre nada más.

Pulsa la línea debajo del nombre de la página para ver las fuentes y cuándo se actualizaron por última vez. Nunca se usa el historial del navegador.

Mientras esté en marcha un [experimento](experiments.md) de un objetivo, la página también puede mostrar las preguntas que hace tu servicio de visibilidad en IA, empezando por las que menos te mencionan.

Si una página necesita un servicio que no has conectado, te dirá cuál. Conéctalo ahí y la página se completará automáticamente cuando termine la primera consulta.
