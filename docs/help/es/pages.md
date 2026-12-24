---
title: Páginas
area: graph
summary: Páginas privadas que puedes crear a tu manera, con datos de tus servicios conectados, tablas de tus mensajes y tus propias palabras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: a228efed028a52be
---
**Páginas** es una función experimental. Cuando está activada para tu Machine, aparece en la barra lateral. Las páginas son privadas.

## Crear una página

Elige **Nueva página**. En el campo de abajo, escribe qué quieres que muestre, en cualquier idioma, como «nuestra visibilidad en IA frente a dos competidores» o «una tabla de presupuestos para el jardín». También puedes empezar a escribir directamente. Además, puedes pedir una página en el chat de una tarea.

Tu Machine crea la mejor página posible a partir de lo que escribas, y luego puedes corregirla. Por ejemplo, busca «nuestros dos mayores competidores» entre las cifras. Si te hace una pregunta, respóndela en el mismo campo.

El campo solo sirve para cambiar la página. Si quieres consejos o pedir algo como «envía esto por correo todos los lunes», te ofrece **Abrir en el chat**: crea una tarea nueva con tu frase ya escrita, que no se crea hasta que la añadas.

## Cambiar la página

Escribe lo que quieres cambiar en el mismo campo: «últimos 90 días», «pon la tabla primero», «quita las fuentes». También puedes hacerlo a mano:

- **Periodo**: selecciónalo debajo del nombre de la página. Los gráficos pueden tener su propio periodo, en el menú ⋯.
- **Comparar**: añade hasta tres competidores a un gráfico. Pulsa × para quitar uno.
- **⋯** en un bloque: arrástralo para moverlo o púlsalo para moverlo, cambiarle el nombre o quitarlo, o para mostrar un gráfico como tabla.
- **Tus propias palabras**: escribe debajo del último bloque. Las líneas que empiezan con un guion forman una lista. **Añadir las pendientes a Tareas**, en el menú ⋯ de la lista, las convierte en tareas.
- **Tablas**: pulsa una celda de una tabla creada a partir de tus mensajes para corregirla. Tu versión se conserva.
- **Orden**: di «ordenar por fecha». Lo más reciente aparece primero, o lo más próximo si todo está aún por llegar. Di «primero lo más antiguo» para invertir el orden.

Puedes deshacer todos los cambios con **Deshacer**. Si algo tarda demasiado o falla, no se cambia nada y tu frase sigue en el campo para que puedas volver a intentarlo.

## De dónde salen los datos

Las cifras proceden de los servicios que has conectado, como Rankshift, Trakkr, Stripe o Salesforce, y se consultan cada vez que abres la página. Las tablas se crean a partir de tus mensajes y reuniones, que se encuentran por las palabras que contienen y por su significado. Se vuelven a consultar cuando cambian esos mensajes.

Pulsa la línea debajo del nombre de la página para ver las fuentes y cuándo se actualizaron. Nunca se usa el historial de tu navegador.

Mientras un objetivo ejecuta [experimentos](experiments.md), una página también puede mostrar las preguntas que hace tu servicio de visibilidad en IA, primero las que menos te mencionan.

Si una página necesita un servicio que no has conectado, te indica cuál. Conéctalo desde ahí y la página se completará automáticamente cuando termine la primera consulta.
