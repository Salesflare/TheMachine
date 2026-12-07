---
title: The Machine: Tasks
area: connections
summary: Eine Browsererweiterung, die The Machine zu deinen Aufgaben in Todoist, Microsoft To Do und Google Tasks im Web hinzufügt.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## Was die Erweiterung macht

In Todoist, Microsoft To Do und Google Tasks im Web fügt sie deinen Aufgaben eine kleine Schaltfläche hinzu:

- **The Machine** bei einer Aufgabe, die auf deiner Machine bereits als Aufgabe angelegt ist. Die Schaltfläche öffnet diese Aufgabe mit ihrem Entwurf, den Ergebnissen und **Ausführen**.
- **An The Machine übergeben** bei einer deiner eigenen Aufgaben, die noch nicht als Aufgabe auf deiner Machine angelegt ist. Deine Machine übernimmt sie als Aufgabe und bereitet sie vor, wie eine Aufgabe, die fällig wird.

Nichts wird von selbst gesendet oder ausgeführt. Du bestätigst weiterhin jeden Schritt auf deiner Machine.

Auch für die gerade geöffnete Aufgabe erscheint unten rechts eine Schaltfläche. In Microsoft To Do gibt es nur diese.

Die Erweiterung funktioniert mit den Aufgaben-Apps, die du verbunden hast: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) oder Google Tasks. Für Aufgaben, die deine Machine noch nicht übernommen hat, erscheint keine Schaltfläche. Versuch es ein paar Minuten nach dem Hinzufügen noch einmal.

## Was die Erweiterung liest

Nur die IDs der Aufgaben auf diesen Seiten und die Adresse der gerade geöffneten Aufgabe. Niemals den Titel oder die Notizen einer Aufgabe oder andere Inhalte der Seite. Die Erweiterung sendet die IDs nur an deine Machine und speichert nur, mit welcher Machine sie verbunden ist.

Sie ist eine separate Erweiterung von [Browserverlauf](browser.md) und fordert keinen Zugriff auf deinen Verlauf an.

## Verbinden

1. Installiere [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) aus dem Chrome Web Store. Auch Edge, Brave und Arc installieren die Erweiterung von dort. Die Einstellungsseite wird geöffnet.
2. Melde dich im selben Browser bei deiner Machine an.
3. Gib die Adresse deiner Machine ein und klicke auf **Verbinden**.

Eine Machine auf deinem eigenen Computer braucht eine `https`-Adresse. Wenn du die Erweiterung verbindest, fragt sie nach Zugriff auf diese Adresse.

Zum Beenden klicke auf der Einstellungsseite der Erweiterung auf **Trennen** oder entferne die Erweiterung.

Hast du die Erweiterung vor ihrem Eintrag im Store manuell aus einer ZIP-Datei installiert? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store wird automatisch aktualisiert.
