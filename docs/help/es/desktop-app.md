---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
La app de escritorio abre tu panel en una ventana propia. Un pequeño robot aparece en una esquina de la pantalla: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué tienes para ti. Es un prototipo.

## Descargar

Cada enlace siempre lleva a la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 13 o posterior: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), el [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o el [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También encontrarás las descargas en tu panel. En un ordenador, **Ajustes**, **Apps** muestra las tres, y la tuya aparece como **Este equipo**. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**, que descarga la versión para tu ordenador o abre los pasos para Linux que aparecen más abajo. La tarea desaparece cuando la app inicia sesión en tu Machine. Ninguna de estas opciones aparece en un móvil ni dentro de la app de escritorio.

## Windows

Abre el instalador. Se instala solo para tu usuario, sin permisos de administrador, y está firmado por Salesflare. Si nunca se ha usado WebView2 en el ordenador, tardará unos segundos más en instalarlo. Después, la app se inicia enseguida. La app se actualiza automáticamente: en Ajustes te avisa cuando hay una versión nueva disponible.

## Mac

Descomprime el zip, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app descargada de internet: elige **Abrir**. Está firmada y notarizada, y se actualiza automáticamente.

## Linux

- Cualquier distribución: da permisos de ejecución a AppImage con `chmod +x` y ejecútala. Si indica que falta FUSE, instala `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca el PKGBUILD en una carpeta vacía y ejecútalo con `makepkg -si` desde allí. Descarga esa versión, la comprueba con la suma de verificación del archivo y la instala. En Hyprland, como ocurre en Omarchy, el robot permanece por encima de las demás ventanas sin tener una ventana propia.

AppImage se actualiza automáticamente si está en una carpeta tuya, como ~/Applications: en Ajustes te avisa cuando hay una versión nueva disponible. El paquete .deb y el de Arch se actualizan con apt y pacman: Ajustes te indica cuándo hay una versión nueva, con la opción **Descargar** para el .deb o el PKGBUILD. Una AppImage descomprimida en una carpeta no se actualiza automáticamente. Usa AppImage tal cual.

## Comprobar una descarga

Todos los archivos tienen la procedencia de compilación de GitHub, que muestra que se compilaron a partir del código de The Machine con su propio flujo de trabajo. Con la [CLI de GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Iniciar sesión

La primera vez, se abre una ventana para iniciar sesión. Si usas una Machine alojada o una de The Machine Network, la app abre tu cuenta en el navegador y vuelve a la app. Una Machine autoalojada necesita su propia dirección, desde un ordenador de tu red de Tailscale.

Una página de tu Machine puede traer la app al frente con un enlace propio, `computer.themachine.desktop://open`. El enlace solo abre la app y no contiene nada más.

Si prefieres tener el panel como una app de Chrome o Edge, consulta [Instala la app](phone-app.md).

## El robot

El robot desaparece cuando la ventana de la app está en primer plano y vuelve cuando otra ventana pasa a estarlo, o cuando minimizas o cierras la app. Si tienes más de un monitor, aparece en el monitor donde está la ventana de la app, hasta que lo arrastres a otro (en Hyprland, Sway y KDE, aparece en el monitor principal). Para mostrarlo u ocultarlo: **Ajustes** (Ctrl+coma o Comando+coma en Mac), **Mostrar el robot**.

Las notificaciones de la app siguen la columna **Ordenador** de **Ajustes**, **Notificaciones** en el panel. Consulta [Notificaciones](notifications.md).
