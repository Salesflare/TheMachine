---
title: Problemas en tu ordenador
area: troubleshooting
summary: Tu Machine lee los registros de su ordenador y te avisa de los problemas reales, con sus causas y cómo solucionarlos. Una solución solo se aplica cuando tocas Hazlo.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 00dbdbaa6b4518f3
---
## Qué lee

En Linux con systemd, tu Machine lee el registro de tu propia sesión de usuario: tus servicios y los informes de fallos de tus programas. En Omarchy también comprueba Hyprland y la barra. Nunca lee el registro de todo el sistema ni pide más permisos.

Lee qué servicio se ha detenido, cómo ha terminado y qué programa ha fallado. Nunca lee el contenido de las líneas del registro, así que ese texto no se guarda ni sale de tu ordenador.

## Qué cuenta como problema

Un servicio que se reinicia continuamente, uno que ha fallado varias veces en un día o sigue sin funcionar, uno que se ha quedado sin memoria y un programa que ha fallado. En Omarchy también cuenta si Hyprland o la barra fallan, y los errores en los ajustes de Hyprland.

Un solo reinicio o un único fallo son normales y no generan avisos. Tampoco los genera un servicio que ha fallado unas cuantas veces y luego ha vuelto a funcionar bien, como uno que se interrumpe cuando se pierde la conexión de red y vuelve al restablecerse, ni un servicio que ha fallado y que nadie intenta iniciar: uno que no está habilitado y que ningún otro servicio ni temporizador inicia.

Los navegadores controlados por pruebas y agentes (headless, Playwright, Puppeteer, CI) no generan avisos. Tampoco los genera un programa que se detiene mientras su servicio se está deteniendo o reiniciando. Lo mismo ocurre con las ejecuciones de desarrollo: lo que ejecuta un agente de programación, las pruebas y los programas que se ejecutan desde una carpeta temporal o de caché. Si un programa falla una y otra vez, se crea una tarea que indica cuántas veces y cuándo ha ocurrido.

Los scripts aparecen con su propio nombre, como backup.py, no como python3 o node. Los servicios que tu Machine ejecuta para una de tus conexiones aparecen con el nombre de esa conexión, como Signal.

## Qué recibes

Una tarea que explica con palabras sencillas qué ha pasado, por qué importa y qué puedes hacer. Los comandos que muestran el motivo están en **Mostrar más**, salvo en el caso de un servicio que se reinicia continuamente: su chat lo investiga por ti. Pregúntale en el chat y The Machine lo investigará. Cualquier cambio espera a que des tu visto bueno, igual que con **Hazlo**.

Cuando hay una solución segura, la tarea incluye **Hazlo**. Si uno de tus servicios sigue sin funcionar, lo inicia de nuevo; en Omarchy, también vuelve a iniciar la barra. **Hazlo** ejecuta solo ese comando, y el resultado aparece en el chat de la tarea. Nunca modifica los servicios propios de The Machine ni OpenClaw Gateway.

El mismo problema genera como máximo una tarea cada dos semanas, y nunca mientras la tarea siga abierta. Se crean como máximo dos tareas nuevas al día. Una tarea sobre un servicio que no funciona se cierra automáticamente cuando vuelve a funcionar o se elimina el problema. Una sobre un servicio que ha fallado o se ha reiniciado repetidamente se cierra automáticamente cuando lleva 30 minutos funcionando bien, a menos que estés chateando en ella.

## En un terminal

`assistant doctor` muestra los mismos problemas del último día.

## Otros ordenadores

En macOS, Windows y ordenadores sin systemd no lee nada, y lo indica en `assistant doctor`.

En una Machine alojada, nos encargamos de mantener el servidor en funcionamiento: sus problemas se envían al equipo de The Machine, no a ti en forma de tareas.

## Desactivarlo

Configura `"computer_logs": false` en config.json y reinicia el servicio.
