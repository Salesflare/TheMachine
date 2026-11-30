---
title: Notificaciones de Android
area: connections
summary: Las notificaciones de tu móvil Android, a través de la app OpenClaw. Solo las lee.
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## Qué lee

Las notificaciones de tu móvil Android, a través de la app OpenClaw. Los códigos de un solo uso no se incluyen, ni tampoco las notificaciones de WhatsApp, Telegram, Signal y Discord.

## Qué puede hacer

Nada en tu móvil. Solo lee las notificaciones.

## Conectarla

En una Machine alojada:

1. Instala OpenClaw desde Google Play en tu móvil.
2. En el panel, abre **Conexiones** y luego **Otras**. Elige Notificaciones de Android y pulsa **Mostrar un código de configuración**.
3. En la app OpenClaw, añade un Gateway y escanea el código. Después, vuelve al panel y pulsa **Aprobar**.
4. Cuando la app te lo pida, permite el acceso a las notificaciones. Después, activa **Reenviar eventos de notificación** en los ajustes de la app para que las notificaciones lleguen según se reciben, y no solo cuando se comprueba cada 10 minutos.

En tu propio ordenador, vincula el móvil en la app OpenClaw y ejecuta `assistant connect android`.

## El móvil no está conectado

Abre la app OpenClaw en el móvil y vuelve a intentarlo.

Primero tienes que vincular los móviles nuevos:

- En una Machine alojada: pulsa **Mostrar un código de configuración** y escanéalo en la app OpenClaw, como se explica en Conectarla.
- En tu propio ordenador: ejecuta `openclaw qr` en un terminal y escanea el código en la app OpenClaw.

## Quitarla

- En el panel: abre **Conexiones**, selecciona Android y pulsa **Detalles**. Después, pulsa **Desconectar**.
- En una Machine alojada, también puedes pulsar **Quitar** junto a ella en la página de configuración.

## Quitarla del móvil

Desactiva el acceso a las notificaciones de la app OpenClaw en los ajustes de Android o desvincula el móvil en la app OpenClaw.
