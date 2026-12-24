---
title: The Machine: Tasks
area: connections
summary: Eine Browsererweiterung, die The Machine in Todoist, Microsoft To Do und Google Tasks im Web mit deinen Aufgaben verknüpft.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## Was die Erweiterung macht

In Todoist, Microsoft To Do und Google Tasks im Web zeigt die Erweiterung den Status deiner Machine in der Aufgabenzeile neben dem Datum und in den Details der geöffneten Aufgabe an:

- Einen Status wie **Entwurf bereit**, **Deine Antwort erforderlich** oder **Wartet auf andere**. Wähle ihn aus, um den Entwurf, das Ergebnis oder die Frage zu sehen, ohne die Liste zu verlassen.
- **An The Machine übergeben** bei einer deiner eigenen Aufgaben, die noch keine Aufgabe ist. Deine Machine übernimmt sie als Aufgabe und bereitet sie vor, wie eine Aufgabe, die fällig wird.

Lies den Entwurf bis zum Ende, falls nötig, damit **Senden** verfügbar wird. Mit **Ausführen** kannst du die Arbeit starten, wenn diese Option angezeigt wird. Über **Bearbeiten** öffnest du die Aufgabe auf deiner Machine. Dort kannst du Fragen beantworten, Entwürfe ändern und Schritte prüfen, für die eine größere Ansicht hilfreich ist.

Mit **Zurückstellen** legst du fest, wann die Aufgabe wieder angezeigt wird. Mit **Nicht nötig** kannst du sie verwerfen und mit **Rückgängig** die Aktion rückgängig machen. Drücke Escape oder klicke außerhalb des Pop-ups, um es zu schließen.

Solange die Erweiterung verbunden ist, ersetzt der Status in den Notizen der Aufgabe die Zeile **In The Machine öffnen**. Ohne die Erweiterung öffnet der Link weiterhin die Aufgabe. Ältere Kopien werden beim Synchronisieren entfernt. Deine eigenen Notizen bleiben erhalten.

Die Erweiterung funktioniert mit den verbundenen Aufgaben-Apps: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) oder [Google Tasks](google-tasks.md). Aufgaben, die deine Machine noch nicht übernommen hat, haben keine Schaltfläche. Versuch es ein paar Minuten nach dem Hinzufügen noch einmal.

## Was die Erweiterung liest

Die Erweiterung sendet nur Aufgaben-IDs an deine Machine. Sie erkennt den Link und den alten Marker in den angezeigten Notizen auf der Seite, um sie lokal auszublenden. Sie sendet weder deine Notizen noch Aufgabentitel von diesen Websites und speichert nur die Verbindung zu deiner Machine.

Die Erweiterung ist von [Browserverlauf](browser.md) getrennt und fragt nicht nach Zugriff auf deinen Browserverlauf.

## Erweiterung verbinden

1. Installiere [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) aus dem Chrome Web Store. Auch Edge, Brave und Arc installieren sie von dort. Anschließend wird die Einstellungsseite geöffnet.
2. Melde dich im selben Browser bei deiner Machine an.
3. Gib die Adresse deiner Machine ein und wähle **Verbinden**.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Wenn du die Verbindung herstellst, fragt die Erweiterung nach Zugriff auf diese Adresse.

Um die Verbindung zu trennen, wähle auf der Einstellungsseite der Erweiterung **Trennen** oder entferne die Erweiterung.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store wird automatisch aktualisiert.
