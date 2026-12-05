---
title: The Machine: Tasks
area: connections
summary: Eine Browsererweiterung, die The Machine in Todoist, Microsoft To Do und Google Tasks im Web zu deinen Aufgaben bringt.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## Was die Erweiterung macht

In Todoist, Microsoft To Do und Google Tasks im Web fügt sie deinen Aufgaben eine kleine Schaltfläche hinzu:

- **The Machine** bei einer Aufgabe, die auf deiner Machine bereits als Aufgabe erfasst ist. Damit öffnest du die Aufgabe mit ihrem Entwurf, den Ergebnissen und **Ausführen**.
- **An The Machine übergeben** bei einer deiner eigenen Aufgaben, die noch nicht als Aufgabe auf deiner Machine erfasst ist. Deine Machine übernimmt sie als Aufgabe und bereitet sie vor, sobald sie fällig wird.

Es wird nichts von selbst gesendet oder erledigt. Du bestätigst weiterhin jeden Schritt auf deiner Machine.

In Microsoft To Do wird die Schaltfläche für die gerade geöffnete Aufgabe angezeigt.

Die Erweiterung funktioniert mit den Aufgaben-Apps, die du verbunden hast: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) oder Google Tasks. Für Aufgaben, die deine Machine noch nicht übernommen hat, wird keine Schaltfläche angezeigt. Versuch es ein paar Minuten nach dem Hinzufügen noch einmal.

## Was die Erweiterung liest

Nur die IDs der Aufgaben auf diesen Seiten und die Adresse der geöffneten Aufgabe. Niemals den Titel einer Aufgabe, Notizen oder andere Inhalte der Seite. Die IDs werden nur an deine Machine gesendet. Gespeichert wird lediglich, mit welcher Machine die Erweiterung verbunden ist.

Die Erweiterung ist unabhängig von [Browserverlauf](browser.md) und fragt nicht nach Zugriff auf deinen Browserverlauf.

## Verbinden

1. Installiere The Machine: Tasks in Chrome oder Edge. Die Einstellungsseite wird geöffnet.
2. Melde dich im selben Browser bei deiner Machine an.
3. Gib die Adresse deiner Machine ein und klicke auf **Verbinden**.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Um die Verbindung zu trennen, klicke auf der Einstellungsseite der Erweiterung auf **Trennen** oder entferne die Erweiterung.

## Vor der Veröffentlichung im Store

Lade `the-machine-tasks-extension-<version>.zip` aus der neuesten Version auf [GitHub](https://github.com/Salesflare/TheMachine/releases) herunter und entpacke die Datei. Öffne `chrome://extensions` (in Edge `edge://extensions`), aktiviere **Entwicklermodus**, klicke auf **Entpackte Erweiterung laden** und wähle den entpackten Ordner aus.
