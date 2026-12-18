---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
La app de escritorio abre tu panel en una ventana propia. En una esquina de la pantalla aparece un pequeño robot: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué hay para ti. Es un prototipo.

## Descárgala

Cada enlace siempre tiene la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13, o si no tienes acceso a la tienda: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), el [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o el [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También encontrarás los enlaces en tu panel. En un ordenador, **Ajustes**, **Apps** muestra los tres, y el tuyo aparece como **Este equipo**. En Mac, el enlace abre Mac App Store. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**, que descarga la versión para tu ordenador o abre los pasos para Linux que encontrarás más abajo. Desaparece cuando inicias sesión en la app con tu Machine. Ninguna de estas opciones aparece en un móvil ni dentro de la app de escritorio.

## Windows

Abre el instalador. Se instala solo para ti, sin permisos de administrador, y está firmado por Salesflare. Si el ordenador no ha usado WebView2 antes, se tarda unos segundos más en prepararlo. Después, la app se inicia de inmediato. La app se actualiza automáticamente. Consulta la sección Actualizaciones más abajo.

## Mac

Descárgala de Mac App Store en macOS 14 o posterior, con Apple silicon o Intel. La tienda la mantiene actualizada.

El archivo zip contiene la misma app para macOS 13 o posterior. Descomprímelo, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app descargada de Internet: elige **Abrir**. Está firmada y notarizada, y se actualiza automáticamente.

## Linux

- Cualquier distribución: dale permiso de ejecución a AppImage con `chmod +x` y ejecútala. Si indica que falta FUSE, instala `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca el PKGBUILD en una carpeta vacía y ejecuta `makepkg -si` allí. Descarga esa versión, la comprueba con el checksum del archivo y la instala. En Hyprland, como en Omarchy, el robot se mantiene por encima de las demás ventanas sin tener una ventana propia.

AppImage y .deb están firmados. AppImage se actualiza automáticamente si está en una carpeta tuya, como ~/Applications. El .deb y el paquete de Arch se actualizan con apt y pacman: cuando hay una versión nueva, el menú del robot muestra **Actualización lista…**, y en Ajustes aparece **Descargar** para el .deb o el PKGBUILD. Si descomprimes AppImage en una carpeta, no se actualiza automáticamente. Usa AppImage tal cual.

## Actualizaciones

En Windows, en Mac fuera de la tienda y con AppImage, la app busca una versión nueva cada pocas horas y la descarga. La instala cuando no interrumpe nada: al cerrar la app, justo después de iniciarla o cuando ninguna de sus ventanas ha estado abierta durante media hora. Nunca la instala mientras una ventana esté abierta.

Para instalarla de inmediato, usa el icono de la app junto al reloj o sus Ajustes. Después de una actualización, Ajustes te lo indica.

## Comprobar una descarga

Todos los archivos incluyen la procedencia de compilación de GitHub, que demuestra que se compilaron a partir del código de The Machine mediante su propio flujo de trabajo. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

AppImage y .deb de Linux también tienen una firma junto al archivo, con el mismo nombre y `.sig`, creada con la clave que se usa para comprobar las actualizaciones de la app. En [el README de la app de escritorio](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases) encontrarás cómo comprobarla con minisign.

## Iniciar sesión

La primera vez, se abre una ventana para iniciar sesión. Si usas una Machine alojada o una que está en The Machine Network, se abre tu cuenta en el navegador y luego vuelves a la app. Para una Machine autoalojada, necesitas su dirección, desde un ordenador de tu Network de Tailscale. Si estás en el ordenador donde funciona tu Machine (Linux o macOS), la app inicia sesión automáticamente, sin Tailscale.

Una página de tu Machine puede traer la app al frente con su propio enlace, `computer.themachine.desktop://open`. El enlace solo abre la app o una de tus tareas en ella.

Si **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks se abre en el navegador, en un ordenador donde usas la app de escritorio, la página pregunta **¿Abrir esta tarea en la app de escritorio?**. **Abrir** la abre en la app. La página del navegador también sigue funcionando.

El enlace **Abrir en The Machine** del cuerpo de una copia de TickTick funciona igual.

Si prefieres tener el panel como app de Chrome o Edge, consulta [Instalar la app](phone-app.md).

## El robot

El robot desaparece mientras la ventana de la app está en primer plano y vuelve cuando lo está otra ventana, o cuando minimizas o cierras la app. Si tienes más de un monitor, aparece en el que está la ventana de la app, hasta que lo arrastres a otro (en Hyprland, Sway y KDE aparece en el monitor principal). Para activarlo o desactivarlo: Ajustes (Ctrl+coma o Comando+coma en Mac), **Mostrar el robot**.

Su recuadro indica cuándo tu Machine se está reiniciando o no responde tras tres intentos seguidos. El aviso desaparece en cuanto responde.

## Grabar una reunión

En Linux, la app puede grabar una llamada sin que se una ningún bot: graba el micrófono y el audio que reproduce el ordenador en una sola pista.

Cuando hay una reunión de Zoom, Meet o Teams en tu calendario, el robot te pregunta si quieres grabarla (si no está el robot, te avisa con una notificación). No graba nada hasta que eliges **Grabar**. No se ofrecen las reuniones cuyas notas ya vienen de Zoom, Meet o Teams. **Grabar una reunión**, en el menú del robot, permite grabar cualquier llamada.

Mientras graba, el robot muestra un punto rojo y el tiempo transcurrido. Haz clic en él para pausar o detener la grabación. Se detiene automáticamente cuando termina la llamada o al cabo de 2 horas. Avisa a las personas de la reunión de que estás grabando.

Tu Machine recibe el audio en clips de 30 segundos, conserva solo el texto y crea las notas y las tareas, igual que con una grabación de tu [reloj](wear-os.md). Si no hay conexión, los clips se quedan en tu ordenador, donde solo tú puedes leerlos, y se envían más tarde. La grabación solo se envía a la Machine en la que habías iniciado sesión al hacerla.

Las notificaciones de la app siguen la columna **Ordenador** de **Ajustes**, **Notificaciones** en el panel. Consulta [Notificaciones](notifications.md).
