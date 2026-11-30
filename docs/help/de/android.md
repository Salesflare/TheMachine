---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen auf deinem Android-Handy über die OpenClaw-App. Es werden nur Benachrichtigungen gelesen.
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## Was gelesen wird

Benachrichtigungen auf deinem Android-Handy über die OpenClaw-App. Einmalcodes werden nicht erfasst, ebenso wenig Benachrichtigungen von WhatsApp, Telegram, Signal und Discord.

## Was damit möglich ist

Auf deinem Handy kann sie nichts tun. Sie liest nur Benachrichtigungen.

## Verbindung herstellen

Bei einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen** und dann **Andere**. Wähle Android-Benachrichtigungen aus und tippe auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw-App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf **Freigeben**.
4. Erlaube den Zugriff auf Benachrichtigungen, wenn die App danach fragt. Aktiviere dann in den Einstellungen der App **Benachrichtigungsereignisse weiterleiten**, damit Benachrichtigungen sofort weitergeleitet werden und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw-App und führst dann `assistant connect android` aus.

## Handy nicht verbunden

Öffne die OpenClaw-App auf dem Handy und versuche es noch einmal.

Ein neues Handy muss zuerst gekoppelt werden:

- Bei einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne den Code in der OpenClaw-App, wie unter „Verbindung herstellen“ beschrieben.
- Auf deinem eigenen Computer: Führe `openclaw qr` in einem Terminal aus und scanne dann den Code in der OpenClaw-App.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle Android und dann **Details**. Tippe anschließend auf **Trennen**.
- Bei einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch daneben auf **Entfernen** tippen.

## Verbindung auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Zugriff der OpenClaw-App auf Benachrichtigungen oder entkopple das Handy in der OpenClaw-App.
