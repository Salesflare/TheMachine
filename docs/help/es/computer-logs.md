---
title: Problemas en tu ordenador
area: troubleshooting
summary: Tu Machine lee los registros de su propio ordenador y te avisa de los problemas reales, con la causa y una solución. Una solución solo se ejecuta cuando pulsas **Hazlo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 4db69f6f57a21bea
---
## Qué lee

En Linux con systemd, tu Machine lee el registro de tu propia sesión de usuario: tus propios servicios y los informes de fallos de tus programas. En Omarchy también comprueba Hyprland y la barra. Nunca lee el registro de todo el sistema ni pide más permisos.

Lee qué servicio se ha detenido, cómo ha terminado y qué programa ha fallado. Nunca lee el contenido de las líneas del registro, así que el texto de los registros no se guarda ni sale de tu ordenador.

## Qué cuenta como problema

Un servicio que no para de reiniciarse, uno que ha fallado varias veces en un día o sigue detenido, uno que se ha quedado sin memoria y un programa que ha fallado. En Omarchy también cuentan los fallos de Hyprland o de la barra, y los errores en los ajustes de Hyprland.

Un solo reinicio o un único fallo son normales y no generan avisos. Tampoco los genera un servicio que haya fallado unas cuantas veces o se haya quedado sin memoria, pero luego haya vuelto a funcionar con normalidad, como uno que se haya detenido al perder la conexión de red y se haya recuperado. Lo mismo ocurre con un servicio fallido que nadie intente iniciar: uno que no esté habilitado y que ningún otro servicio ni temporizador inicie.

Un trabajo que solo inicia un temporizador no está detenido mientras espera a su siguiente ejecución programada. Se crea una tarea si falla dos veces seguidas o tres veces en un día. Si después se ejecuta correctamente, la tarea se cierra aunque el trabajo esté inactivo entre ejecuciones.

Los navegadores controlados por pruebas y agentes (headless, Playwright, Puppeteer, CI) no generan avisos. Tampoco los genera un programa que se detenga mientras se detiene o reinicia su servicio. Lo mismo ocurre con las ejecuciones de desarrollo: lo que ejecuta un agente de programación, las pruebas y los programas que se ejecutan desde una carpeta temporal o de caché. Si un programa falla una y otra vez, se crea una sola tarea que indica cuántas veces ha fallado y cuándo.

Los scripts aparecen con su propio nombre, como machine/backup/core.py, no como python3 o node. Los servicios que tu Machine ejecuta para una de tus conexiones aparecen con el nombre de esa conexión, como Signal.

## Qué obtienes

Una tarea que explica en palabras sencillas qué ha pasado, por qué importa y qué puedes hacer. Los comandos que muestran el motivo están en **Mostrar más**, excepto en el caso de un servicio que no para de reiniciarse: su chat lo investiga por ti. Pregunta en su chat y The Machine lo investigará. Cualquier cambio que haga queda pendiente de tu visto bueno, igual que con **Hazlo**.

Si hay una solución segura, la tarea incluye **Hazlo**. Si uno de tus servicios sigue detenido, lo vuelve a iniciar. En Omarchy, vuelve a mostrar la barra. **Hazlo** ejecuta solo ese comando y el resultado aparece en el chat de la tarea. Nunca modifica los servicios propios de The Machine ni un OpenClaw Gateway, si tienes uno.

Si explicas el motivo con **No hace falta**, se aplica a la siguiente tarea: «no crear tareas cuando no pueda hacer nada al respecto» mantiene ese tipo de problema sin avisos, para este servicio o para todos, según lo que quieras decir. Si un servicio sigue averiado, la tarea vuelve a aparecer, salvo que también digas que no quieres que aparezca. **Aprendizaje** muestra lo que se ha guardado. Si lo olvidas desde ahí, esas tareas volverán a aparecer.

El mismo problema genera como máximo una tarea cada dos semanas, y nunca mientras la tarea siga abierta. Se crean como máximo dos tareas nuevas al día. Una tarea sobre un servicio detenido se cierra en la siguiente revisión del estado de la Machine cuando el servicio vuelve a funcionar o se elimina.

En el caso de un servicio que sigue en marcha, las tareas sobre fallos anteriores, reinicios o memoria se cierran cuando el servicio lleva al menos 30 minutos funcionando con normalidad. Una tarea sobre fallos anteriores permanece abierta mientras se esté usando su chat.

## En un terminal

`assistant doctor` muestra los mismos problemas del último día.

## Otros ordenadores

En macOS, Windows y ordenadores sin systemd, no lee nada y lo indica en `assistant doctor`.

En una Machine alojada, nosotros nos encargamos de que el servidor siga funcionando: sus problemas se comunican al equipo de The Machine, no se te envían como tareas.

## Desactivarlo

Establece `"computer_logs": false` en config.json y reinicia el servicio.
