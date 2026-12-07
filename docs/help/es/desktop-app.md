---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
La app de escritorio abre tu panel en una ventana propia. Un pequeño robot aparece en una esquina de la pantalla: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué tienes para ti. Es un prototipo.

## Descárgala

Cada enlace siempre lleva a la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 o si no usas la tienda: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También los tienes en tu panel. En un ordenador, **Ajustes**, **Apps** muestra los tres, y en el tuyo aparece **Este equipo**; el de Mac abre la Mac App Store. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**, que descarga la versión para tu ordenador o abre los pasos para Linux que encontrarás más abajo. Desaparece cuando la app inicia sesión en tu Machine. No aparece en un móvil ni dentro de la app de escritorio.

## Windows

Abre el instalador. Se instala solo para ti, sin necesidad de permisos de administrador, y está firmado por Salesflare. En un ordenador que nunca haya usado WebView2, la preparación tarda unos segundos más. Después, la app se inicia enseguida. La app se actualiza automáticamente (consulta «Actualizaciones» más abajo).

## Mac

Descárgala desde la Mac App Store si tienes macOS 14 o posterior y un Mac con Apple silicon o Intel. La tienda la mantiene actualizada.

El archivo zip contiene la misma app para macOS 13 o posterior. Descomprímelo, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app descargada de internet: elige Abrir. Está firmada y notarizada, y se actualiza automáticamente.

## Linux

- Cualquier distribución: dale permiso de ejecución a AppImage con `chmod +x` y ejecútala. Si indica que falta FUSE, instálalo con `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca el PKGBUILD en una carpeta vacía y ejecuta `makepkg -si` allí. Descarga esa versión, la comprueba con el checksum del archivo y la instala. En Hyprland, como viene configurado en Omarchy, el robot permanece por encima de las demás ventanas y no tiene ventana propia.

AppImage se actualiza automáticamente si está en una carpeta tuya, como ~/Applications. El paquete .deb y el de Arch se actualizan con apt y pacman: Ajustes te avisa cuando hay una versión nueva y ofrece Descargar para el archivo .deb o el PKGBUILD. Si descomprimes AppImage en una carpeta, no se actualiza automáticamente. Usa AppImage tal cual.

## Actualizaciones

En Windows, en un Mac que no use la tienda y con AppImage, la app busca una versión nueva cada pocas horas y la descarga. La instala cuando no interrumpe nada: al cerrar la app, justo después de iniciarla o cuando lleva media hora sin ninguna ventana abierta. Nunca la instala mientras haya una ventana abierta.

Para instalarla enseguida, usa el icono de la app junto al reloj o sus Ajustes. Después de una actualización, Ajustes te lo indica.

## Comprueba una descarga

Todos los archivos incluyen la procedencia de compilación de GitHub, que demuestra que se han creado a partir del código de The Machine mediante su propio flujo de trabajo. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inicia sesión

La primera vez, se abre una ventana para iniciar sesión. Si usas una Machine alojada o una de The Machine Network, se abre tu cuenta en el navegador y luego vuelve a la app. Para una Machine autoalojada, necesitas su dirección, desde un ordenador conectado a tu red de Tailscale.

Una página de tu Machine puede traer la app al frente con su propio enlace, `computer.themachine.desktop://open`. El enlace solo abre la app o una de tus tareas en ella.

Si **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks se abre en el navegador, en un ordenador donde usas la app de escritorio, la página te pregunta **¿Abrir esta tarea en la app de escritorio?**. **Abrir** la abre allí. La página del navegador también sigue funcionando.

Si prefieres tener el panel como una app de Chrome o Edge, consulta [Instala la app](phone-app.md).

## El robot

El robot desaparece mientras la ventana de la app está en primer plano y vuelve cuando otra ventana lo está, o cuando minimizas o cierras la ventana. Si tienes más de un monitor, aparece en el monitor donde está la ventana de la app, hasta que lo arrastres a otro (en Hyprland, Sway y KDE aparece en el monitor principal). Para activarlo o desactivarlo: Ajustes (Ctrl+coma o Command-coma en Mac), Mostrar el robot.

Las notificaciones de la app siguen la columna **Ordenador** de **Ajustes**, **Notificaciones** en el panel. Consulta [Notificaciones](notifications.md).
