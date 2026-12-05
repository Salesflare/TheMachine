---
title: Shortcut
area: connections
summary: Stories, die ihren Status ändern, mit Inhabern und Fristen. Die Verbindung ist nur lesend.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## Was gelesen wird

Stories in deinem Shortcut-Workspace, die ihren Status ändern, mit ihren Inhabern und Fristen.

## Was die Verbindung kann

Nichts in Shortcut. Sie liest nur.

## Verbindung einrichten

1. Im Dashboard: **Verbindungen**, **Projekte und Aufgaben**, Shortcut. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Shortcut. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke **Bei Shortcut anmelden** und erlaube den Lesezugriff. Shortcut wird nur um Lesezugriff gebeten.
3. Zurück in The Machine prüft sie die Anmeldung sofort und zeigt an, mit welchem Konto und in welchem Workspace die Verbindung hergestellt wurde.

Du hast mehr als einen Shortcut-Workspace? Wechsle zuerst in Shortcut zu diesem Workspace. Für einen weiteren Workspace musst du Shortcut erneut hinzufügen.

## Stattdessen einen Token einfügen

Drücke unter **Oder füge einen API-Token ein** auf **Token holen**. Shortcut öffnet die Seite „API Tokens“ in einem neuen Tab. Erstelle einen Token, kopiere ihn, füge ihn ein und drücke **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect shortcut` ebenfalls danach. Ein Token hat vollen Zugriff auf dein Konto, aber The Machine liest damit nur Daten.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, Shortcut öffnen, **Details** und dann **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Shortcut auf **Entfernen** drücken.

## Zugriff in Shortcut widerrufen

Wenn du einen Token eingefügt hast, lösche ihn auf der Seite „API Tokens“. Wenn du dich angemeldet hast, wird durch das Trennen der Verbindung hier jeder weitere Lesezugriff beendet.
