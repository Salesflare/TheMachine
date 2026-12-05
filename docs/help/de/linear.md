---
title: Linear
area: connections
summary: Deine Linear-Vorgänge, Erwähnungen, Kommentare, Reviews und Fälligkeitstermine. Kommentare, Status- und Zuweisungsänderungen sowie neue Vorgänge warten auf dein OK.
covers: connector:linear
code: connectors/linear.py, linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: 6176859bb522b662
---
## Was gelesen wird

Dein eigener Linear-Posteingang und die Vorgänge, die dir zugewiesen sind. Dazu gehören:

- Dir zugewiesene Vorgänge: neue Vorgänge sowie solche, deren Status, Fälligkeitsdatum oder Titel sich geändert hat. Wird ein Vorgang in Linear erledigt oder abgebrochen, wird die zugehörige Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Erwähnungen von dir sowie Kommentare und Antworten zu Vorgängen, denen du folgst.
- Review-Anfragen und Vorgänge, die der Triage hinzugefügt wurden.
- Erinnerungen an Fälligkeitstermine.

Ein Vorgang wird nur dann zu einer Aufgabe, wenn sein Inhalt zeigt, dass du dich darum kümmern musst. Deine eigenen Änderungen werden nie übernommen. Der erste Abgleich reicht 7 Tage zurück. Personen werden anhand der E-Mail-Adresse, die Linear für sie anzeigt, mit deinem [Graph](graph.md) verknüpft.

Damit Linear nur für Aufgaben verwendet wird, deaktiviere **Vorgänge lesen** unter **Details**.

## Was damit möglich ist

Jede dieser Aktionen wartet bei der zugehörigen Aufgabe auf dein OK:

- Einen Kommentar zum betreffenden Vorgang schreiben oder auf einen Kommentar im Thread antworten. Der Beitrag erscheint von dir.
- Den Status des Vorgangs auf einen der Status seines Teams ändern.
- Den Vorgang einem Teammitglied oder dir zuweisen.
- Einen neuen Vorgang in einem deiner Teams erstellen.

Vorgänge werden nie gelöscht, archiviert oder in ein anderes Team verschoben.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Linear. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Linear. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto verbinden.
2. Wähle **Mit Linear anmelden**, dann deinen Workspace und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und der Name des Workspace angezeigt.

Für einen weiteren Workspace kannst du Linear erneut hinzufügen. Wähle wie bei jeder Verbindung **Arbeit** oder **Privat**.

## Stattdessen einen API-Schlüssel einfügen

Unter **Oder füge einen API-Schlüssel ein** wähle **Token holen**. Linear öffnet **Einstellungen** und **Sicherheit und Zugriff**. Erstelle einen persönlichen API-Schlüssel, kopiere ihn, füge ihn ein und wähle **Verbinden**. Auf deinem eigenen Computer wird auch dort danach gefragt: `assistant connect linear`.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, Linear öffnen, **Details** und dann **Trennen**. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben **Entfernen** wählen.

## Zugriff in Linear widerrufen

Öffne in Linear **Einstellungen** und **Sicherheit und Zugriff**. Widerrufe dort den Zugriff von The Machine unter „Autorisierte Anwendungen“. Wenn du einen API-Schlüssel eingefügt hast, widerrufe ihn auf derselben Seite.
