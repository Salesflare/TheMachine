---
title: Problemas en tu ordenador
area: troubleshooting
summary: Tu Machine lee sus propios registros del ordenador y te avisa de problemas reales, con la causa y una solución. Las soluciones solo se ejecutan cuando pulsas **Hazlo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 66d4ade9c371d949
---
## Qué lee

En Linux con systemd, tu Machine lee el registro de tu propia sesión de usuario: tus propios servicios y los informes de fallos de tus propios programas. En Omarchy también comprueba Hyprland y la barra. Nunca lee el registro de todo el sistema ni pide más permisos.

Lee qué servicio se ha detenido, cómo terminó y qué programa se bloqueó. No lee el contenido de las líneas de registro, así que el texto de los registros no se guarda ni sale de tu ordenador.

## Qué se considera un problema

Un servicio que se reinicia constantemente, uno que ha fallado varias veces en un día o que sigue detenido, uno que se ha quedado sin memoria y un programa que se ha bloqueado. En Omarchy también se consideran problemas los fallos de Hyprland o de la barra, y los errores en los ajustes de Hyprland.

Un solo reinicio o un solo fallo al ejecutarse son normales y no generan avisos. Tampoco los genera un servicio que falla unas cuantas veces y luego vuelve a funcionar bien, como uno que se detiene al perder la conexión de red y vuelve a funcionar cuando se recupera, ni un servicio fallido que nadie intenta ejecutar: uno que no está habilitado y que ningún otro servicio ni temporizador inicia.

Un trabajo que solo inicia un temporizador no se considera detenido mientras espera su próxima ejecución programada. Se crea una tarea si falla dos veces seguidas o tres veces en un día. Una ejecución posterior correcta cierra esa tarea, aunque el trabajo esté inactivo entre ejecuciones.

Los navegadores controlados por pruebas y agentes (headless, Playwright, Puppeteer, CI) no generan avisos. Tampoco los genera un programa que se detiene mientras su servicio se está deteniendo o reiniciando. Las ejecuciones de desarrollo tampoco generan avisos: lo que ejecuta un agente de programación, las pruebas y los programas que se ejecutan desde una carpeta temporal o de caché. Si un programa se bloquea una y otra vez, se crea una sola tarea que indica cuántas veces y cuándo ha ocurrido.

Los scripts aparecen con su propio nombre, como backup.py, no como python3 o node. Un servicio que tu Machine ejecuta para una de tus Conexiones aparece con el nombre de esa conexión, como Signal.

## Qué recibes

Una tarea que explica con palabras sencillas qué ha pasado, por qué importa y qué puedes hacer. Los comandos que explican el motivo están en **Mostrar más**, salvo en el caso de un servicio que se reinicia constantemente: su chat lo investiga por ti. Pregunta en su chat y The Machine lo investigará. Cualquier cambio que haga requiere tu visto bueno, igual que con **Hazlo**.

Si hay una solución segura, la tarea incluye **Hazlo**. Si uno de tus servicios sigue detenido, lo vuelve a iniciar. En Omarchy, también vuelve a poner en marcha la barra. **Hazlo** ejecuta solo ese comando y el resultado aparece en el chat de la tarea. Nunca modifica los servicios propios de The Machine ni OpenClaw Gateway.

El mismo problema genera como máximo una tarea cada dos semanas, y nunca mientras su tarea siga abierta. Se crean como máximo dos tareas nuevas al día. Una tarea sobre un servicio detenido se cierra en la siguiente comprobación del estado de Machine, cuando el servicio vuelve a ejecutarse o se restablece.

En el caso de un servicio que sigue en marcha, una tarea sobre fallos o reinicios anteriores se cierra cuando el servicio lleva al menos 30 minutos funcionando bien. Una tarea sobre fallos anteriores permanece abierta mientras se esté usando su chat.

## En un terminal

`assistant doctor` muestra los mismos problemas del último día.

## Otros ordenadores

En macOS, Windows y ordenadores sin systemd, no lee nada y lo indica en `assistant doctor`.

En una Machine alojada, nos encargamos de que el servidor siga funcionando: sus problemas se envían al equipo de The Machine, no a ti como tareas.

## Desactivarlo

Configura `"computer_logs": false` en config.json y reinicia el servicio.
