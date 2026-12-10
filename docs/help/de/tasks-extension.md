---
title: The Machine: Tasks
area: connections
summary: Eine Browsererweiterung, die The Machine für deine Aufgaben in Todoist, Microsoft To Do und Google Tasks im Web verfügbar macht.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## Was sie tut

In Todoist, Microsoft To Do und Google Tasks im Web zeigt die Erweiterung den Status deiner Machine in der Aufgabenzeile neben dem Datum und in den Details der geöffneten Aufgabe an:

- Einen Status wie **Entwurf bereit**, **Deine Antwort erforderlich** oder **Wartet auf andere**. Wähle ihn aus, um den Entwurf, das Ergebnis oder die Frage zu sehen, ohne die Liste zu verlassen.
- **An The Machine übergeben** bei einer deiner eigenen Aufgaben, die noch keine Aufgabe ist. Deine Machine übernimmt sie als Aufgabe und bereitet sie vor, wie eine Aufgabe, die bald fällig wird.

Lies den Entwurf bis zum Ende, falls nötig, damit **Senden** verfügbar wird. Mit **Ausführen** startest du die Arbeit, wenn diese Option angeboten wird. Über **Bearbeiten** öffnest du die Aufgabe auf deiner Machine. Dort kannst du Fragen beantworten, Entwürfe ändern und Schritte prüfen, für die du mehr Platz brauchst.

Mit **Zurückstellen** legst du fest, wann sie wieder angezeigt wird. Mit **Nicht nötig** kannst du sie verwerfen. Über **Rückgängig** machst du das rückgängig. Drücke Escape oder klicke außerhalb des Pop-ups, um es zu schließen.

Solange die Erweiterung verbunden ist, ersetzt der Status die Zeile **In The Machine öffnen** in den Notizen der Aufgabe. Auch ohne Erweiterung öffnet der Link weiterhin die Aufgabe. Ältere Einträge werden beim Synchronisieren bereinigt. Deine eigenen Notizen bleiben erhalten.

Die Erweiterung funktioniert mit den Aufgaben-Apps, die du verbunden hast: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) oder [Google Tasks](google-tasks.md). Bei Aufgaben, die deine Machine noch nicht übernommen hat, wird keine Schaltfläche angezeigt. Versuche es ein paar Minuten nach dem Hinzufügen noch einmal.

## Welche Daten sie liest

Die Erweiterung sendet nur Aufgaben-IDs an deine Machine. Sie erkennt den Link und ältere Markierungen in den angezeigten Notizen auf der Seite und blendet sie lokal aus. Deine Notizen oder Aufgabentitel von diesen Websites werden nicht gesendet. Gespeichert wird nur die Verbindung zu deiner Machine.

Die Erweiterung ist von [Browserverlauf](browser.md) getrennt und fragt nicht nach Zugriff auf deinen Browserverlauf.

## Erweiterung verbinden

1. Installiere [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) aus dem Chrome Web Store. Auch Edge, Brave und Arc installieren die Erweiterung von dort. Anschließend öffnet sich die Einstellungsseite.
2. Melde dich im selben Browser bei deiner Machine an.
3. Gib die Adresse deiner Machine ein und klicke auf **Verbinden**.

Eine Machine auf deinem eigenen Computer braucht eine `https`-Adresse. Wenn du die Verbindung herstellst, fragt die Erweiterung nach Zugriff auf diese Adresse.

Um die Verbindung zu trennen, klicke auf **Trennen** auf der Einstellungsseite der Erweiterung oder entferne die Erweiterung.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei installiert? Entferne diese Version und installiere die aus dem Store. Nur die Store-Version wird automatisch aktualisiert.
