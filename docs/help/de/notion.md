---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf deine Freigabe.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 676fcb14df724776
---
## Was gelesen wird

Die Seiten, auf die deine Notion-Verbindung zugreifen kann. Sie übernimmt:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du teilnimmst, und Kommentare, in denen du erwähnt wirst. Ein Kommentar, der deine Aufmerksamkeit erfordert, wird zu einer Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe, und sein Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Seiten, die du in den letzten 2 Tagen geschrieben oder bearbeitet hast, einschließlich ihres Textes. Ein nicht abgehaktes Kontrollkästchen, ein To-do oder eine Nachfassaktion nach einem Meeting kann zu einer Aufgabe werden. Alles andere dient als Kontext.
- Neue Seiten, die andere hinzufügen und die du sehen kannst, einschließlich ihres Textes. In einer Datenbank werden nur Zeilen übernommen, die eine App erstellt hat, zum Beispiel eine Notizen-App.
- Meeting-Notizen: Notion-AI-Meeting-Notizen und Transkriptseiten, die eine Notizen-App erstellt, zum Beispiel als Zeilen in einer Meeting-Datenbank. Sie erscheinen beim Meeting im **Kalender**, gekennzeichnet mit **Aus Notion**, wie Notizen aus Zoom oder Granola. Nur Aufgaben, die dir zugewiesen sind, werden zu Aufgaben übernommen. Abgehakte Kästchen und Aufgaben für andere dienen als Kontext.
- Einen unaufdringlichen Hinweis, wenn jemand eine Seite ändert, die du ändern lassen wolltest. Es gibt dabei nie einen Signalton.

Seiten funktionieren wie Notizen in [Obsidian](obsidian.md). Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und nur im Bereich der Aufgabe. Wenn du eine Verbindung zum ersten Mal herstellst, werden deine Seiten nur als Kontext übernommen. So füllen sie nicht deine Aufgabenliste.

Wenn eine Aufgabe etwas betrifft, das du möglicherweise notiert hast, etwa eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine deine Seiten einmal, auch ältere Seiten anhand ihres Titels.

Die erste Synchronisierung reicht 7 Tage zurück. Personen werden deinem [Graph](graph.md) anhand ihrer E-Mail-Adresse zugeordnet. Wenn Notion keine E-Mail-Adresse angibt, erfolgt die Zuordnung nur anhand eines vollständigen Namens, der genau einer Person in deinem Graph entspricht.

Wenn du Notion nur zum Erledigen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was möglich ist

Wenn eine Aufgabe oder ein Meeting eine weitere Seite benötigt, liest deine Machine diese eine Seite, und zwar nur, während sie daran arbeitet. Von einer Datei auf einer Seite sieht sie nur den Namen. Seiten findet sie anhand ihres Titels, nicht anhand der darauf befindlichen Dateien.

Für all diese Aktionen wartet deine Machine auf deine Freigabe bei der jeweiligen Aufgabe:

- Auf einen Kommentar in der zugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Wähle **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Änderungen werden nur in die Seite geschrieben, die du gesehen hast. Wenn jemand die Seite inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Nur ihr Status wird geändert.

Seiten werden niemals gelöscht, geteilt oder verschoben.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Wähle **Mit Notion anmelden**, wähle deinen Workspace und die Seiten aus, auf die Notion zugreifen darf, und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und der Name des Workspaces angezeigt.

Wenn du einen weiteren Workspace verbinden möchtest, füge Notion erneut hinzu.

## Stattdessen ein Token einfügen

Wähle unter **Oder füge ein Integrationstoken ein** die Option **Token holen**. Notion öffnet die Integrationsseite: Erstelle eine interne Integration, erlaube ihr, Inhalte und Kommentare zu lesen und einzufügen sowie Nutzerinformationen einschließlich E-Mail-Adressen zu lesen. Kopiere das Token, füge es ein und wähle **Verbinden**.

Teile anschließend deine Seiten in Notion über **Verbindungen** auf jeder Seite mit der Integration. Auf deinem eigenen Computer fragt `assistant connect notion` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle Notion und dann **Details**. Wähle anschließend **Trennen**. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben **Entfernen** wählen.

## Zugriff in Notion widerrufen

Wähle in Notion **Einstellungen**, **Verbindungen** und trenne dann The Machine. Wenn du ein Token eingefügt hast, lösche die Integration auf der Integrationsseite.
