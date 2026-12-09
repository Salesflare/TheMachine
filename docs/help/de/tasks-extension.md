---
title: The Machine: Tasks
area: connections
summary: Eine Browsererweiterung, die The Machine in Todoist, Microsoft To Do und Google Tasks im Web zu deinen Aufgaben bringt.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## Das kann sie

In Todoist, Microsoft To Do und Google Tasks im Web fügt sie deinen Aufgaben eine kleine Schaltfläche hinzu:

- **The Machine** bei einer Aufgabe, die auf deiner Machine eine Aufgabe ist. Damit öffnest du diese Aufgabe mit ihrem Entwurf, den Ergebnissen und **Ausführen**.
- **An The Machine übergeben** bei einer deiner eigenen Aufgaben, die noch keine Aufgabe ist. Deine Machine übernimmt sie als Aufgabe und bereitet sie vor, wie eine Aufgabe, die fällig wird.

Es wird nichts automatisch gesendet oder erledigt. Du bestätigst jeden Schritt weiterhin auf deiner Machine.

Auch bei der geöffneten Aufgabe erscheint unten rechts eine Schaltfläche. In Microsoft To Do erscheint nur diese.

Die Erweiterung funktioniert mit den Aufgaben-Apps, die du verbunden hast: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) oder [Google Tasks](google-tasks.md). Bei Aufgaben, die deine Machine noch nicht übernommen hat, erscheint keine Schaltfläche. Versuch es ein paar Minuten nach dem Hinzufügen noch einmal.

## Welche Daten sie liest

Nur die IDs der Aufgaben auf diesen Seiten und die Adresse der geöffneten Aufgabe. Niemals den Titel einer Aufgabe, Notizen oder andere Inhalte der Seite. Die IDs werden nur an deine Machine gesendet. Gespeichert wird nur, mit welcher Machine die Erweiterung verbunden ist.

Die Erweiterung ist unabhängig von [Browserverlauf](browser.md) und fragt nicht nach Zugriff auf deinen Browserverlauf.

## Verbinden

1. Installiere [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) aus dem Chrome Web Store. Auch Edge, Brave und Arc installieren die Erweiterung von dort. Die Einstellungsseite wird geöffnet.
2. Melde dich im selben Browser auf deiner Machine an.
3. Gib die Adresse deiner Machine ein und wähle **Verbinden**.

Eine Machine auf deinem eigenen Computer braucht eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Um die Verbindung zu trennen, wähle auf der Einstellungsseite der Erweiterung **Trennen** oder entferne die Erweiterung.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store wird automatisch aktualisiert.
