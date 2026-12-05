---
title: Notion
area: connections
summary: Kommentare, Erwähnungen und dir zugewiesene Aufgaben in Notion. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf dein OK.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 5f2725ec4c9b760a
---
## Was gelesen wird

Die Seiten, die deine Notion-Verbindung sehen kann. Sie ruft Folgendes ab:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du teilnimmst, und Kommentare, in denen du erwähnt wirst. Was deine Aufmerksamkeit braucht, wird zu einer Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe, und sein Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Neue Seiten, die jemand anderes hinzufügt und die du sehen kannst.
- Einen unaufdringlichen Hinweis, wenn jemand eine Seite ändert, die du bearbeiten lassen wolltest. Es gibt keinen Signalton.

Der erste Abgleich reicht 7 Tage zurück. Personen werden anhand ihrer E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft. Wenn Notion keine E-Mail-Adresse bereitstellt, erfolgt die Zuordnung nur anhand eines vollständigen Namens, der genau einer Person in deinem Graph entspricht.

Wenn du Notion nur zum Ausführen von Aktionen verwenden möchtest, deaktiviere **Kommentare und Erwähnungen lesen** unter **Details**.

## Was es tun kann

Wenn eine Aufgabe oder ein Meeting den Text einer Seite benötigt, liest deine Machine diese Seite, und zwar nur, während sie daran arbeitet. Von Dateien auf dieser Seite sieht sie nur den Namen. Seiten findet sie anhand ihres Titels, nicht anhand der darauf befindlichen Dateien.

Jede dieser Aktionen wartet in der jeweiligen Aufgabe auf dein OK:

- Auf einen Kommentar in der dazugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Deine Machine schreibt nur in die Seite, die du gesehen hast. Wenn jemand sie inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Nur ihr Status ändert sich.

Deine Machine löscht, teilt oder verschiebt niemals eine Seite.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Setup-Seite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer musst du deine Machine zuerst mit deinem Konto verknüpfen.
2. Drücke **Mit Notion anmelden**, wähle deinen Arbeitsbereich und die Seiten aus, die Notion sehen darf, und erlaube den Zugriff.
3. Zurück in The Machine prüft sie die Anmeldung sofort und zeigt den Namen des Arbeitsbereichs an.

Füge Notion für einen weiteren Arbeitsbereich erneut hinzu.

## Stattdessen ein Token einfügen

Drücke unter **Oder füge ein Integrationstoken ein** auf **Token holen**. Notion öffnet die Integrationsseite. Erstelle dort eine interne Integration, erlaube das Lesen und Einfügen von Inhalten und Kommentaren sowie das Lesen von Nutzerinformationen mit E-Mail-Adressen. Kopiere das Token, füge es ein und drücke **Verbinden**.

Teile deine Seiten dann in Notion über **Verbindungen** auf jeder Seite mit der Integration. Auf deinem eigenen Computer fragt `assistant connect notion` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Notion und wähle **Details** und dann **Trennen**. Bereits abgerufene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du Notion auch über **Entfernen** daneben auf der Setup-Seite entfernen.

## Zugriff in Notion widerrufen

Wähle in Notion **Einstellungen**, **Verbindungen** und trenne dann The Machine. Wenn du ein Token eingefügt hast, lösche die Integration auf der Integrationsseite.
