---
title: Von einer Website abgemeldet
area: troubleshooting
summary: LinkedIn oder X hat deine Machine abgemeldet. Melde sie einmalig oder dauerhaft wieder an.
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
Websites wie LinkedIn und X werden im eigenen Browser deiner Machine aufgerufen. Manchmal meldet eine Website sie ab.

## Wieder anmelden

Unter **Verbindungen** und oben bei deinen Aufgaben wird angezeigt, dass du abgemeldet bist. Wähle **Hier anmelden** und melde dich in einem kleinen Fenster auf dem Dashboard an.

Aktiviere **Für nächstes Mal speichern**, damit du dich beim nächsten Mal mit einem Klick wieder anmelden kannst. Das Passwort bleibt verschlüsselt auf deiner Machine, und die KI sieht es nie. Wenn du mehrere Konten bei einer Website hast, kannst du mit **Speichern unter** dieses Konto benennen (Arbeit, Privat). Wenn in der Aufgabe nicht steht, welches Konto verwendet werden soll, fragt der Dialog danach.

## Passwörter und Codes

Gib Passwörter selbst ein. Auch Codes für die zweistufige Anmeldung musst du selbst eingeben.

Gespeicherte Anmeldungen findest du unter **Verbindungen** und **Anmeldungen**. Mit **Vergessen** entfernst du eine Anmeldung. Über **Importieren** kannst du Anmeldungen aus einem Passwortmanager übernehmen. Öffne dazu die Exportseite des Passwortmanagers im Browser deiner Machine oder verwende eine Exportdatei.

## Wenn die Website die Anmeldung ablehnt oder eine Roboterprüfung verlangt

LinkedIn, X und Websites mit einer Cloudflare-Prüfung lehnen Anmeldungen aus einem Cloud-Browser oft ab. Bei einer gehosteten Machine wird dann **Über deine Verbindung zu Hause anmelden** angezeigt. Damit öffnest du deine Einrichtungsseite. Dort kann der Browser deiner Machine über Tailscale oder deinen eigenen Proxy auf dein Heimnetz zugreifen. Melde dich anschließend erneut an.

Auf deinem eigenen Computer brauchst du das nicht: Sein Browser ist bereits mit deinem Heimnetz verbunden.
