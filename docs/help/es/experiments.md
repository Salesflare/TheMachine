---
title: Experimentos
area: cards
summary: Comprueba qué hace que aparezcas más en las respuestas de la IA. The Machine encuentra los temas y redacta las páginas. Tú inicias cada prueba y te cuenta con sinceridad qué resultados ha dado.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 88d588fcb945aa4b
---
Un objetivo puede ejecutar experimentos: pequeñas pruebas para ver qué funciona. Por ahora, solo están disponibles para un tipo de objetivo: aparecer más a menudo en las respuestas de asistentes de IA como ChatGPT, con [Rankshift](rankshift.md) o [Trakkr](trakkr.md) conectados.

Estamos probando los experimentos primero en unas pocas Machines, así que puede que aún no los veas.

## Activarlos

En **Aprendido**, **Objetivos**, pulsa **Editar** en un objetivo, marca **Ejecutar experimentos** y guarda los cambios. **IA que puede usar** determina cuánto puede usar de tu modelo de IA cada semana: **Un poco**, **Normal** o **Mucho**.

Más o menos una vez por semana, revisa tus cifras para encontrar temas en los que se menciona a la competencia, pero apenas a ti. Cuando una prueba puede darte información útil, te propone una tarea con las páginas que ha redactado, basándose únicamente en lo que dice tu propio sitio web.

## Iniciar una prueba

La tarea muestra toda la prueba: qué cambiaría, qué ha observado y cómo se evalúa. Los temas para los que se creará una página se eligen al azar. Los demás se mantienen igual para poder compararlos.

1. Abre cada página, pulsa **Copiar** y pégala en tu sitio web. Se conservan los encabezados y el texto en negrita.
2. Pulsa **Está activo**. Así empieza la medición. The Machine no publica ni envía nada.

**Sugerir otro** la descarta para proponerte otra prueba. **No hace falta** la descarta definitivamente: no volverá a proponerte la misma prueba hasta que el objetivo o las cifras cambien de verdad. Las propuestas que no atiendas desaparecen al cabo de dos semanas.

Cada vez que inicias una prueba, aparece en [Actividad](activity.md) y recibes una notificación. Así te enterarías si se inicia una prueba que no has empezado tú.

## Resultados

Al cabo de seis semanas, una tarea te indica si la prueba ha funcionado, no ha servido de ayuda o no se puede determinar. Las dos primeras semanas no cuentan, porque primero tienen que encontrar la página. La prueba termina antes si las cifras de los temas con una página nueva bajan claramente. **Lo que he aprendido** en el objetivo conserva todos los resultados, y las propuestas siguientes se basan en ellos.

Si hay pocos temas, puede proponerte una prueba más pequeña. En ese caso, puede decir que tus temas han subido más que los demás, pero nunca que las páginas hayan sido la causa.

## Si no hay ninguna prueba

El objetivo te explica por qué: no hay nada conectado que mida esos resultados, hay muy poco historial, sigues muy pocas preguntas o no encuentra el sitio web de tu marca. En ese caso, añade la dirección al objetivo. Si sigues muy pocas preguntas, **Preguntas que quieres seguir primero** te indica cuáles añadir en Rankshift o Trakkr.

## Pausar o detener

Pulsa **Pausar** en el objetivo para que no se inicien pruebas nuevas. Las que estén en marcha seguirán midiéndose. **Detener** pone fin a una prueba. Desmarca **Ejecutar experimentos** en **Editar** para poner fin a todas. También puedes desactivarlo así en un objetivo que todavía no pueda ejecutar pruebas: no hay nada que pausar.

## Lo que no puede hacer

Un experimento no puede enviar, publicar, combinar ni gastar nada, y ninguna otra IA o agente puede iniciarlo a través de The Machine. Hay un límite si usas tu propio ordenador: una tarea normal de [Hazlo](do-it.md) o un traspaso a un agente de programación se ejecuta como tú, así que podría pulsar botones en tu nombre, igual que ya puede modificar tus archivos. La notificación te avisa de eso.
