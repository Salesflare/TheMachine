---
title: Páginas
area: graph
summary: Páginas privadas que puedes personalizar, con datos de tus servicios conectados, tablas de tus mensajes y tus propias palabras.
covers: tab:pages
code: living_pages.py, machine/knowledge/page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: b911cf9fc515536a
---
**Páginas** es un experimento. Cuando está activado en tu Machine, aparece en la barra lateral. Las páginas son privadas.

## Crear una página

Elige **Nueva página**. Escribe en el campo de abajo qué quieres que muestre, en cualquier idioma, como «nuestra visibilidad de IA frente a dos competidores» o «una tabla de los presupuestos de jardinería». También puedes empezar a escribir. Puedes pedir una página en el chat de una tarea.

Tu Machine crea la mejor página que puede con esa información, y luego puedes corregirla. Busca «nuestros dos mayores competidores» entre los datos. Si te hace una pregunta, respóndele en el mismo campo.

El campo solo modifica la página. Para pedir consejo o algo que hacer, como «envía esto por correo todos los lunes», te ofrece **Abrir en el chat**: crea una tarea con tu frase ya escrita, que no se envía a ningún sitio hasta que la añadas.

## Cambiar la página

Escribe en el mismo campo qué quieres cambiar: «últimos 90 días», «pon la tabla primero», «quita las fuentes». También puedes hacerlo a mano:

- **Periodo**: selecciónalo debajo del nombre de la página. Los gráficos pueden tener su propio periodo, en el menú ⋯.
- **Comparar**: añade hasta tres competidores a un gráfico. Pulsa × para quitar uno.
- **⋯** en un bloque: arrástralo para moverlo o tócalo para moverlo, cambiarle el nombre o eliminarlo, o para mostrar un gráfico como tabla.
- **Tus propias palabras**: escribe debajo del último bloque. Las líneas que empiezan con un guion se convierten en una lista. **Añadir las pendientes a Tareas**, en el menú ⋯ de la lista, crea tareas a partir de sus elementos.
- **Tablas**: toca una celda de una tabla creada a partir de tus mensajes para corregirla. Tu versión se conserva.
- **Orden**: di «ordena por fecha». Lo más reciente aparece primero, o lo más próximo si todo está por venir. Di «primero lo más antiguo» para cambiar el orden.

Puedes **Deshacer** cada cambio. Si algo tarda demasiado o falla, no se cambia nada y tu frase permanece en el campo para que puedas volver a intentarlo.

## De dónde salen los datos

Los datos proceden de los servicios que has conectado, como Rankshift, Trakkr, Stripe o Salesforce, y se consultan cada vez que abres la página. Las tablas se crean a partir de tus mensajes y reuniones, que se buscan por las palabras que contienen y por su significado. Se vuelven a consultar cuando esos mensajes cambian.

Toca la línea debajo del nombre de la página para ver las fuentes y cuándo se actualizaron. Nunca se usa el historial de navegación.

Mientras se ejecutan [experimentos](experiments.md) de un objetivo, la página también puede mostrar las preguntas que hace tu servicio de visibilidad de IA, empezando por las que menos te mencionan.

Si una página necesita un servicio que no has conectado, te indica cuál. Conéctalo ahí y la página se completa automáticamente cuando termina la primera consulta.
