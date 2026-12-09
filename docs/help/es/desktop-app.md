---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
La app de escritorio abre tu panel en una ventana propia. Un pequeño robot aparece en una esquina de la pantalla: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué hay para ti. Es un prototipo.

## Descárgala

Cada enlace incluye siempre la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 o si no tienes acceso a la tienda: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), el [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o el [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También aparecen en tu panel. En un ordenador, **Ajustes** > **Apps** muestra las tres opciones y marca la tuya con **Este equipo**. En Mac, el enlace abre la Mac App Store. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**. Al seleccionarla, se descarga la versión para tu ordenador o se abren los pasos para Linux. La tarea desaparece cuando la app inicia sesión en tu Machine. Ninguna de estas opciones aparece en el móvil ni dentro de la app de escritorio.

## Windows

Abre el instalador. Se instala solo para ti, sin permisos de administrador, y está firmado por Salesflare. Si nunca has usado WebView2 en ese ordenador, tardará unos segundos más en prepararlo. Después, la app se inicia enseguida. La app se actualiza automáticamente (consulta la sección «Actualizaciones» más abajo).

## Mac

Descárgala de la Mac App Store en macOS 14 o posterior, con Apple silicon o Intel. La tienda la mantiene actualizada.

El archivo zip contiene la misma app para macOS 13 o posterior. Descomprímelo, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app de Internet: selecciona **Abrir**. Está firmada y notarizada, y se actualiza automáticamente.

## Linux

- Cualquier distribución: dale permiso de ejecución a AppImage con `chmod +x` y ábrela. Si indica que falta FUSE, instala `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca el PKGBUILD en una carpeta vacía y ejecuta `makepkg -si` allí. Descarga esa versión, comprueba que coincide con la suma de verificación del archivo y la instala. En Hyprland, como en Omarchy, el robot permanece por encima de otras ventanas sin tener una ventana propia.

AppImage se actualiza automáticamente si está en una carpeta tuya, como ~/Applications. El paquete .deb y el de Arch se actualizan con apt y pacman: en Ajustes se indica cuándo hay una versión nueva, con **Descargar** para el .deb o el PKGBUILD. Una AppImage descomprimida en una carpeta no se actualiza automáticamente. Usa AppImage tal cual.

## Actualizaciones

En Windows, en Mac fuera de la tienda y con AppImage, la app busca una versión nueva cada pocas horas y la descarga. La instala cuando no interrumpe nada: al cerrar la app, justo después de iniciarla o cuando lleve media hora sin ninguna ventana abierta. Nunca instala una actualización si hay alguna ventana abierta.

Para instalarla en el momento, usa el icono de la app junto al reloj o sus Ajustes. Después de una actualización, sus Ajustes te lo indican.

## Comprueba una descarga

Cada archivo incluye la procedencia de compilación de GitHub, que demuestra que se creó a partir del código de The Machine mediante su propio flujo de trabajo. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inicia sesión

La primera vez, la ventana te pedirá que inicies sesión. Si usas una Machine alojada o una de The Machine Network, se abrirá tu cuenta en el navegador y, después, volverás a la app. Para una Machine autoalojada, necesitas su dirección, desde un ordenador conectado a tu Network de Tailscale.

Una página de tu Machine puede traer la app al frente mediante su propio enlace, `computer.themachine.desktop://open`. El enlace solo abre la app o una de tus tareas en ella.

Si **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks se abre en el navegador de un ordenador donde usas la app de escritorio, la página te preguntará **¿Abrir esta tarea en la app de escritorio?**. **Abrir** la abrirá en la app. La página del navegador también seguirá funcionando.

Para tener el panel como app de Chrome o Edge, consulta [Instala la app](phone-app.md).

## El robot

El robot desaparece mientras la ventana de la app está en primer plano y vuelve a aparecer cuando lo está otra ventana, o cuando minimizas o cierras la ventana. Si tienes más de un monitor, aparece en el monitor donde esté la ventana de la app, hasta que lo arrastres a otro (en Hyprland, Sway y KDE, aparece en el monitor principal). Para activarlo o desactivarlo: **Ajustes** (Ctrl+coma o Command-coma en Mac), **Mostrar el robot**.

Su cuadro indica si tu Machine se está reiniciando o si no responde tras tres intentos seguidos. El aviso desaparece en cuanto responde.

## Graba una reunión

En Linux, la app puede grabar una llamada sin que se una ningún bot: graba el micrófono y el audio que reproduce el ordenador en una sola pista.

Cuando hay una reunión de Zoom, Meet o Teams en tu calendario, el robot te pregunta si quieres grabarla. Si el robot está desactivado, recibirás una notificación. La app no graba hasta que pulses **Grabar**. No se ofrecen las reuniones cuyas notas ya proceden de Zoom, Meet o Teams. **Grabar una reunión**, en el menú del robot, permite grabar cualquier llamada.

Mientras graba, el robot muestra un punto rojo y el tiempo transcurrido. Haz clic para pausar o detener la grabación. Se detiene automáticamente cuando termina la llamada o al cabo de 2 horas. Avisa a las personas de la reunión de que estás grabando.

Tu Machine recibe el audio en clips de 30 segundos, conserva solo el texto y crea las notas y las tareas igual que con una grabación del [reloj](wear-os.md). Si no hay conexión, los clips esperan en tu ordenador, donde solo tú puedes leerlos, y se envían más tarde. La grabación solo se envía a la Machine en la que habías iniciado sesión cuando la hiciste.

Las notificaciones de la app siguen la columna **Ordenador** en **Ajustes** > **Notificaciones** del panel. Consulta [Notificaciones](notifications.md).
