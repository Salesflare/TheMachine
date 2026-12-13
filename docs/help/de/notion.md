---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben warten auf dein Okay.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 9dad02ca9db240c6
---
## Was gelesen wird

Die Seiten, auf die deine Notion-Verbindung zugreifen kann. Sie bringt Folgendes mit:

- Kommentare zu deinen Seiten, Antworten in Diskussionen, an denen du teilnimmst, und Kommentare, in denen du erwähnt wirst. Wenn du dich darum kümmern musst, wird daraus eine Aufgabe.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Aus jedem wird eine Aufgabe, und das Fälligkeitsdatum erscheint in **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Seiten, die du in den letzten 2 Tagen geschrieben oder bearbeitet hast, samt Text. Ein nicht markiertes Kontrollkästchen, eine Aktion oder eine Nachfassnachricht nach einem Meeting kann zu einer Aufgabe werden. Der Rest dient als Kontext.
- Neue Seiten, die andere hinzufügen und die du sehen kannst, samt Text. In einer Datenbank sind es nur Zeilen, die eine App erstellt hat, zum Beispiel eine Notiz-App.
- Meeting-Notizen: Notion AI-Meeting-Notizen und Transkriptseiten, die eine Notiz-App erstellt, zum Beispiel als Zeilen in einer Meeting-Datenbank. Sie erscheinen beim Meeting in **Kalender** mit der Kennzeichnung **Aus Notion**, wie Notizen aus Zoom oder Granola. Nur Aktionspunkte, die dir zugewiesen sind, werden zu Aufgaben. Abgehakte Kästchen und Aktionspunkte für andere dienen als Kontext.
- Einen unaufdringlichen Hinweis, wenn jemand eine Seite ändert, deren Änderung du angefragt hast. Es gibt nie einen Signalton.

Seiten funktionieren wie [Obsidian](obsidian.md)-Notizen. Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und zwar nur im Bereich der Aufgabe. Wenn du die Verbindung zum ersten Mal herstellst, kommen deine Seiten nur als Kontext hinzu, damit sie deine Aufgaben nicht füllen.

Wenn du eine Seite löschst, in den Papierkorb verschiebst oder nicht mehr mit The Machine teilst, vergisst deine Machine sie bei einer späteren Prüfung: ihren Text, frühere Versionen und Kommentare.

Wenn eine Aufgabe auf etwas verweist, das du vielleicht notiert hast, etwa eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine deine Seiten einmal. Dabei berücksichtigt sie auch ältere Seiten anhand ihres Titels.

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Danach kommen ältere Seiten nach und nach als [Verlauf](history.md) hinzu, standardmäßig etwa ein Jahr zurück, damit deine Machine sie anhand ihrer Bedeutung finden kann. Sie werden nie zu Aufgaben. Personen werden anhand ihrer E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft. Wenn Notion keine E-Mail-Adresse teilt, geschieht das nur anhand eines vollständigen Namens, den genau eine Person in deinem Graph hat.

Wenn du die Verbindung nur zum Erledigen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was möglich ist

Wenn eine Aufgabe oder ein Meeting eine andere Seite benötigt, liest deine Machine diese Seite, aber nur, während sie daran arbeitet. Von einer Datei auf einer Seite sieht sie nur den Namen. Seiten findet sie anhand ihres Titels, nicht anhand der Dateien darauf.

Jede dieser Aktionen wartet bei der jeweiligen Aufgabe auf dein Okay:

- Auf einen Kommentar in der zugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Wähle **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Es werden nur die Änderungen übernommen, die du auf der Seite gesehen hast. Wenn jemand die Seite zwischenzeitlich geändert hat, wird nichts gespeichert und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Nur ihr Status ändert sich.

Seiten werden nie gelöscht, geteilt oder verschoben.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer musst du zuerst dein Konto damit verknüpfen.
2. Wähle **Mit Notion anmelden**, wähle deinen Workspace und die Seiten aus, die Notion sehen darf, und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort geprüft und der Name des Workspaces angezeigt.

Für einen weiteren Workspace fügst du Notion erneut hinzu.

## Stattdessen ein Token einfügen

Wähle unter **Oder füge ein Integrationstoken ein** die Option **Token holen**. Notion öffnet seine Integrationsseite: Erstelle eine interne Integration, erlaube das Lesen und Einfügen von Inhalten und Kommentaren sowie das Lesen von Nutzerinformationen mit E-Mail-Adressen. Kopiere das Token, füge es ein und wähle **Verbinden**.

Teile anschließend deine Seiten in Notion über **Verbindungen** auf jeder Seite mit der Integration. Auf deinem eigenen Computer wirst du ebenfalls danach gefragt: `assistant connect notion`.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Notion und wähle **Details** und dann **Trennen**. Was bereits importiert wurde, bleibt erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben **Entfernen** wählen.

## Zugriff in Notion widerrufen

Wähle in Notion **Einstellungen**, **Verbindungen** und dann bei The Machine **Trennen**. Wenn du ein Token eingefügt hast, lösche die Integration auf der Integrationsseite.
