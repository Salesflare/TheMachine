---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
La app de escritorio abre tu panel en una ventana propia. Un pequeño robot aparece en una esquina de la pantalla: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué tienes para ti. Es un prototipo.

## Descárgala

Cada enlace siempre tiene la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13, o si no tienes acceso a la tienda: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), el archivo [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o el [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También puedes descargarlas desde tu panel. En un ordenador, **Ajustes**, **Apps** muestra las tres, y en el tuyo aparece **Este ordenador**; la opción de Mac abre la Mac App Store. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**, que descarga la versión para tu ordenador o abre los pasos para Linux que encontrarás más abajo. La tarea desaparece cuando la app inicia sesión en tu Machine. No aparece en un móvil ni dentro de la app de escritorio.

## Windows

Abre el instalador. Se instala solo para ti, sin permisos de administrador, y está firmado por Salesflare. Si nunca has usado WebView2 en ese ordenador, prepararlo tarda unos segundos más. Después, la app se inicia automáticamente. Se actualiza sola, como se explica en «Actualizaciones» más abajo.

## Mac

Descárgala de la Mac App Store en macOS 14 o posterior, con Apple silicon o Intel. La tienda la mantiene actualizada.

El archivo zip contiene la misma app para macOS 13 o posterior. Descomprímelo, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app descargada de Internet: elige Abrir. Está firmada y notarizada, y se actualiza sola.

## Linux

- Cualquier distribución: da permiso de ejecución al archivo AppImage con `chmod +x` y ejecútalo. Si indica que falta FUSE, instala `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca el PKGBUILD en una carpeta vacía y ejecuta `makepkg -si` allí. Descarga esa versión, la comprueba con el checksum del archivo y la instala. En Hyprland, como viene configurado en Omarchy, el robot queda por encima de las demás ventanas sin tener una ventana propia.

AppImage y el archivo .deb están firmados. AppImage se actualiza sola si está en una carpeta tuya, como ~/Applications. El archivo .deb y el paquete de Arch se gestionan con apt y pacman: el menú del robot muestra «Actualización lista…» cuando hay una versión nueva, y Ajustes incluye Descargar para el archivo .deb o el PKGBUILD. Si descomprimes AppImage en una carpeta, no se actualiza sola. Usa AppImage tal cual.

## Actualizaciones

En Windows, en Mac si no la has descargado de la tienda y como AppImage, la app busca una versión nueva cada pocas horas y la descarga. La instala cuando no interrumpe nada: al cerrar la app, justo después de iniciarla o cuando lleva media hora sin ventanas abiertas. Nunca la instala mientras haya una ventana abierta ni mientras esté grabando una reunión. En esos casos, espera a que termine la grabación.

Para instalarla en el momento, usa el icono de la app junto al reloj o ve a Ajustes. Cuando se instala una actualización, Ajustes te lo indica.

## Comprueba una descarga

Todos los archivos incluyen la procedencia de compilación de GitHub, que confirma que se han creado a partir del código de The Machine mediante su propio flujo de trabajo. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

AppImage y el archivo .deb de Linux también tienen una firma a su lado, en un archivo con el mismo nombre y `.sig`. La firma usa la clave con la que se comprueban las actualizaciones de la app. En el [README de la app de escritorio](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases) se explica cómo comprobarla con minisign.

## Inicia sesión

La primera vez, se abre una ventana para iniciar sesión. Si usas una Machine alojada o una de The Machine Network, se abre tu cuenta en el navegador y luego vuelves a la app. Para una Machine autoalojada, necesitas su dirección, desde un ordenador de tu red de Tailscale. En el ordenador donde se ejecuta tu Machine (Linux o macOS), la app inicia sesión automáticamente, sin Tailscale.

Una página de tu Machine puede poner la app en primer plano mediante su propio enlace, `computer.themachine.desktop://open`. El enlace solo abre la app, una de tus tareas o el proceso de inicio de sesión que estabas configurando.

Si al hacer clic en **Open in The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks se abre el navegador, y estás en un ordenador donde usas la app de escritorio, la página te pregunta **¿Abrir esta tarea en la app de escritorio?** **Abrir** la abre en la app. La página del navegador también sigue funcionando.

El enlace **Open in The Machine** que aparece en el texto de una copia de TickTick funciona igual.

Si prefieres tener el panel como una app de Chrome o Edge, consulta [Instala la app](phone-app.md).

## El robot

El robot desaparece mientras la ventana de la app está en primer plano y vuelve cuando lo está otra ventana o minimizas o cierras la app. Si tienes más de un monitor, aparece en el monitor donde está la ventana de la app, hasta que lo arrastres a otro (en Hyprland, Sway y KDE, aparece en el principal). Para activarlo o desactivarlo, ve a Ajustes (Ctrl+coma o Command-coma en Mac) y selecciona Mostrar el robot.

Su recuadro indica si tu Machine se está reiniciando o si no responde tras tres intentos seguidos. El aviso desaparece en cuanto responde.

Cuando esté listo algo que has pedido, el robot puede levantar la mano en lugar de mostrar una notificación. Estamos probando esta función: consulta [Notificaciones](notifications.md#the-robot-raises-its-hand).

## Crear una tarea desde una captura de pantalla

En el menú de la app, elige **Captura de pantalla en The Machine**. En Windows, abre el menú desde el icono junto al reloj; en Mac, desde la barra de menús. También está en el menú del robot en todos los sistemas: haz clic con el botón derecho en él. Selecciona un área o una ventana y se abrirá **Nueva tarea** con la imagen. Pulsa Escape y no se capturará nada. No se añade nada hasta que lo añadas.

También puedes pulsar Ctrl+Shift+9 (Command-Shift-9 en Mac) en cualquier programa. Puedes desactivar estas teclas en Ajustes. En Linux con Wayland están desactivadas de forma predeterminada: actívalas en Ajustes y tu escritorio te preguntará antes. Si otro programa usa las mismas teclas, seguirán asignadas a ese programa.

En Mac, macOS te pregunta una vez si The Machine puede grabar la pantalla. Si dijiste que no, permite la grabación en Ajustes del Sistema, Privacidad y seguridad, Grabación de pantalla y audio del sistema. Con la app de Mac App Store puedes seleccionar una ventana o una pantalla, y macOS no te pregunta nada. Windows tampoco. En Linux, puede que tu escritorio te lo pregunte primero. Algunos escritorios no permiten hacer capturas; en ese caso, la opción no aparece en el menú.

## Graba una reunión

La app puede grabar una llamada sin que se una ningún bot: graba el micrófono y el sonido del ordenador en una sola pista. Puede hacerlo en Linux y en Windows (64 bits) y Mac si tu Machine lo tiene activado.

Para grabar cualquier llamada, haz clic con el botón derecho en el robot (o abre su recuadro y haz clic en los tres puntos) y selecciona Grabar una reunión. En Windows, el icono de la app junto al reloj también incluye Grabar una reunión. En Mac, encontrarás la opción en el icono de la barra de menús.

Cuando hay una reunión de Zoom, Meet o Teams en tu calendario, el robot te pregunta si quieres grabarla. Si el robot no está, te lo pregunta mediante una notificación. No graba nada hasta que seleccionas Grabar. No se ofrecen reuniones cuyas notas ya vienen de Zoom, Meet o Teams. Sí se ofrece una reunión de Zoom organizada por otra persona, porque Zoom solo te da las notas de tus propias reuniones.

Mientras graba, el robot muestra un punto rojo y el tiempo transcurrido. Haz clic en él para pausar o detener la grabación. Se detiene automáticamente cuando acaba la llamada o después de 2 horas. Avisa a las personas de la reunión de que estás grabando.

Tu Machine recibe el audio en fragmentos de 30 segundos, conserva solo el texto y crea las notas y tareas igual que con una grabación de tu [reloj](wear-os.md). Si no hay conexión, los fragmentos se quedan en tu ordenador, donde solo tú puedes leerlos, y se envían cuando vuelve la conexión. La grabación solo se envía a la Machine en la que habías iniciado sesión al hacerla.

Las notificaciones de la app siguen la columna **Ordenador** de **Ajustes**, **Notificaciones** en el panel. Consulta [Notificaciones](notifications.md).
