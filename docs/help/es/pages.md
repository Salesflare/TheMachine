---
title: Páginas
area: graph
summary: Páginas privadas que puedes personalizar, con cifras de tus servicios conectados, tablas de tus mensajes y tus propias palabras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 67af98d20f3097e8
---
**Páginas** es un experimento. Cuando está activado para tu Machine, aparece en la barra lateral. Las páginas son privadas.

## Crear una página

Elige **Nueva página**. En el campo de abajo, escribe qué quieres que muestre, en cualquier idioma, como «nuestra visibilidad en IA frente a dos competidores» o «una tabla con los presupuestos del jardín». También puedes empezar a escribir. Puedes pedir una página en el chat de una tarea.

Tu Machine crea la mejor página que puede con esa información, y luego puedes corregirla. «Nuestros dos mayores competidores» se busca entre las cifras. Si te hace una pregunta, respóndela en el mismo campo.

El campo solo modifica la página. Si pides consejo o algo que haya que hacer, como «envía esto por correo todos los lunes», te ofrece **Abrir en el chat**: una nueva tarea con tu frase ya escrita, que no se crea hasta que la añadas.

## Cambiar la página

Escribe en el mismo campo qué quieres cambiar: «últimos 90 días», «pon la tabla primero», «quita las fuentes». También puedes hacerlo a mano:

- **Periodo**: elígelo debajo del nombre de la página. Los gráficos pueden tener su propio periodo, en el menú ⋯.
- **Comparar**: añade hasta tres competidores a un gráfico. Pulsa × para quitar uno.
- **⋯** en un bloque: arrástralo para moverlo, o tócalo para moverlo, cambiarle el nombre o eliminarlo, o para ver un gráfico como tabla.
- **Tus propias palabras**: escribe debajo del último bloque. Las líneas que empiezan con un guion se convierten en una lista. **Añadir las pendientes a Tareas**, en el menú ⋯ de la lista, crea tareas a partir de ellas.
- **Tablas**: toca una celda de una tabla creada a partir de tus mensajes para corregirla. Tu versión se conserva.
- **Orden**: di «ordena por fecha». Lo más reciente aparece primero, o lo más próximo si todo está pendiente. Di «primero los más antiguos» para invertir el orden.

Cada cambio tiene **Deshacer**. Si algo tarda demasiado o falla, no se cambia nada y tu frase se queda en el campo para que puedas volver a intentarlo.

## De dónde salen los datos

Las cifras proceden de los servicios que has conectado, como Rankshift, Trakkr, Stripe o Salesforce, y se consultan cada vez que abres la página. Las tablas se crean a partir de tus mensajes y reuniones, que se localizan por sus palabras y por su significado, y se vuelven a consultar cuando esos mensajes cambian.

Toca la línea debajo del nombre de la página para ver sus fuentes y lo recientes que son. Nunca se usa el historial de tu navegador.

Mientras se ejecutan [experimentos](experiments.md) de un objetivo, una página también puede mostrar las preguntas que hace tu servicio de visibilidad en IA, empezando por las que menos te mencionan.

Si una página necesita un servicio que aún no has conectado, te indica cuál. Conéctalo desde ahí y la página se completará automáticamente cuando termine la primera consulta.
