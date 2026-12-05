---
title: The Machine: Tasks
area: connections
summary: Eine Browsererweiterung, die The Machine in Todoist, Microsoft To Do und Google Tasks im Web zu deinen Aufgaben hinzufügt.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## Was die Erweiterung macht

In Todoist, Microsoft To Do und Google Tasks im Web fügt sie deinen Aufgaben eine kleine Schaltfläche hinzu:

- **The Machine** bei einer Aufgabe, die auf deiner Machine als Aufgabe geführt wird. Damit öffnest du diese Aufgabe mit ihrem Entwurf, den Ergebnissen und **Ausführen**.
- **An The Machine übergeben** bei einer deiner eigenen Aufgaben, die noch keine Aufgabe ist. Deine Machine übernimmt sie als Aufgabe und bereitet sie vor, sobald sie fällig wird.

Nichts wird automatisch gesendet oder erledigt. Du bestätigst weiterhin jeden Schritt auf deiner Machine.

Auch für die gerade geöffnete Aufgabe gibt es unten rechts eine Schaltfläche. In Microsoft To Do gibt es nur diese.

Die Erweiterung funktioniert mit den Aufgaben-Apps, die du verbunden hast: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) oder Google Tasks. Für eine Aufgabe, die deine Machine noch nicht übernommen hat, wird keine Schaltfläche angezeigt. Versuch es ein paar Minuten nach dem Hinzufügen noch einmal.

## Was die Erweiterung liest

Nur die IDs der Aufgaben auf diesen Seiten und die Adresse der gerade geöffneten Aufgabe. Niemals den Titel oder die Notizen einer Aufgabe oder andere Inhalte der Seite. Die IDs werden nur an deine Machine gesendet. Gespeichert wird nur, mit welcher Machine die Erweiterung verbunden ist.

Die Erweiterung ist unabhängig von [Browserverlauf](browser.md) und fordert keinen Zugriff auf deinen Browserverlauf an.

## Verbinden

1. Installiere The Machine: Tasks in Chrome oder Edge. Die Einstellungsseite wird geöffnet.
2. Melde dich im selben Browser bei deiner Machine an.
3. Gib die Adresse deiner Machine ein und klicke auf **Verbinden**.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Wenn du die Verbindung herstellst, bittet dich die Erweiterung um Zugriff auf diese Adresse.

Um die Verbindung zu trennen, klicke auf **Trennen** auf der Einstellungsseite der Erweiterung oder entferne die Erweiterung.

## Bevor die Erweiterung im Store ist

Lade `the-machine-tasks-extension-<version>.zip` aus der neuesten Version auf [GitHub](https://github.com/Salesflare/TheMachine/releases) herunter und entpacke es. Öffne `chrome://extensions` (in Edge: `edge://extensions`), aktiviere den Entwicklermodus, klicke auf „Entpackte Erweiterung laden“ und wähle den entpackten Ordner aus.
