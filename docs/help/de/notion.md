---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf dein OK.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 046715c134d0496a
---
## Was gelesen wird

Die Seiten, die deine Notion-Verbindung sehen kann. Sie bringt Folgendes mit:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du teilnimmst, und Kommentare, in denen du erwähnt wirst. Was deine Aufmerksamkeit braucht, wird zu einer Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe, und sein Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** wird sie wieder geöffnet.
- Seiten, die du in den letzten 2 Tagen geschrieben oder bearbeitet hast, samt Inhalt. Ein offenes Kontrollkästchen, eine Aufgabe oder ein Follow-up nach einem Meeting kann zu einer Aufgabe werden. Alles andere dient als Kontext.
- Neue Seiten mit ihrem Inhalt, die andere hinzufügen und die du sehen kannst. In einer Datenbank sind es nur Zeilen, die eine App erstellt hat, zum Beispiel eine Notizen-App.
- Meeting-Notizen: Notion-AI-Meeting-Notizen und Transkriptseiten, die eine Notizen-App schreibt, zum Beispiel als Zeilen in einer Meeting-Datenbank. Sie erscheinen beim Meeting im **Kalender**, gekennzeichnet als **Aus Notion**, wie Notizen aus Zoom oder Granola. Nur Aufgaben, die dir gehören, werden zu Aufgaben. Abgehakte Kästchen und Aufgaben für andere dienen als Kontext.
- Einen unaufdringlichen Hinweis, wenn jemand eine Seite ändert, die du ändern lassen wolltest. Es gibt nie einen Signalton.

Seiten funktionieren wie Notizen in [Obsidian](obsidian.md). Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und nur im jeweiligen Aufgabenbereich. Wenn du die Verbindung zum ersten Mal herstellst, werden deine Seiten nur als Kontext übernommen, damit sie deine Aufgabenliste nicht füllen.

Wenn du eine Seite löschst, in den Papierkorb verschiebst oder nicht mehr mit The Machine teilst, vergisst deine Machine sie bei einer späteren Prüfung: ihren Inhalt, frühere Versionen und Kommentare.

Wenn eine Aufgabe etwas aufgreift, das du vielleicht notiert hast, etwa eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine einmal deine Seiten, auch ältere, anhand ihres Titels.

Der erste Abgleich umfasst die letzten 7 Tage. Danach werden ältere Seiten nach und nach als [Verlauf](history.md) übernommen, standardmäßig etwa ein Jahr zurück, damit deine Machine sie anhand ihrer Bedeutung finden kann. Sie werden nie zu Aufgaben. Personen werden anhand ihrer E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft. Wenn Notion keine E-Mail-Adresse teilt, erfolgt die Verknüpfung nur über den vollständigen Namen, wenn genau eine Person in deinem Graph diesen Namen hat.

Wenn du die Verbindung nur zum Erledigen von Aufgaben nutzen willst, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was möglich ist

Wenn eine Aufgabe oder ein Meeting eine andere Seite benötigt, liest deine Machine diese eine Seite, aber nur, während sie daran arbeitet. Von einer Datei auf einer Seite sieht sie nur den Namen. Sie findet Seiten anhand ihres Titels, nicht anhand der Dateien darauf.

Für jede dieser Aktionen wartet deine Machine auf dein OK für die jeweilige Aufgabe:

- Auf einen Kommentar in der zugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Drücke auf **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann auf **Speichern**. Geschrieben wird nur in die Seite, so wie du sie gesehen hast. Wenn jemand sie inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Nur ihr Status wird geändert.

Seiten werden nie gelöscht, geteilt oder verschoben.

## Verbindung herstellen

1. Öffne im Dashboard **Verbindungen** > **Dokumente und Dateien** > Notion. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen** > Notion. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto verbinden.
2. Drücke auf **Bei Notion anmelden**, wähle deinen Workspace und die Seiten aus, die sie sehen darf, und erlaube den Zugriff.
3. Zurück in The Machine prüft sie die Anmeldung sofort und zeigt den Namen des Workspaces an.

Um einen weiteren Workspace hinzuzufügen, füge Notion erneut hinzu.

## Stattdessen ein Token einfügen

Drücke unter **Oder füge ein Integrationstoken ein** auf **Token holen**. Notion öffnet die Integrationsseite: Erstelle eine interne Integration, erlaube das Lesen und Einfügen von Inhalten und Kommentaren sowie das Lesen von Nutzerinformationen mit E-Mail-Adressen. Kopiere das Token, füge es ein und drücke auf **Verbinden**.

Teile deine Seiten anschließend in Notion über **Verbindungen** auf jeder Seite mit der Integration. Seiten unterhalb einer geteilten Seite werden ebenfalls freigegeben. Wenn sie fast keine Seiten sieht, weist ihre Karte unter **Verbindungen** darauf hin. Auf deinem eigenen Computer fragt `assistant connect notion` ebenfalls danach.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, wähle Notion und dann **Details**. Drücke anschließend auf **Trennen**. Was bereits übernommen wurde, bleibt erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben auf **Entfernen** drücken.

## Zugriff in Notion widerrufen

Öffne in Notion **Einstellungen** > **Verbindungen** und trenne dann The Machine. Wenn du ein Token eingefügt hast, lösche die Integration auf der Integrationsseite.
