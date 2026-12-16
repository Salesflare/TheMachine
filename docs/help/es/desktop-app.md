---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
La app de escritorio abre tu panel en una ventana propia. Un pequeño robot aparece en una esquina de la pantalla: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué hay para ti. Es un prototipo.

## Descárgala

Cada enlace siempre tiene la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 o si no tienes acceso a la tienda: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También los encontrarás en tu panel. En un ordenador, **Ajustes**, **Apps** muestra los tres y marca el que tienes con **Este equipo**. En Mac, el enlace abre la Mac App Store. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**, que descarga la versión para tu ordenador o abre los pasos para Linux que encontrarás más abajo. Desaparece cuando la app inicia sesión en tu Machine. No verás estas opciones en un móvil ni en la app de escritorio.

## Windows

Abre el instalador. Se instala solo para ti, sin permisos de administrador, y está firmado por Salesflare. En un ordenador que nunca haya usado WebView2, tardará unos segundos más en prepararlo. Después, la app se iniciará de inmediato. La app se actualiza sola. Consulta la sección Actualizaciones.

## Mac

Descárgala desde la Mac App Store en macOS 14 o posterior, tanto en Apple silicon como en Intel. La tienda la mantiene actualizada.

El archivo zip contiene la misma app para macOS 13 o posterior. Descomprímelo, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app descargada de Internet: elige Abrir. Está firmada y notarizada, y se actualiza sola.

## Linux

- Cualquier distribución: haz que AppImage sea ejecutable con `chmod +x` y ábrelo. Si indica que falta FUSE, instálalo con `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca el PKGBUILD en una carpeta vacía y ejecuta `makepkg -si` allí. Descarga esa versión, la comprueba con el checksum del archivo y la instala. En Hyprland, como viene configurado en Omarchy, el robot se mantiene por encima de las demás ventanas sin tener una ventana propia.

AppImage se actualiza sola si está en una carpeta tuya, como ~/Applications. Los paquetes .deb y de Arch se actualizan con apt y pacman: Ajustes te avisa cuando hay una versión nueva y ofrece **Descargar** para el .deb o el PKGBUILD. Una AppImage descomprimida en una carpeta no se actualiza sola. Usa AppImage tal cual.

## Actualizaciones

En Windows, en Mac fuera de la tienda y con AppImage, la app busca nuevas versiones cada pocas horas y las descarga. Las instala cuando no interrumpe nada: al cerrar la app, justo después de iniciarla o cuando ninguna de sus ventanas lleva abierta media hora. Nunca instala actualizaciones mientras una ventana está abierta.

Para instalar una actualización enseguida, usa el icono de la app junto al reloj o sus Ajustes. Después de actualizarse, Ajustes te lo indica.

## Comprueba una descarga

Todos los archivos incluyen la procedencia de compilación de GitHub, que demuestra que se crearon a partir del código de The Machine mediante su propio flujo de trabajo. Con la [interfaz de línea de comandos de GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inicia sesión

La primera vez, se abre la ventana de la app para iniciar sesión. Si usas una Machine alojada o una Machine en The Machine Network, se abre tu cuenta en el navegador y, después, se vuelve a la app. Una Machine autoalojada necesita su propia dirección, desde un ordenador conectado a tu red de Tailscale. En el ordenador donde se ejecuta tu Machine (Linux o macOS), la app inicia sesión automáticamente, sin Tailscale.

Una página de tu Machine puede traer la app al frente con su propio enlace, `computer.themachine.desktop://open`. El enlace solo abre la app o una de tus tareas en ella.

Si **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks se abre en el navegador, en un ordenador donde uses la app de escritorio, la página te preguntará **¿Abrir esta tarea en la app de escritorio?**. **Abrir** la abrirá allí. La página del navegador seguirá funcionando.

El enlace **Abrir en The Machine** en el cuerpo de una copia de TickTick funciona igual.

Para usar el panel como una app de Chrome o Edge, consulta [Instala la app](phone-app.md).

## El robot

El robot desaparece mientras la ventana de la app está en primer plano y vuelve cuando otra ventana lo está, o cuando minimizas o cierras la app. Si tienes más de un monitor, aparece en el que tenga la ventana de la app, hasta que lo arrastres a otro. En Hyprland, Sway y KDE, aparece en el monitor principal. Para activarlo o desactivarlo: Ajustes (Ctrl+coma o Command-coma en Mac), Mostrar el robot.

El recuadro indica cuándo tu Machine se está reiniciando o no responde a tres intentos seguidos. La línea desaparece en cuanto responde.

## Graba una reunión

En Linux, la app puede grabar una llamada sin que se una ningún bot: recoge el audio de tu micrófono y lo que reproduce tu ordenador en una sola pista.

Si hay una reunión de Zoom, Meet o Teams en tu calendario, el robot te preguntará si quieres grabarla. Si el robot no está, recibirás una notificación. No graba hasta que eliges **Grabar**. No se ofrecen las reuniones cuyas notas ya proceden de Zoom, Meet o Teams. La opción Grabar una reunión del menú del robot sirve para grabar cualquier llamada.

Mientras graba, el robot muestra un punto rojo y el tiempo transcurrido. Haz clic para pausar o detener la grabación. Se detiene automáticamente cuando termina la llamada o al cabo de 2 horas. Avisa a las demás personas de la reunión de que estás grabando.

Tu Machine recibe el audio en clips de 30 segundos, conserva solo el texto y prepara las notas y las tareas igual que con una grabación de tu [reloj](wear-os.md). Si no hay conexión, los clips se quedan en tu ordenador, solo tú puedes leerlos y se envían más tarde. La grabación solo se envía a la Machine en la que habías iniciado sesión al hacerla.

Las notificaciones de la app siguen la columna **Ordenador** de **Ajustes**, **Notificaciones** en el panel. Consulta [Notificaciones](notifications.md).
