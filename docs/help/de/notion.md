---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf deine Freigabe.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: df62086ee292d86b
---
## Was gelesen wird

Die Seiten, auf die deine Notion-Verbindung zugreifen kann. Sie umfasst:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du beteiligt bist, und Kommentare, in denen du erwähnt wirst. Ein Kommentar, der deine Aufmerksamkeit braucht, wird zu einer Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe und sein Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Seiten, die du in den letzten 2 Tagen geschrieben oder bearbeitet hast, samt Text. Ein nicht angekreuztes Kontrollkästchen, eine Maßnahme oder ein Nachfasspunkt nach einem Meeting kann zu einer Aufgabe werden. Alles andere dient als Kontext.
- Neue Seiten, die andere erstellen und die du sehen kannst, samt Text. In einer Datenbank sind das nur Zeilen, die eine App erstellt hat, zum Beispiel eine Notiz-App.
- Meeting-Notizen: Notion AI-Meeting-Notizen und Transkriptseiten, die eine Notiz-App erstellt, zum Beispiel als Zeilen in einer Meeting-Datenbank. Sie erscheinen beim Meeting im **Kalender** und sind mit **Aus Notion** gekennzeichnet, wie Notizen aus Zoom oder Granola. Nur deine eigenen Maßnahmen werden zu Aufgaben. Abgehakte Kästchen und Aufgaben für andere dienen als Kontext.
- Einen unaufdringlichen Hinweis, wenn jemand eine Seite ändert, deren Änderung du in Auftrag gegeben hast. Es gibt keinen Signalton.

Seiten funktionieren wie [Obsidian](obsidian.md)-Notizen. Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und nur im Bereich der Aufgabe. Bei einer Datei auf einer Seite sieht sie nur den Namen. Sie findet Seiten anhand ihres Titels, nicht anhand der Dateien darauf.

Wenn du eine Seite löschst, in den Papierkorb verschiebst oder nicht mehr mit The Machine teilst, vergisst deine Machine sie bei einer späteren Prüfung: ihren Text, frühere Versionen und Kommentare.

Wenn eine Aufgabe auf etwas verweist, das du vielleicht notiert hast, etwa eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine einmalig deine Seiten, auch ältere anhand ihres Titels.

Der erste Abgleich reicht 7 Tage zurück. Danach werden ältere Seiten nach und nach als [Verlauf](history.md) übernommen, standardmäßig etwa ein Jahr zurück, damit deine Machine sie anhand ihrer Bedeutung finden kann. Sie werden nie zu Aufgaben. Personen werden anhand ihrer E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft. Wenn Notion keine E-Mail-Adresse weitergibt, geschieht das nur anhand des vollständigen Namens, wenn genau eine Person in deinem Graph diesen Namen hat.

Wenn du Notion nur zum Erledigen von Aufgaben nutzen willst, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was möglich ist

Wenn eine Aufgabe oder ein Meeting eine andere Seite benötigt, liest deine Machine diese eine Seite, aber nur, während sie daran arbeitet. Von einer Datei auf einer Seite sieht sie nur den Namen. Sie findet Seiten anhand ihres Titels, nicht anhand der Dateien darauf.

Für alles Folgende wartet deine Machine auf deine Freigabe bei der jeweiligen Aufgabe:

- Auf einen Kommentar in der zugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Tippe auf **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann auf **Speichern**. Deine Machine schreibt nur in die Seite, so wie du sie gesehen hast. Wenn jemand sie inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Dabei ändert sich nur ihr Status.

Sie löscht, teilt oder verschiebt niemals eine Seite.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer musst du deine Machine zuerst mit deinem Konto koppeln.
2. Tippe auf **Bei Notion anmelden**, wähle deinen Arbeitsbereich und die Seiten aus, die deine Machine sehen darf, und erlaube den Zugriff.
3. Zurück in The Machine prüft sie die Anmeldung sofort und zeigt den Namen des Arbeitsbereichs an.

Für einen weiteren Arbeitsbereich fügst du Notion erneut hinzu.

## Stattdessen ein Token einfügen

Tippe unter **Oder füge ein Integrationstoken ein** auf **Token holen**. Notion öffnet die Integrationsseite: Erstelle eine interne Integration und erlaube ihr, Inhalte und Kommentare zu lesen und einzufügen sowie Nutzerinformationen mit E-Mail-Adressen zu lesen. Kopiere das Token, füge es ein und tippe auf **Verbinden**.

Teile deine Seiten anschließend in Notion über **Verbindungen** auf jeder Seite mit der Integration. Auf deinem eigenen Computer fragt `assistant connect notion` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Notion und tippe auf **Details** und dann auf **Trennen**. Was bereits übernommen wurde, bleibt erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben auf **Entfernen** tippen.

## Zugriff in Notion widerrufen

Gehe in Notion zu **Einstellungen**, **Verbindungen** und trenne dann The Machine. Bei einem eingefügten Token: Lösche die Integration auf der Integrationsseite.
