---
title: Experimentos
area: cards
summary: Prueba qué hace que te mencionen más en las respuestas de IA. The Machine encuentra los temas y escribe las páginas. Tú inicias cada prueba y te cuenta con sinceridad qué resultado ha dado.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 93c57416947f94d6
---
Un objetivo puede ejecutar experimentos: pruebas pequeñas para ver qué lo impulsa. Por ahora, solo funciona con un tipo de objetivo: conseguir que te mencionen más a menudo en las respuestas de asistentes de IA como ChatGPT, con [Rankshift](rankshift.md) o [Trakkr](trakkr.md) conectados.

Estamos probando los experimentos primero en unas pocas Machines, así que quizá todavía no los veas.

## Activarlos

En **Aprendido**, ve a **Objetivos**, pulsa **Editar** en un objetivo, marca **Ejecutar experimentos** y guarda los cambios. **IA que puede usar** determina cuánto puede usar de tu modelo de IA cada semana: **Un poco**, **Normal** o **Mucho**.

Más o menos una vez a la semana, revisa tus cifras para encontrar temas en los que mencionan a tus competidores y apenas te mencionan a ti. Cuando una prueba puede aportar información, aparece una tarea con las páginas que ha escrito, usando solo lo que dice tu propio sitio web.

## Iniciar una prueba

La tarea muestra toda la prueba: qué cambiaría, qué ha observado y cómo se evalúa. Los temas que tendrán una página se eligen al azar. Los demás se quedan como están para poder compararlos.

1. Abre cada página, pulsa **Copiar** y pégala en tu sitio web. También se copian sus encabezados y el texto en negrita.
2. Pulsa **Está activo**. Así empieza la medición. The Machine no publica las páginas por ti.

## Si tu sitio web está en GitHub

Si tienes GitHub conectado y usas Claude como IA en tu propio ordenador Linux, al pulsar **Editar** en el objetivo también te pedirá el **Repositorio de GitHub del sitio web**. Las nuevas pruebas añadirán el cambio al código de tu sitio web, listo para integrar.

Solo pueden cambiar archivos de páginas, como el texto, los estilos y las plantillas, nunca paquetes, scripts ni ajustes. No se leen los archivos que contienen claves.

**Código para** en la tarea muestra cada línea. **Integrar y empezar** crea una solicitud de integración con exactamente ese código y la integra cuando pasan las comprobaciones, según la configuración de tu repositorio. Si hace falta una revisión, espera a que se haga. Si tu repositorio usa una cola de integración, tendrás que integrar la solicitud tú. Si falla una comprobación, no se integra nada y una tarea explica el motivo.

El código se aplica sobre la versión más reciente de tu sitio web. Si entretanto se ha modificado, cambiado de nombre o eliminado uno de los mismos archivos, no se integra nada y aparece una nueva propuesta. En el raro caso de que ocurra justo durante la integración, una tarea te lo indica y no se mide nada.

La integración también publica el cambio, si tu repositorio funciona así. La medición empieza cuando GitHub indica que tu sitio web se ha actualizado o cuando pulsas **Está activo**.

## Apartar una prueba

**Sugerir otro** aparta la propuesta para dejar paso a otra. **No hace falta** la aparta definitivamente: la misma prueba no volverá a aparecer hasta que el objetivo o las cifras cambien de verdad. Las propuestas que no atiendas desaparecen al cabo de dos semanas.

Cada vez que se inicia una prueba, aparece en [Actividad](activity.md) y recibes un aviso, así que te enterarías si alguien iniciara una que tú no has iniciado.

## Resultados

Al cabo de seis semanas, una tarea te dice si ha funcionado, si no ha servido o si no se puede saber. Las dos primeras semanas no cuentan, porque primero tienen que encontrar la página. La prueba termina antes si los temas con una página nueva bajan claramente. **Lo que he aprendido** en el objetivo conserva todos los resultados, y la siguiente propuesta se basa en ellos.

Si hay pocos temas, puede ofrecerte una prueba más pequeña. Esa prueba puede indicar que tus temas han subido más que los demás, pero no que se deba a las páginas.

## Si no hay ninguna prueba

El objetivo indica el motivo: no hay nada conectado que mida esos datos, hay muy poco historial, sigues muy pocas preguntas o no encuentra el sitio web de tu marca. En ese caso, añade la dirección al objetivo. Si sigues muy pocas preguntas, **Preguntas que quieres seguir primero** te indica cuáles añadir en Rankshift o Trakkr.

## Pausar o detener

Pulsa **Pausar** en el objetivo para que no se inicie nada nuevo. Las pruebas en curso seguirán midiéndose. **Detener** termina una prueba. Si justo en ese momento se está integrando un cambio, te lo indicará, porque ya no se puede detener. Desmarca **Ejecutar experimentos** en **Editar** para terminarlos todos. También puedes hacerlo para desactivar los experimentos en un objetivo que aún no pueda ejecutar ninguno. En ese caso, no hay nada que pausar.

## Lo que no puede hacer

Un experimento no puede enviar ni gastar nada, solo integra el código que has aprobado y ningún otro modelo de IA o agente puede iniciarlo a través de The Machine. En tu propio ordenador hay una limitación: una acción normal de [Hazlo](do-it.md) o un traspaso a un agente de programación se ejecuta como tú, así que podría pulsar por ti, igual que ya podría modificar tus archivos. El aviso está ahí para que lo sepas.
