---
title: Instala la app y activa las notificaciones
area: getting-started
summary: Instala The Machine en tu móvil o en tu ordenador para recibir una notificación por cada tarea. Telegram es opcional.
covers: phone-app
code: manifest.webmanifest, sw.js, dashboard.html
order: 3
translated: 0d3f06ae64fccf77
---
Instala The Machine como app en tu móvil o en tu ordenador para recibir una notificación por cada tarea, resultado y recordatorio, dentro de tu [horario laboral](work-hours.md). Elige qué te envía en [Notificaciones](notifications.md).

La tarea **Saca más partido a The Machine**, en la parte superior de Tareas, tiene una fila para cada opción: **Descarga la app para el móvil** (consulta [La app móvil](mobile-app.md)), **Descarga la app de escritorio** (consulta [La app de escritorio](desktop-app.md)), **Activar notificaciones** e **Instalar en este ordenador**. Solo se muestran las opciones que aún no tienes en ese dispositivo. La × de una fila la cierra. Los mismos controles están en **Ajustes**, **General**, **Este dispositivo**.

**Instalar en este ordenador** solo aparece en ordenadores sin la app de escritorio, como un Chromebook.

En la app para móvil, aparece **Recibe un aviso cuando algo requiera tu atención.** cuando las notificaciones están desactivadas. **Activar** se lo pide al móvil o abre sus ajustes. **×** oculta el aviso durante 7 días.

La app para móvil nunca se lo pide al móvil por su cuenta. Cuando ya tienes tus primeras tareas, aparece una breve nota, **No te pierdas nada que requiera tu atención**, con las opciones **Activar** y **Ahora no**. Si eliges **Ahora no**, vuelve a aparecer al cabo de 1 día, luego de 3 días y después de una semana, hasta 5 veces. Si ya rechazaste el permiso en el móvil, la app solo ofrece **Abrir ajustes**.

## En un ordenador (Chrome o Edge)

1. Abre tu panel y haz clic en **Instalar app** en Ajustes, **General**, **Este dispositivo**, o en **Instalar** en la fila de esa tarea en un Chromebook.
2. The Machine se abre en su propia ventana. Fíjala a la barra de tareas o al Dock.
3. Haz clic en **Activar** en su fila y permite las notificaciones. Recibirás una notificación de prueba enseguida.

## En un Mac (Safari)

1. En la barra de menús de Safari, elige Archivo y luego Añadir al Dock.
2. Abre The Machine desde el Dock y haz clic en **Activar**.

## En Firefox

Firefox no permite instalarla como app. Las notificaciones funcionan en la pestaña: haz clic en **Activar** en su fila o en la campana junto a **Notificaciones** en Ajustes.

## En un iPhone o iPad

1. Abre tu panel en Safari. Necesitas iOS 16.4 o una versión posterior.
2. Toca Compartir y luego Añadir a pantalla de inicio.
3. Abre The Machine desde la pantalla de inicio y toca **Activar**.

Las notificaciones solo funcionan desde la app de la pantalla de inicio, no en una pestaña de Safari.

## En Android

1. Abre tu panel en Chrome, abre el menú y toca Instalar app.
2. Ábrela desde la pantalla de inicio y toca **Activar**.

## Comprueba o cambia los ajustes

En **Ajustes**, **General**, **Este dispositivo**, la campana junto a **Notificaciones** las activa o desactiva solo en ese dispositivo. **Enviar una prueba** envía una notificación al dispositivo.

¿Las notificaciones están bloqueadas? En un ordenador, haz clic en el icono a la izquierda de la dirección y permite las notificaciones. En un iPhone, abre la app Ajustes y ve a Notificaciones, The Machine.

## Ábrela rápidamente

La app se abre enseguida con tus últimas tareas y luego las actualiza. Esa copia permanece en el dispositivo, cifrada, durante un máximo de 7 días y se elimina cuando cierras sesión.

## Sin conexión o con wifi inestable

El panel sigue funcionando en un avión o en un tren. En la parte superior aparece una barra que indica **Sin conexión** y cuándo se actualizó por última vez lo que ves. Las tareas, sus chats, el Calendario y las listas del Graph se abren desde el dispositivo.

- **Posponer**, **No hace falta**, **Marcar como hecha**, **Reabrir** y los mensajes de chat a The Machine esperan en el dispositivo, con la opción **Cancelar**. Se envían automáticamente cuando vuelves a tener conexión.
- Los mensajes a otras personas nunca quedan en espera: vuelve a enviarlos cuando tengas conexión.
- Lo que escribes en un chat permanece en el dispositivo hasta que lo envías, incluso si vuelves a cargar la página.
- La app sigue intentándolo automáticamente. **Probar ahora** lo intenta enseguida.
- A una Machine propia se accede a través de Tailscale, y un móvil puede desactivarlo en segundo plano. Si no se puede acceder a tu Machine de esa forma, la barra indica **Puede que Tailscale esté desactivado en este dispositivo**. En un móvil, **Abrir Tailscale** abre la app o su página en la tienda para que puedas volver a activarlo.
- Una Machine ocupada puede tardar en responder. En ese caso, la app indica **Tu Machine tarda en responder** y conserva lo que ves. Eso no significa que no tengas conexión.

## Más dispositivos

Inicia sesión en cada dispositivo de la misma forma. Si tienes una Machine alojada, una llave de acceso por dispositivo agiliza el inicio de sesión: en **Ajustes** › **Cuenta**, pulsa **Gestionar** junto a Inicio de sesión. Ahí también puedes renombrar o quitar una llave de acceso, cerrar sesión en la app en un dispositivo y quitar un teléfono que recibe notificaciones.

Para leer las notificaciones de tu móvil Android como fuente, consulta [Notificaciones de Android](android.md).
