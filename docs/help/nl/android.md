---
title: Android-meldingen
area: connections
summary: De meldingen op je Android-telefoon, via de OpenClaw-app. De app leest alleen mee.
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## Wat er wordt gelezen

De meldingen op je Android-telefoon, via de OpenClaw-app. Eenmalige codes worden niet gelezen. Dat geldt ook voor meldingen van WhatsApp, Telegram, Signal en Discord.

## Wat je ermee kunt doen

Niets op je telefoon. De app leest alleen meldingen.

## Koppelen

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Schakel daarna **Meldingsgebeurtenissen doorsturen** in via de instellingen van de app. Zo komen meldingen binnen zodra ze verschijnen, en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Telefoon niet verbonden

Open de OpenClaw-app op de telefoon en probeer het opnieuw.

Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open **Android**, tik op **Details** en daarna op **Ontkoppelen**.
- Op een gehoste Machine kun je ook naast de koppeling op je installatiepagina op **Verwijderen** tikken.

## Verwijderen van je telefoon

Schakel de toegang tot meldingen voor de OpenClaw-app uit via de instellingen van Android, of ontkoppel de telefoon in de OpenClaw-app.
