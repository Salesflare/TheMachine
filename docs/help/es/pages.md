---
title: Páginas
area: graph
summary: Páginas privadas que configuras a tu manera, con tus tableros, tareas y calendario, los datos de tus servicios conectados, tablas creadas a partir de tus mensajes y tus propias palabras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: c1d0540d73075552
---
**Páginas** es un experimento. Cuando está activada en tu Machine, aparece en la barra lateral. Las páginas son privadas.

## Crea una página

Elige **Nueva página**. Escribe en el campo de abajo qué quieres que muestre, en cualquier idioma, como «nuestra visibilidad en IA frente a dos competidores» o «una tabla con los presupuestos para el jardín». También puedes empezar a escribir. Puedes pedir una página en el chat de una tarea.

Tu Machine crea la mejor página que puede a partir de lo que le digas, y luego puedes ajustarla. Busca «nuestros dos mayores competidores» en los datos. Si te hace alguna pregunta, respóndela en el mismo campo.

La página consulta primero lo que tu Machine guarda por su cuenta: tus tableros, proyectos, personas, tareas, objetivos, rutinas y calendario. Di «quién avanza por el proceso de pruebas» y encontrará el tablero adecuado, aunque su nombre diga lo mismo con otras palabras. La página mostrará:

- cuántos proyectos hay en cada etapa y cuánto tiempo llevan ahí de media
- quién ha avanzado, desde qué etapa hasta cuál y cuándo
- quién no ha avanzado en todo el periodo
- quién ha llegado a la última etapa y cuántos días ha tardado

Si tienes más tableros, elige otro junto al periodo y toda la página se centrará en ese tablero. Si la página le puso nombre, este cambiará; si se lo pusiste tú, se mantendrá. Al abrir el nombre de un proyecto, se abre el proyecto.

La información que ya conoce aparece enseguida en la página. Lo que tiene que buscar en tus mensajes, notas y reuniones puede tardar unos minutos. El nombre y las secciones de la página aparecen enseguida, y cada sección se completa en cuanto está lista. Encima del campo puedes ver qué está haciendo y **Detener**.

Puedes salir de la página, cerrar la app o seguir modificándola mientras tanto. Si escribes otra cosa en el campo, también la tendrá en cuenta. En la lista, la página indica **Se está creando** y, cuando esté lista, recibirás una notificación si no la estás viendo. Solo se crea una página a la vez.

Si no encuentra algo, la página te indica qué falta. También te avisa si puede haber más información de la que ha encontrado. Debajo de cada tabla indica cuántos mensajes ha leído y de qué fechas. Si se detiene antes de completar todas las secciones, conserva lo que ha encontrado y **Continuar** completa el resto. Al alcanzar el límite de tu plan de IA, espera y continúa automáticamente más tarde. Los cambios que no requieren búsquedas siguen funcionando.

El campo solo sirve para cambiar la página. Si pides consejo o algo que hacer, como «envía esto por correo todos los lunes», te ofrece **Abrir en el chat**: crea una tarea nueva con tu frase ya escrita, que no se pone en marcha hasta que la añades.

## Cámbiala

Escribe en el mismo campo qué quieres cambiar: «últimos 90 días», «pon la tabla primero», «quita las fuentes». También puedes hacerlo a mano:

- **Periodo**: selecciónalo debajo del nombre de la página. Los gráficos pueden tener su propio periodo, en el menú ⋯.
- **Comparar**: añade hasta tres competidores a un gráfico. × quita uno.
- **⋯** en un bloque: arrástralo para moverlo o tócalo para moverlo, cambiarle el nombre o quitarlo, o para mostrar un gráfico como tabla.
- **Tus propias palabras**: escribe debajo del último bloque. Las líneas que empiezan con un guion se convierten en una lista. **Añadir las pendientes a Tareas**, en el menú ⋯ de la lista, crea tareas a partir de ella.
- **Tablas**: toca una celda de una tabla creada a partir de tus mensajes para corregirla. Tu versión se mantiene.
- **Orden**: di «ordenar por fecha». Primero aparecen las fechas más recientes o, si todo está por venir, las más próximas. Di «primero las más antiguas» para invertir el orden.

**Marcas en respuestas de IA** y **Por modelo de IA** muestran la media del periodo que has elegido y si ha subido o bajado respecto al periodo anterior. Si no hay suficientes días para comparar de forma fiable, la celda lo indica. Si un servicio solo da el dato más reciente de cada modelo de IA, solo muestra ese dato.

Si no cambia nada, el campo te explica por qué: la página ya muestra esa información, no puede hacerlo (y te dice qué sí puede hacer) o no ha encontrado información al respecto.

Todos los cambios tienen la opción **Deshacer**. Si no entiende tu frase en ese momento, no cambia nada y la frase se queda en el campo para que puedas probar de nuevo.

## De dónde salen los datos

Los datos que tu Machine guarda por su cuenta se calculan cada vez que abres la página, sin IA. Los cambios en un tablero se conocen desde el primero que se guardó: la línea debajo del nombre de la página indica desde cuándo. Si el periodo se remonta más atrás, no hay datos con los que comparar, así que solo se muestra lo que se guardó.

Los datos vienen de los servicios que has conectado, como Rankshift, Trakkr, Stripe o Salesforce, y se consultan cada vez que abres la página. Las tablas se crean a partir de tus mensajes, notas y reuniones, mediante búsquedas por palabras y por significado.

Cada fila se basa en mensajes que tu Machine puede volver a encontrar. Si una cifra no aparece en ellos, se omite. Al abrir una página, se vuelve a consultar una tabla de más de un día si sus mensajes han cambiado. Al crear una página, solo se leen datos: no se envía, se cambia ni se abre nada más.

Toca la línea debajo del nombre de la página para ver las fuentes y cuándo se actualizaron. El historial de navegación nunca se usa.

Mientras hay [experimentos](experiments.md) en curso para un objetivo, una página también puede mostrar las preguntas que hace tu servicio de visibilidad en IA, empezando por las que menos te mencionan.

Si una página necesita un servicio que no has conectado, te indica cuál. Conéctalo desde ahí y la página se completará automáticamente cuando termine la primera consulta.
