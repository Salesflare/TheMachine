---
title: Notion
area: connections
summary: Deine Notion-Seiten, Kommentare, Erwähnungen und dir zugewiesenen Aufgaben. Antworten, neue Seiten, Änderungen und das Erledigen von Aufgaben brauchen erst dein Okay.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6d9c5670e851266b
---
## Was gelesen wird

Die Seiten, auf die deine Notion-Verbindung zugreifen kann. Dazu gehören:

- Kommentare auf deinen Seiten, Antworten in Diskussionen, an denen du beteiligt bist, und Kommentare, in denen du erwähnt wirst. Kommentare, bei denen du gefragt bist, werden zu Aufgaben.
- Datenbankeinträge, die dir zugewiesen sind, mit Fälligkeitsdatum und Status. Jeder Eintrag wird zu einer Aufgabe, und das Fälligkeitsdatum erscheint im **Kalender**. Wenn der Eintrag in Notion erledigt ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Seiten, die du in den letzten 2 Tagen verfasst oder bearbeitet hast, einschließlich ihres Textes. Ein nicht angekreuztes Kontrollkästchen, eine konkrete Aufgabe oder eine Nachfassaufgabe nach einem Meeting kann zu einer Aufgabe werden. Der Rest dient als Kontext.
- Neue Seiten, die andere hinzufügen und die du sehen kannst, einschließlich ihres Textes. Bei einer Datenbank sind es nur Zeilen, die eine App erstellt hat, zum Beispiel eine Notizen-App.
- Meetingnotizen: Notion AI-Meetingnotizen und Transkriptseiten, die eine Notizen-App erstellt, zum Beispiel als Zeilen in einer Meeting-Datenbank. Sie erscheinen beim Meeting im **Kalender** und sind mit **Aus Notion** gekennzeichnet, wie Notizen aus Zoom oder Granola. Nur Aufgaben, die für dich bestimmt sind, werden zu Aufgaben. Abgehakte Kästchen und Aufgaben für andere dienen als Kontext.
- Ein unaufdringlicher Hinweis, wenn jemand eine Seite ändert, deren Änderung du angefragt hast. Dabei gibt es nie einen Vibrationsalarm.

Seiten funktionieren wie [Obsidian](obsidian.md)-Notizen. Wenn du eine Seite bearbeitest, wird dieselbe Seite aktualisiert. Wenn deine Machine an einer Aufgabe arbeitet, liest sie nur die Seiten, die dafür relevant sind, und nur im Bereich der jeweiligen Aufgabe. Beim ersten Verbinden werden deine Seiten nur als Kontext übernommen, damit sie deine Aufgaben nicht füllen.

Der erste Abgleich umfasst die letzten 7 Tage. Personen werden über ihre E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft. Wenn Notion keine E-Mail-Adresse bereitstellt, wird der vollständige Name verwendet, sofern genau eine Person in deinem Graph diesen Namen hat.

Wenn du die Integration nur zum Erledigen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Seiten und Kommentare lesen**.

## Was möglich ist

Wenn eine Aufgabe oder ein Meeting eine andere Seite benötigt, liest deine Machine diese eine Seite, und zwar nur während sie daran arbeitet. Bei Dateien auf einer Seite sieht sie nur den Namen. Sie findet Seiten anhand ihres Titels, nicht anhand der Dateien darauf.

Für jede dieser Aktionen auf einer Aufgabe brauchst du dein Okay:

- Auf einen Kommentar in der zugehörigen Diskussion antworten.
- Eine neue Seite erstellen. Sie bleibt privat, bis du sie teilst.
- Eine Seite bearbeiten. Tippe auf **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann auf **Speichern**. Es schreibt nur den Inhalt in die Seite, den du gesehen hast. Wenn jemand die Seite inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Eine dir zugewiesene Aufgabe als erledigt markieren. Es ändert sich nur ihr Status.

Seiten werden nie gelöscht, geteilt oder verschoben.

## Verbinden

1. Im Dashboard: **Verbindungen**, **Dokumente und Dateien**, Notion. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Notion. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto koppeln.
2. Tippe auf **Mit Notion anmelden**, wähle deinen Workspace und die Seiten aus, auf die sie zugreifen darf, und erlaube den Zugriff.
3. Zurück in The Machine prüft sie sofort die Anmeldung und zeigt den Namen des Workspaces an.

Für einen weiteren Workspace fügst du Notion erneut hinzu.

## Stattdessen ein Token einfügen

Tippe unter **Oder füge ein Integrationstoken ein** auf **Token holen**. Notion öffnet die Integrationsseite: Erstelle eine interne Integration, erlaube das Lesen und Einfügen von Inhalten und Kommentaren sowie das Lesen von Nutzerinformationen mit E-Mail-Adressen. Kopiere das Token, füge es ein und tippe auf **Verbinden**.

Teile dann in Notion deine Seiten mit der Integration, unter **Verbindungen** auf jeder Seite. Auf deinem eigenen Computer fragt `assistant connect notion` ebenfalls danach.

## Verbindung trennen

- Im Dashboard: **Verbindungen**, öffne Notion, tippe auf **Details** und dann auf **Trennen**. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** tippen.

## Zugriff in Notion widerrufen

Gehe in Notion zu **Einstellungen**, dann zu **Verbindungen**, und trenne dort The Machine. Bei einem eingefügten Token: Lösche die Integration auf der Integrationsseite.
