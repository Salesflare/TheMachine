---
title: Experimentos
area: cards
summary: Comprueba qué hace que te mencionen más en las respuestas de IA. The Machine encuentra los temas y redacta las páginas. Tú empiezas cada prueba y te cuenta con sinceridad qué resultado ha dado.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
translated: c2e117f1fb039430
---
Un objetivo puede ejecutar experimentos: pequeñas pruebas para ver qué lo impulsa. De momento, solo funciona con un tipo de objetivo: conseguir que te mencionen más a menudo en las respuestas de asistentes de IA como ChatGPT, con [Rankshift](rankshift.md) o [Trakkr](trakkr.md) conectados.

Primero se están probando los experimentos en unas pocas Machines, así que puede que todavía no los veas.

## Activarlos

En **Aprendizaje**, abre **Lo que he aprendido**. En **Objetivos**, pulsa **Editar** en un objetivo, marca **Ejecutar experimentos** y guarda. **IA que puede usar** indica cuánto puede usar de tu modelo de IA cada semana: **Un poco**, **Normal** o **Mucho**.

Más o menos una vez a la semana, analiza tus cifras para encontrar temas en los que mencionan a la competencia y apenas te mencionan. Cuando una prueba puede aportar información, aparece una tarea con las páginas que ha redactado, basándose únicamente en lo que dice tu propio sitio web.

## Empezar una prueba

La tarea muestra la prueba completa: qué cambiaría, qué ha observado y cómo se evalúa. Los temas que tendrán una página nueva se eligen al azar. Los demás se quedan como están para poder compararlos.

1. Abre cada página, pulsa **Copiar** y pégala en tu sitio web. También se conservarán los encabezados y el texto en negrita.
2. Pulsa **Está activo**. Eso solo inicia la medición. The Machine no publica las páginas por ti.

## Si tu sitio web está en GitHub

Si tienes GitHub conectado y usas Claude como IA en tu propio ordenador Linux, al pulsar **Editar** en el objetivo también se te pedirá el **Repositorio de GitHub del sitio web**. Las pruebas nuevas incluirán el cambio en el código de tu sitio web, listo para fusionar.

Solo pueden cambiar archivos de páginas, como texto, estilos y plantillas, nunca paquetes, scripts ni ajustes. No se leen los archivos que contienen claves.

**Código para** en la tarea muestra todas las líneas. **Fusionar y empezar** crea una solicitud de cambios con ese código exacto y la integra cuando pasan las comprobaciones, según lo permita tu repositorio. Si hace falta una revisión, espera a que se complete. Si tu repositorio usa una cola de fusión, tienes que fusionar tú la solicitud de cambios. Si falla una comprobación, no se integra nada y una tarea explica el motivo.

El código se aplica sobre la versión más reciente de tu sitio web. Si entretanto se modifica, se cambia de nombre o se elimina uno de los mismos archivos, no se integra nada y se prepara una nueva propuesta. En el caso poco frecuente de que eso ocurra justo en el momento de la integración, una tarea te lo indica y no se mide nada.

Al fusionar el cambio también se publica, si tu repositorio lo hace. La medición empieza cuando GitHub indica que tu sitio web está actualizado o cuando pulsas **Está activo**.

## Apartar una propuesta

**Sugerir otro** aparta la propuesta para ofrecerte otra. **No hace falta** la aparta definitivamente: la misma prueba no volverá a aparecer hasta que cambie de verdad el objetivo o las cifras. Las propuestas que no atiendas desaparecen al cabo de dos semanas.

Cada vez que se inicia una prueba, aparece en [Actividad](activity.md) y recibes un aviso, así que te enterarías si alguien iniciara una sin que tú lo hicieras.

## Resultados

Al cabo de seis semanas, una tarea te indica si la prueba ha funcionado, no ha servido de ayuda o no se puede saber. Las dos primeras semanas no cuentan, porque antes hay que encontrar la página. La prueba termina antes si las cifras de los temas con una página nueva bajan claramente. **Lo que he aprendido** en el objetivo conserva todos los resultados, y la siguiente propuesta se basa en ellos.

Si hay pocos temas, puede ofrecerte una prueba más pequeña. Esa prueba puede indicar que tus temas han subido más que los demás, pero no que las páginas hayan sido la causa.

## Si no hay ninguna prueba

El objetivo indica el motivo: no hay nada conectado que lo mida, hay muy poco historial, sigues muy pocas preguntas o no encuentra el sitio web de tu marca. En ese caso, añade la dirección al objetivo. Si hay muy pocas preguntas, **Preguntas que quieres seguir primero** te indica cuáles puedes añadir en Rankshift o Trakkr.

## Pausar o detener

Al pulsar **Pausar** en el objetivo, no se inician pruebas nuevas, pero las que ya están en marcha siguen midiéndose. **Detener** pone fin a una prueba. Si justo en ese momento se está integrando un cambio, te lo indica porque ya no se puede detener. Desmarca **Ejecutar experimentos** en **Editar** para poner fin a todos los experimentos. También puedes hacerlo para desactivarlos en un objetivo que aún no pueda ejecutar ninguno: en ese caso no hay nada que pausar.

## Lo que no puede hacer

Un experimento no puede enviar ni gastar nada. Solo integra el código que has aprobado, y ninguna otra IA ni agente puede iniciar uno a través de The Machine. En tu propio ordenador hay una limitación: una acción normal de [Hazlo](do-it.md) o un traspaso a un agente de programación se ejecuta como tú, así que podría pulsar por ti, igual que ya podría modificar tus archivos. El aviso está ahí para que lo sepas.
