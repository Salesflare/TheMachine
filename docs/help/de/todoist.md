---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben. Deine Aufgaben erscheinen auch in Todoist. Was du auf einer Seite erledigst, ist auf beiden Seiten erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: e96272ef8c814986
---
## Was Todoist ausliest

Deine eigenen Aufgaben in Todoist. Eine Todoist-Aufgabe wird zu einer Aufgabe, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund: Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht zu einer Aufgabe. Eine Todoist-Aufgabe wird zu einer Aufgabe, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. Deine Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor, ebenso Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

Todoist umfasst Arbeit und Privates. Deshalb wird jede Todoist-Aufgabe je nach Inhalt Arbeit oder Privates zugeordnet, wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Work - The Machine** oder **Personal - The Machine** ablegst, wird dem jeweiligen Bereich zugeordnet. Verschiebst du sie in den anderen Bereich, wird auch die zugehörige Aufgabe verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die zugehörige Aufgabe wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wird eine wiederkehrende Aufgabe dort erledigt, wird die zugehörige Aufgabe für diesen Termin geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die zugehörige Aufgabe verschoben.
- In Todoist wieder geöffnet: Die zugehörige Aufgabe wird ebenfalls wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die zugehörige Aufgabe wird aktualisiert.
- In Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt. Wird sie auf heute oder einen früheren Tag verschoben, wird die zurückgestellte Aufgabe wieder angezeigt. Eine Aufgabe mit „Später senden“ behält ihre Uhrzeit.
- In Todoist gelöscht: Die zugehörige Aufgabe bleibt hier bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine offenen Aufgaben erscheinen ebenfalls in Todoist, auch zurückgestellte und wartende Aufgaben. Sie tragen das Label **machine** und ihr Fälligkeitsdatum. Private Aufgaben kommen in ein Projekt namens **Personal - The Machine**, Aufgaben für die Arbeit in **Work - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, kommt in „Arbeit“ und wird verschoben, sobald ihr Bereich bekannt ist.

Im kostenlosen Todoist-Tarif kommen die Aufgaben in deinen Posteingang, wenn kein Platz für ein weiteres Projekt ist. Das gilt auch, wenn du das Projekt teilst. Jede Aufgabe enthält einen Link zurück zur Aufgabe und zu ihrem Chat.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wartet die Aufgabe auf andere, erhält ihre Kopie das Label **wartet** und wird auf den Zeitpunkt verschoben, an dem es Zeit zum Nachfassen ist. Das eigene Fälligkeitsdatum der Aufgabe bleibt als Deadline der Todoist-Aufgabe erhalten (in Todoist Pro und Business, sofern sie nicht eines deiner Fälligkeitsdaten hat) oder wird als Zeile „Fällig“ in ihrer Beschreibung angezeigt. Unter **Für dich** werden nur Aufgaben übernommen, die deine Machine hinzugefügt hat.

Eine Aufgabe, die erledigt aussieht, wird in Todoist abgehakt und wieder geöffnet, wenn sie zurückkommt. Ein neuer Titel hier wird auch in die Kopie übernommen, es sei denn, du hast den Titel seitdem in Todoist geändert. In diesem Fall gilt deine Änderung.

Die Nachrichten der Aufgabe bleiben hier erhalten. Ein bisheriges Projekt namens **The Machine** wird zu **Work - The Machine**, einschließlich seiner Aufgaben.

- Eine Kopie in Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt, ihr Fälligkeitsdatum bleibt jedoch bestehen.
- Hier erledigt oder als „Nicht nötig“ markiert: Die Todoist-Aufgabe wird ebenfalls erledigt, auch wenn es eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Die Kopie in Todoist gelöscht: Die zugehörige Aufgabe wird als „Nicht nötig“ geschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Eine Todoist-Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine nimmt keine Änderungen mehr daran vor.
- In Todoist erledigt: Die zugehörige Aufgabe wird hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede App alle Aufgaben. Wird eine Aufgabe in einer App erledigt, wird sie hier und in den Kopien der anderen Apps geschlossen.

Um das zu beenden, deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Einstellung wieder aktivierst, wird ab dann nur noch das an Todoist gesendet, was du auswählst.

## Verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Todoist. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Todoist. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto verbinden.
2. Klicke auf **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und dein Todoist-Konto angezeigt.

Du musst nicht zwischen Arbeit und Privatem wählen. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Unter **Oder füge einen API-Token ein** klicke auf **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und klicke auf **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung trennen

- Im Dashboard: **Verbindungen**, Todoist öffnen, **Details** und dann **Trennen**. Bereits übernommene Inhalte bleiben erhalten und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** klicken.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen**, **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
