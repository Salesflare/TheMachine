---
title: Von einer Website abgemeldet
area: troubleshooting
summary: LinkedIn oder X hat deine Machine abgemeldet. Melde dich wieder an, einmalig oder dauerhaft.
covers:
code: machine/setup/browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 2ba766b04ed62988
---
Websites wie LinkedIn und X werden im eigenen Browser deiner Machine geöffnet. Manchmal meldet eine Website sie ab.

## Wieder anmelden

**Verbindungen** und oben in deinen Aufgaben wird angezeigt, dass du abgemeldet bist. Klicke auf **Hier anmelden** und melde dich in einem kleinen Fenster auf dem Dashboard an.

Aktiviere **Für nächstes Mal speichern**, damit du dich beim nächsten Mal mit einem Tippen wieder anmelden kannst. Das Passwort bleibt auf deiner Machine verschlüsselt und die KI sieht es nie. Wenn du mehrere Konten auf einer Website hast, kannst du dieses mit **Speichern unter** benennen (Arbeit, Privat). Wenn in der Aufgabe nicht steht, welches Konto du verwenden sollst, fragt der Dialog danach.

## Passwörter und Codes

Gib Passwörter selbst ein. Auch Codes für die Zwei-Schritt-Anmeldung musst du selbst eingeben.

Gespeicherte Anmeldungen findest du unter **Verbindungen**, **Anmeldungen**. Mit **Vergessen** entfernst du eine Anmeldung. Über **Importieren** kannst du Anmeldungen aus einem Passwortmanager übernehmen, entweder über dessen eigene Exportseite im Browser deiner Machine oder aus einer Exportdatei.

## Wenn die Website die Anmeldung ablehnt oder eine Roboterprüfung verlangt

LinkedIn, X und Websites mit einer Cloudflare-Prüfung lehnen Anmeldungen über einen Browser in der Cloud oft ab. Bei einer gehosteten Machine wird dann **Über deine Verbindung zu Hause anmelden** angezeigt. Damit öffnest du deine Einrichtungsseite. Dort kann der Browser deiner Machine über Tailscale oder deinen eigenen Proxy deine Internetverbindung zu Hause nutzen. Melde dich anschließend erneut an.

Auf deinem eigenen Computer brauchst du das nicht: Der Browser ist bereits mit deinem Heimnetz verbunden.
