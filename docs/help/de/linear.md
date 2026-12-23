---
title: Linear
area: connections
summary: Deine Linear-Vorgänge, Erwähnungen, Kommentare, Review-Anfragen und Fälligkeitstermine. Kommentare, Status- und Zuständigkeitsänderungen sowie neue Vorgänge warten auf dein OK.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## Was gelesen wird

Dein eigener Linear-Posteingang und die dir zugewiesenen Vorgänge. Erfasst werden:

- Dir zugewiesene Vorgänge: neue Vorgänge sowie Vorgänge, deren Status, Fälligkeitsdatum oder Titel sich geändert hat. Wenn ein Vorgang in Linear erledigt oder abgebrochen wird, wird die zugehörige Aufgabe automatisch geschlossen. **Rückgängig** öffnet sie wieder.
- Erwähnungen von dir sowie Kommentare und Antworten zu Vorgängen, denen du folgst.
- Review-Anfragen und Vorgänge, die der Triage hinzugefügt wurden.
- Erinnerungen an Fälligkeitstermine.

Jeder Eintrag wird nur dann zu einer Aufgabe, wenn der Inhalt zeigt, dass du dich darum kümmern musst. Deine eigenen Änderungen werden nicht übernommen. Der erste Abgleich reicht 7 Tage zurück. Personen werden anhand der E-Mail-Adresse, die Linear für sie anzeigt, mit deinem [Graph](graph.md) verknüpft.

Wenn du Linear nur zum Ausführen von Aktionen verwenden möchtest, deaktiviere unter „**Details**“ die Option **Vorgänge lesen**.

## Was es tun kann

Bei jeder dieser Aktionen wartet die Aufgabe auf dein OK:

- Einen Kommentar zum betreffenden Vorgang schreiben oder in einem Kommentar-Thread antworten. Der Kommentar wird in deinem Namen veröffentlicht.
- Den Status des Vorgangs in einen der Status seines Teams ändern.
- Den Vorgang einer Person aus dem Team oder dir zuweisen.
- Einen neuen Vorgang in einem deiner Teams erstellen.

Vorgänge werden niemals gelöscht, archiviert oder in ein anderes Team verschoben.

## Verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Linear. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Linear. Auf deinem eigenen Computer musst du Linear zuerst mit deinem Konto koppeln.
2. Klicke auf **Mit Linear anmelden**, wähle deinen Arbeitsbereich aus und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und der Name des Arbeitsbereichs angezeigt.

Für einen weiteren Arbeitsbereich fügst du Linear erneut hinzu. Wähle wie bei jeder Verbindung **Arbeit** oder **Privat**.

## Stattdessen einen API-Schlüssel einfügen

Klicke unter **Oder füge einen API-Schlüssel ein** auf **Token holen**. Linear öffnet **Einstellungen**, **Sicherheit & Zugriff**: Erstelle einen persönlichen API-Schlüssel, kopiere ihn, füge ihn ein und klicke auf **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect linear` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Linear und wähle **Details** und dann **Trennen**. Was bereits übernommen wurde, bleibt erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Linear auf **Entfernen** klicken.

## Zugriff in Linear widerrufen

In Linear: **Einstellungen**, **Sicherheit & Zugriff** und dann unter „**Autorisierte Anwendungen**“ den Zugriff von The Machine widerrufen. Bei einem eingefügten API-Schlüssel widerrufst du den Schlüssel auf derselben Seite.
