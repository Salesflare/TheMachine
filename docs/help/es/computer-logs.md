---
title: Problemas en tu ordenador
area: troubleshooting
summary: Tu Machine lee los registros de su propio ordenador y te informa de los problemas reales, con su causa y una solución. La solución solo se ejecuta cuando pulsas **Hazlo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 7a1bf9b097359e17
---
## Qué lee

En Linux con systemd, tu Machine lee los registros de tu propia sesión de usuario: los de tus servicios y los informes de fallos de tus programas. En Omarchy también comprueba Hyprland y la barra. Nunca lee los registros de todo el sistema ni pide más permisos.

Lee qué servicio se ha detenido, cómo ha terminado y qué programa ha fallado. Nunca lee el contenido de las líneas del registro, así que el texto de los registros no se guarda ni sale de tu ordenador.

## Qué se considera un problema

Un servicio que se reinicia continuamente, que ha fallado varias veces en un día o que sigue caído, uno que se ha quedado sin memoria y un programa que ha fallado. En Omarchy, también los fallos de Hyprland o de la barra, y los errores en los ajustes de Hyprland.

Un solo reinicio o un único intento fallido son normales y no generan avisos. Tampoco los genera un servicio que ha fallado unas cuantas veces y luego ha vuelto a funcionar bien, como uno que se cayó al perder la conexión de red y volvió a funcionar, ni un servicio fallido que nadie intenta iniciar: uno que no está habilitado y que ningún otro servicio ni temporizador inicia.

Un proceso que solo inicia un temporizador no se considera caído mientras espera su siguiente ejecución programada. Se crea una tarea si falla dos veces seguidas o tres veces en un día. Una ejecución posterior correcta cierra esa tarea, aunque el proceso esté inactivo entre ejecuciones.

Los navegadores controlados por pruebas y agentes (headless, Playwright, Puppeteer, CI) no generan avisos. Tampoco los genera un programa que se detiene cuando su servicio se está deteniendo o reiniciando. Lo mismo ocurre con las ejecuciones de desarrollo: lo que ejecuta un agente de programación, las pruebas y los programas iniciados desde una carpeta temporal o de caché. Si un programa falla una y otra vez, se crea una sola tarea que indica cuántas veces y cuándo ha fallado.

Los scripts aparecen con su propio nombre, como machine/backup/core.py, no como python3 o node. Los servicios que tu Machine ejecuta para una de tus conexiones aparecen con el nombre de esa conexión, como Signal.

## Qué recibes

Una tarea que explica con palabras sencillas qué ha ocurrido, por qué importa y qué puedes hacer. Los comandos que muestran el motivo aparecen en **Mostrar más**, salvo cuando un servicio se reinicia continuamente: su chat lo investiga por ti. Pregunta en ese chat y The Machine lo investigará. Cualquier cambio que haga espera a que des tu visto bueno, igual que con **Hazlo**.

Cuando hay una solución segura, la tarea incluye **Hazlo**. Si uno de tus servicios sigue caído, lo inicia de nuevo. En Omarchy, también restaura la barra. **Hazlo** ejecuta solo ese comando y muestra el resultado en el chat de la tarea. Nunca modifica los servicios propios de The Machine ni OpenClaw Gateway.

El mismo problema genera como máximo una tarea cada dos semanas, y nunca mientras la tarea siga abierta. Se crean como máximo dos tareas nuevas al día. Una tarea sobre un servicio caído se cierra en la siguiente comprobación del estado de tu Machine, cuando el servicio vuelve a funcionar o se resuelve el problema.

Si un servicio sigue en marcha, una tarea sobre fallos o reinicios anteriores se cierra cuando lleva al menos 30 minutos funcionando correctamente. Una tarea sobre fallos anteriores sigue abierta mientras se use su chat.

## En un terminal

`assistant doctor` muestra los mismos problemas del último día.

## Otros ordenadores

En macOS, Windows y ordenadores sin systemd, no lee nada y lo indica en `assistant doctor`.

En una Machine alojada, nosotros nos encargamos de mantener el servidor en marcha: sus problemas llegan al equipo de The Machine, no a ti en forma de tareas.

## Desactivarlo

Configura `"computer_logs": false` en config.json y reinicia el servicio.
