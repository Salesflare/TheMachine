---
title: La app de escritorio
area: getting-started
summary: The Machine en Windows, Mac y Linux: tu panel en una ventana propia y un robot en una esquina de la pantalla.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
La app de escritorio abre tu panel en una ventana propia. Un pequeño robot aparece en una esquina de la pantalla: haz clic en él para añadir una tarea, preguntar por tus mensajes o ver qué hay para ti. Es un prototipo.

## Descargarla

Cada enlace siempre tiene la versión más reciente:

- Windows 10 u 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 o si no tienes acceso a la tienda: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu y Debian, o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch y Omarchy

También están en tu panel. En un ordenador, **Ajustes**, **Apps** muestra las tres opciones y marca la de tu ordenador como **Este equipo**; la de Mac abre Mac App Store. La tarea **Saca más partido a The Machine** incluye **Descarga la app de escritorio**, que descarga la versión para tu ordenador o abre los pasos para Linux que encontrarás más abajo. Desaparece cuando inicias sesión en la app con tu Machine. Ninguna de las dos opciones aparece en un móvil ni dentro de la app de escritorio.

## Windows

Abre el instalador. Se instala solo para ti, sin permisos de administrador, y está firmado por Salesflare. En un ordenador que nunca haya usado WebView2, la preparación tarda unos segundos más. Cuando termina, la app se inicia de inmediato. Se actualiza sola: en Ajustes te avisa cuando hay una nueva versión.

## Mac

Descárgala de Mac App Store en macOS 14 o posterior, con Apple silicon o Intel. La tienda la mantiene actualizada.

El archivo zip contiene la misma app para macOS 13 o posterior. Descomprímelo, mueve The Machine a Aplicaciones y ábrela desde allí. macOS te preguntará una vez si quieres abrir una app descargada de internet: elige Abrir. Está firmada y notarizada, y se actualiza sola.

## Linux

- Cualquier distribución: da permiso de ejecución a AppImage con `chmod +x` y ejecútala. Si aparece un aviso de que falta FUSE, instala `fuse3`.
- Ubuntu 22.04, Debian 12 o posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. Incluye WebKitGTK y gtk-layer-shell.
- Arch y Omarchy: coloca PKGBUILD en una carpeta vacía y ejecuta `makepkg -si` allí. Descarga esa versión, comprueba que coincida con la suma de comprobación del archivo y la instala. En Hyprland, como viene configurado en Omarchy, el robot se mantiene por encima de las demás ventanas y no tiene ventana propia.

AppImage se actualiza sola si está en una carpeta tuya, como ~/Applications: en Ajustes te avisa cuando hay una nueva versión. El paquete .deb y el paquete de Arch se gestionan con apt y pacman: Ajustes te avisa cuando hay una versión más reciente y muestra **Descargar** para el archivo .deb o PKGBUILD. Una AppImage descomprimida en una carpeta no se actualiza sola: usa AppImage tal cual.

## Comprobar una descarga

Todos los archivos incluyen la procedencia de compilación de GitHub, que demuestra que se compilaron a partir del código de The Machine mediante su propio flujo de trabajo. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Iniciar sesión

La primera vez, se abre una ventana para iniciar sesión. Si usas una Machine alojada o una Machine en The Machine Network, se abre tu cuenta en el navegador y luego vuelves a la app. Para una Machine autoalojada, necesitas su propia dirección, desde un ordenador conectado a tu Network de Tailscale.

Una página de tu Machine puede abrir la app en primer plano con su propio enlace, `computer.themachine.desktop://open`. El enlace solo abre la app o una de tus tareas en ella.

Si **Abrir en The Machine** o **Chat** en una tarea de Todoist, Microsoft To Do o Google Tasks se abre en el navegador, en un ordenador donde usas la app de escritorio, la página te pregunta **¿Abrir esta tarea en la app de escritorio?** **Abrir** abre la tarea en la app. La página del navegador también sigue funcionando.

Si prefieres tener el panel como app de Chrome o Edge, consulta [Instalar la app](phone-app.md).

## El robot

El robot desaparece cuando la ventana de la app está en primer plano y vuelve cuando lo está otra ventana, o cuando minimizas o cierras la app. Si tienes más de un monitor, aparece en el monitor donde está la ventana de la app, hasta que lo arrastres a otro (en Hyprland, Sway y KDE, aparece en el monitor principal). Para activarlo o desactivarlo: Ajustes (Ctrl+coma o Command-coma en Mac), **Mostrar el robot**.

Las notificaciones de la app siguen la columna **Ordenador** de **Ajustes**, **Notificaciones** en el panel. Consulta [Notificaciones](notifications.md).
