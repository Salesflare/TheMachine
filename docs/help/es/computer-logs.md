---
title: Problemas en tu ordenador
area: troubleshooting
summary: Tu Machine lee los registros de su propio ordenador y te avisa de los problemas reales, con sus causas y cómo solucionarlos. Las soluciones solo se aplican cuando pulsas **Hazlo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## Qué lee

En Linux con systemd, tu Machine lee el registro de tu propia sesión de usuario: tus propios servicios y los informes de fallos de tus propios programas. En Omarchy también comprueba Hyprland y la barra. Nunca lee el registro de todo el sistema ni pide más permisos.

Lee qué servicio se ha detenido, cómo ha terminado y qué programa ha fallado. Nunca lee el contenido de las líneas del registro, así que el texto de los registros no se guarda ni sale de tu ordenador.

## Qué se considera un problema

Un servicio que se reinicia continuamente, que ha fallado varias veces en un día o que sigue detenido; uno que se ha quedado sin memoria; y un programa que ha fallado. En Omarchy también se incluyen los fallos de Hyprland o de la barra, y los errores en los ajustes de Hyprland.

Un solo reinicio o un único intento fallido son normales y no generan avisos. Tampoco los genera un servicio que ha fallado unas cuantas veces y luego ha vuelto a funcionar bien, ni uno que nadie necesita iniciar: uno que no está habilitado y que ningún otro servicio ni temporizador inicia.

Los navegadores controlados por pruebas y agentes (headless, Playwright, Puppeteer, CI) no generan avisos. Tampoco los programas que se detienen mientras se detiene o reinicia su servicio. Lo mismo ocurre con las ejecuciones de desarrollo: lo que ejecuta un agente de programación, las pruebas y los programas que se ejecutan desde una carpeta temporal o de caché. Si un programa falla una y otra vez, se crea una sola tarea que indica cuántas veces y cuándo ha ocurrido.

Los scripts aparecen con su propio nombre, como backup.py, no como python3 o node. Los servicios que tu Machine ejecuta para una de tus Conexiones aparecen con el nombre de esa conexión, como Signal.

## Qué recibes

Una tarea que explica con palabras sencillas qué ha ocurrido, por qué importa y qué puedes hacer. Los comandos que muestran el motivo están en **Mostrar más**, excepto cuando un servicio se reinicia continuamente: tu chat lo investiga por ti. Pregunta en ese chat y The Machine lo investigará. Cualquier cambio que haga espera tu visto bueno, igual que al pulsar **Hazlo**.

Si hay una solución segura, la tarea incluye **Hazlo**. Si uno de tus servicios sigue detenido, lo vuelve a iniciar; en Omarchy, también vuelve a poner en marcha la barra. **Hazlo** solo ejecuta ese comando y el resultado aparece en el chat de la tarea. Nunca toca los servicios propios de The Machine ni OpenClaw Gateway.

El mismo problema genera como máximo una tarea cada dos semanas y nunca mientras su tarea siga abierta. Se crean como máximo dos tareas nuevas al día. Una tarea sobre un servicio detenido se cierra automáticamente cuando el servicio vuelve a funcionar o el problema se soluciona.

## En un terminal

`assistant doctor` muestra los mismos problemas del último día.

## Otros ordenadores

En macOS, Windows y ordenadores sin systemd, no lee nada y lo indica en `assistant doctor`.

En una Machine alojada, nos encargamos de mantener el servidor en marcha: sus problemas se envían al equipo de The Machine, no a ti como tareas.

## Desactivarlo

Establece `"computer_logs": false` en config.json y reinicia el servicio.
