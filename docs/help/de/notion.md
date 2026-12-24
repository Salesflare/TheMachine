---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf dein Okay.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 2ef457acf5f2edc0
---
## Was gelesen wird

Die Seiten, auf die deine Notion-Verbindung zugreifen kann. Dazu gehören:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du teilnimmst, und Kommentare, in denen du erwähnt wirst. Was deine Aufmerksamkeit braucht, wird zu einer Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe, und sein Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Seiten, die du in den letzten 2 Tagen geschrieben oder bearbeitet hast, samt Text. Ein nicht abgehaktes Kästchen, ein Aktionspunkt oder eine Nachfassnachricht nach einem Meeting kann zu einer Aufgabe werden. Alles andere dient als Kontext.
- Neue Seiten, die andere hinzufügen und die du sehen kannst, samt Text. In einer Datenbank sind es nur Einträge, die eine App erstellt hat, etwa eine Notiz-App.
- Meeting-Notizen: Notion-AI-Meeting-Notizen und Transkriptseiten, die eine Notiz-App erstellt, zum Beispiel als Einträge in einer Meeting-Datenbank. Sie erscheinen beim Meeting im **Kalender**, gekennzeichnet mit **Aus Notion**, wie Notizen aus Zoom oder Granola. Nur Aktionspunkte, die dich betreffen, werden zu Aufgaben. Abgehakte Kästchen und Aufgaben für andere dienen als Kontext.
- Ein unaufdringlicher Hinweis, wenn jemand eine Seite ändert, deren Änderung du angefragt hast. Er löst nie einen Ton aus.

Seiten funktionieren wie [Obsidian](obsidian.md)-Notizen. Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und nur in deren Bereich. Wenn du die Verbindung zum ersten Mal herstellst, dienen deine Seiten nur als Kontext und füllen deine Aufgaben nicht.

Wenn du eine Seite löschst, in den Papierkorb verschiebst oder nicht mehr mit The Machine teilst, vergisst deine Machine sie bei einer späteren Prüfung: ihren Text, frühere Versionen und Kommentare.

Wenn eine Aufgabe auf etwas verweist, das du vielleicht notiert hast, etwa eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine deine Seiten einmal, auch ältere Seiten anhand ihres Titels.

Der erste Abgleich umfasst die letzten 7 Tage. Danach werden ältere Seiten nach und nach als [Verlauf](history.md) übernommen, standardmäßig etwa ein Jahr zurück, damit deine Machine sie nach ihrer Bedeutung finden kann. Sie werden nie zu Aufgaben. Personen werden über ihre E-Mail-Adresse deinem [Graph](graph.md) zugeordnet. Wenn Notion keine E-Mail-Adresse teilt, geht das nur über einen vollständigen Namen, der genau einer Person in deinem Graph zugeordnet ist.

Wenn du Notion nur zum Erledigen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was die Verbindung kann

Wenn eine Aufgabe oder ein Meeting eine andere Seite benötigt, liest deine Machine diese Seite, aber nur während sie daran arbeitet. Von einer Datei auf einer Seite sieht sie nur den Namen. Sie findet Seiten anhand ihres Titels, nicht anhand der Dateien darauf.

Für jede dieser Aktionen brauchst du erst dein Okay bei der zugehörigen Aufgabe:

- Auf einen Kommentar in der jeweiligen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Deine Machine schreibt nur in die Seite, so wie du sie gesehen hast. Wenn sie inzwischen jemand geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Dabei ändert sich nur ihr Status.

Sie löscht, teilt oder verschiebt niemals eine Seite.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer verbindest du deine Machine zuerst mit deinem Konto.
2. Drücke **Mit Notion anmelden**, wähle deinen Arbeitsbereich und die Seiten aus, die deine Machine sehen darf, und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort geprüft und der Name des Arbeitsbereichs angezeigt.

Für einen weiteren Arbeitsbereich fügst du Notion erneut hinzu.

## Stattdessen ein Token einfügen

Unter **Oder füge ein Integrationstoken ein** drücke **Token holen**. Notion öffnet seine Integrationsseite: Erstelle eine interne Integration, erlaube das Lesen und Einfügen von Inhalten und Kommentaren sowie das Lesen von Nutzerinformationen mit E-Mail-Adressen. Kopiere das Token, füge es ein und drücke **Verbinden**.

Teile anschließend deine Seiten in Notion unter **Verbindungen** auf jeder Seite mit der Integration. Auf deinem eigenen Computer fragt `assistant connect notion` ebenfalls danach.

## Verbindung trennen

- Im Dashboard: **Verbindungen**, öffne Notion und wähle **Details** und dann **Trennen**. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du sie auch über **Entfernen** neben Notion auf der Einrichtungsseite entfernen.

## Zugriff in Notion widerrufen

Wähle in Notion **Einstellungen**, dann **Verbindungen** und trenne die Verbindung zu The Machine. Bei einem eingefügten Token: Lösche die Integration auf der Integrationsseite.
