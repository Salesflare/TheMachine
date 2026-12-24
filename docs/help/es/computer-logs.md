---
title: Problemas en tu ordenador
area: troubleshooting
summary: Tu Machine lee los registros de tu ordenador y te avisa de los problemas reales, con la causa y una solución. Solo ejecuta la solución cuando pulsas **Hazlo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: aa3804300707a8ae
---
## Qué lee

En Linux con systemd, tu Machine lee el registro de tu propia sesión de usuario: tus servicios y los informes de fallos de tus programas. En Omarchy también comprueba Hyprland y la barra. Nunca lee el registro de todo el sistema ni pide más permisos.

Lee qué servicio se ha detenido, cómo ha terminado y qué programa ha fallado. Nunca lee el contenido de las líneas del registro, así que no se guarda ni sale de tu ordenador.

## Qué se considera un problema

Un servicio que no deja de reiniciarse, que ha fallado varias veces en un día o sigue detenido, que se ha quedado sin memoria, y un programa que ha fallado. En Omarchy también los fallos de Hyprland o de la barra, y los errores en los ajustes de Hyprland.

Un solo reinicio o una sola ejecución fallida son normales y no generan avisos. Tampoco los genera un servicio que ha fallado unas cuantas veces y luego ha vuelto a funcionar bien, como uno que se desconectó junto con tu red y volvió a conectarse, ni un servicio fallido que nadie intenta iniciar: uno que no está habilitado y que ningún otro servicio ni temporizador inicia.

Una tarea que solo se inicia mediante un temporizador no se considera detenida mientras espera a su próxima ejecución programada. Se crea una tarea si falla dos veces seguidas o tres veces en un día. Una ejecución posterior que termine correctamente cierra esa tarea, aunque el trabajo esté inactivo entre ejecuciones.

Los navegadores controlados por pruebas y agentes (headless, Playwright, Puppeteer, CI) no generan avisos. Tampoco los programas que se detienen mientras su servicio se está deteniendo o reiniciando. Lo mismo ocurre con las ejecuciones de desarrollo: lo que ejecuta un agente de programación, las pruebas y los programas que se ejecutan desde una carpeta temporal o de caché. Si un programa falla una y otra vez, se crea una sola tarea que indica cuántas veces ha fallado y cuándo.

Los scripts aparecen con su propio nombre, como machine/backup/core.py, no como python3 o node. Un servicio que tu Machine ejecuta para una de tus conexiones aparece con el nombre de esa conexión, como Signal.

## Qué recibes

Una tarea que explica con palabras sencillas qué ha pasado, por qué importa y qué puedes hacer. Los comandos que muestran el motivo aparecen en **Ver más**, excepto cuando un servicio no deja de reiniciarse: su chat lo investiga por ti. Pregunta en su chat y The Machine lo investigará. Cualquier cambio requiere tu visto bueno, igual que al pulsar **Hazlo**.

Si hay una solución segura, la tarea incluye **Hazlo**. Si uno de tus servicios sigue detenido, lo inicia de nuevo; en Omarchy, vuelve a poner en marcha la barra. **Hazlo** ejecuta solo ese comando y el resultado aparece en el chat de la tarea. Nunca modifica los servicios propios de The Machine ni un OpenClaw Gateway, si tienes uno.

El mismo problema genera como máximo una tarea cada dos semanas, y nunca mientras la tarea correspondiente siga abierta. Se crean como máximo dos tareas nuevas al día. Una tarea sobre un servicio detenido se cierra en la siguiente comprobación del estado de Machine, cuando el servicio vuelve a funcionar o se elimina.

Si el servicio sigue funcionando, una tarea sobre fallos o reinicios anteriores se cierra cuando lleva al menos 30 minutos funcionando bien. Una tarea sobre fallos anteriores sigue abierta mientras se use su chat.

## En un terminal

`assistant doctor` muestra los mismos problemas del último día.

## Otros ordenadores

En macOS, Windows y ordenadores sin systemd, no lee nada y lo indica en `assistant doctor`.

En una Machine alojada, nos encargamos de que el servidor siga funcionando: sus problemas llegan al equipo de The Machine, no a ti como tareas.

## Desactivarlo

Establece `"computer_logs": false` en config.json y reinicia el servicio.
