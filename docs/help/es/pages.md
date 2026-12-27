---
title: Páginas
area: graph
summary: Páginas privadas que puedes crear a tu manera, con tus tableros, tareas y calendario, las cifras de tus servicios conectados, tablas de tus mensajes y tus propias palabras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 8f409055170ae96b
---
**Páginas** es una función experimental. Cuando está activada en tu Machine, aparece en la barra lateral. Las páginas son privadas.

## Crea una página

Elige **Nueva página**. Escribe en el campo de abajo qué quieres que muestre, en cualquier idioma, por ejemplo: «nuestra visibilidad en IA frente a dos competidores» o «una tabla con los presupuestos para el jardín». También puedes empezar a escribir. Además, puedes pedir una página en el chat de una tarea.

Tu Machine creará la mejor página posible a partir de lo que escribas, y luego podrás corregirla. «Nuestros dos mayores competidores» se busca en las métricas. Si te hace alguna pregunta, respóndela en el mismo campo.

Primero, la página consulta lo que tu Machine guarda por sí misma: tus tableros, proyectos, personas, tareas, objetivos, rutinas y calendario. Di «quién avanza por el proceso de pruebas» y encontrará el tablero adecuado, aunque su nombre use otras palabras. La página mostrará:

- cuántos proyectos hay en cada etapa y cuánto tiempo llevan ahí, de media
- quién ha avanzado, de qué etapa a cuál y cuándo
- quién no ha avanzado en todo el periodo
- quién ha llegado a la última etapa y cuántos días ha tardado

Si tienes más tableros, elige otro junto al periodo y toda la página se centrará en ese tablero. El nombre que la página se asigna puede cambiar; el que le pongas tú se mantiene. Al abrir el nombre de un proyecto, se abre el proyecto.

El campo solo sirve para cambiar la página. Si pides consejo o algo que hacer, como «envía esto por correo todos los lunes», te ofrecerá **Abrir en el chat**: una tarea nueva con tu frase ya escrita, que no se crea hasta que la añadas.

## Cámbiala

Escribe en el mismo campo qué quieres cambiar: «últimos 90 días», «pon la tabla primero» o «quita las fuentes». También puedes hacerlo a mano:

- **Periodo**: selecciónalo debajo del nombre de la página. Los gráficos pueden tener su propio periodo, en el menú ⋯.
- **Comparar**: añade hasta tres competidores a un gráfico. Pulsa × para quitar uno.
- **⋯** en un bloque: arrástralo para moverlo o púlsalo para moverlo, cambiarle el nombre o quitarlo, o para mostrar un gráfico como tabla.
- **Tus propias palabras**: escribe debajo del último bloque. Las líneas que empiezan con un guion se convierten en una lista. **Añadir las pendientes a Tareas**, en el menú ⋯ de la lista, crea tareas a partir de ella.
- **Tablas**: pulsa una celda de una tabla creada a partir de tus mensajes para corregirla. Tu versión se conserva.
- **Orden**: di «ordena por fecha». Primero aparecerán las fechas más recientes o las más próximas si todo está pendiente. Di «primero las más antiguas» para invertir el orden.

**Marcas en respuestas de IA** y **Por modelo de IA** muestran la media del periodo que has elegido y si ha subido o bajado respecto al periodo anterior. Si no hay suficientes días para hacer una comparación justa, la celda lo indica. Si un servicio solo ofrece la cifra más reciente por modelo de IA, solo se muestra esa cifra.

Si no se aplica ningún cambio, el campo explica por qué: la página ya lo muestra, la página no puede hacerlo (y qué sí puede hacer) o no ha encontrado información al respecto.

Puedes **Deshacer** cualquier cambio. Si algo tarda demasiado o falla, no se aplica ningún cambio y tu frase se queda en el campo para que puedas volver a intentarlo.

## De dónde salen los datos

Los datos que tu Machine guarda por sí misma se calculan a partir de tus propios datos cada vez que abres la página, sin IA. Los movimientos en un tablero se conocen desde el primero que se guardó. La línea debajo del nombre de la página indica desde cuándo. Si el periodo empieza antes, no hay nada con lo que comparar, así que solo se muestra lo que se guardó.

Las cifras proceden de los servicios que has conectado, como Rankshift, Trakkr, Stripe o Salesforce, y se consultan cada vez que abres la página. Las tablas se crean a partir de tus mensajes y reuniones. Se encuentran por las palabras y por el significado, y se vuelven a consultar cuando esos mensajes cambian.

Pulsa la línea debajo del nombre de la página para ver sus fuentes y cuándo se actualizaron. Nunca se usa el historial de navegación.

Mientras un objetivo ejecuta [experimentos](experiments.md), la página también puede mostrar las preguntas que hace tu servicio de visibilidad en IA, empezando por las que menos te mencionan.

Si una página necesita un servicio que no has conectado, te dirá cuál. Conéctalo desde ahí y la página se completará automáticamente cuando termine la primera consulta.
