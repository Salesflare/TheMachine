---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf dein OK.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6a101153493bd0c6
---
## Was gelesen wird

Die Seiten, auf die deine Notion-Verbindung zugreifen kann. Sie übernimmt:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du teilnimmst, und Kommentare, in denen du erwähnt wirst. Ein Kommentar, der dich betrifft, wird zu einer Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe, und das Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Seiten, die du in den letzten 2 Tagen geschrieben oder bearbeitet hast, einschließlich ihres Textes. Eine nicht angekreuzte Checkbox, ein Handlungspunkt oder eine Nachfassnachricht nach einem Meeting kann zu einer Aufgabe werden. Alles andere dient als Kontext.
- Neue Seiten, die andere erstellen und die du sehen kannst, einschließlich ihres Textes. In einer Datenbank werden nur Zeilen übernommen, die eine App erstellt hat, zum Beispiel eine Notizen-App.
- Meetingnotizen: Notion-AI-Meetingnotizen und Transkriptseiten, die eine Notizen-App erstellt, zum Beispiel als Zeilen in einer Meeting-Datenbank. Sie erscheinen beim Meeting im **Kalender** mit dem Hinweis **Aus Notion**, wie Notizen aus Zoom oder Granola. Nur deine Handlungspunkte werden zu Aufgaben. Abgehakte Kästchen und Aufgaben für andere dienen als Kontext.
- Einen unaufdringlichen Hinweis, wenn jemand eine Seite ändert, deren Änderung du angefragt hast. Dabei gibt es nie einen Signalton.

Seiten funktionieren wie Notizen in [Obsidian](obsidian.md). Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und nur im Bereich der Aufgabe. Wenn du die Verbindung zum ersten Mal herstellst, dienen deine Seiten nur als Kontext und füllen deine Aufgaben nicht.

Wenn eine Aufgabe auf etwas hinweist, das du möglicherweise notiert hast, zum Beispiel eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine einmal deine Seiten, auch ältere Seiten anhand ihres Titels.

Der erste Abgleich umfasst die letzten 7 Tage. Danach werden ältere Seiten nach und nach als [Verlauf](history.md) übernommen, standardmäßig bis etwa ein Jahr zurück, damit deine Machine sie anhand ihrer Bedeutung finden kann. Sie werden nie zu Aufgaben. Personen werden über ihre E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft. Wenn Notion keine E-Mail-Adresse angibt, erfolgt die Verknüpfung nur über den vollständigen Namen, sofern genau eine Person in deinem Graph diesen Namen hat.

Wenn du Notion nur zum Erledigen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was damit möglich ist

Wenn eine Aufgabe oder ein Meeting eine andere Seite benötigt, liest deine Machine diese Seite, aber nur, während sie daran arbeitet. Von einer Datei auf einer Seite sieht sie nur den Namen. Seiten findet sie anhand ihres Titels, nicht anhand der Dateien darauf.

Für alles Folgende wartet deine Machine auf dein OK bei der jeweiligen Aufgabe:

- Auf einen Kommentar in der zugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Änderungen werden nur in die Seite geschrieben, so wie du sie gesehen hast. Wenn in der Zwischenzeit jemand Änderungen vorgenommen hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Dabei ändert sich nur ihr Status.

Seiten werden nie gelöscht, geteilt oder verschoben.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Setup-Seite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer musst du Notion zuerst mit deinem Konto koppeln.
2. Drücke **Mit Notion anmelden**, wähle deinen Arbeitsbereich und die Seiten aus, auf die Notion zugreifen darf, und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und der Name des Arbeitsbereichs angezeigt.

Für einen weiteren Arbeitsbereich fügst du Notion erneut hinzu.

## Stattdessen ein Token einfügen

Drücke unter **Oder füge ein Integrationstoken ein** auf **Token holen**. Notion öffnet die Integrationsseite: Erstelle eine interne Integration und erlaube ihr, Inhalte und Kommentare zu lesen und einzufügen sowie Nutzerinformationen mit E-Mail-Adressen zu lesen. Kopiere das Token, füge es ein und drücke **Verbinden**.

Teile deine Seiten anschließend in Notion über **Verbindungen** auf jeder Seite mit der Integration. Auf deinem eigenen Computer fragt auch `assistant connect notion` danach.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Notion, **Details** und dann **Trennen**. Was bereits übernommen wurde, bleibt erhalten.
- Auf einer gehosteten Machine kannst du die Verbindung auch über **Entfernen** daneben auf der Setup-Seite entfernen.

## Zugriff in Notion widerrufen

In Notion: **Einstellungen**, **Verbindungen** und dann The Machine trennen. Wenn du ein Token eingefügt hast, lösche die Integration auf der Integrationsseite.
