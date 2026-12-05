---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben. Deine Aufgaben erscheinen auch in Todoist. Was du auf einer Seite erledigst, ist auf beiden Seiten erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 81f036bf9ce3e83f
---
## Was gelesen wird

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird zu einer Aufgabe, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht als Aufgabe übernommen. Eine Aufgabe wird übernommen, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Gemeinsame Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

## Erledigt, egal auf welcher Seite

- In Todoist erledigt: Die Aufgabe wird hier automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wird eine wiederkehrende Aufgabe dort erledigt, wird sie hier für diesen Termin geschlossen. Wird sie auf einen anderen Tag verschoben, verschiebt sich auch die Aufgabe hier.
- In Todoist wieder geöffnet: Die Aufgabe wird auch hier wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die Aufgabe hier wird entsprechend aktualisiert.
- In Todoist gelöscht: Die Aufgabe bleibt hier und ist nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine Aufgaben unter **Für dich** erscheinen auch in Todoist, mit dem Label **machine** und ihrem Fälligkeitsdatum: Private Aufgaben im Projekt **Privat - The Machine**, Aufgaben für die Arbeit im Projekt **Arbeit - The Machine**. Du kannst diese Projekte umbenennen. Aufgaben, deren Bereich noch nicht feststeht, werden unter Arbeit eingeordnet und verschoben, sobald ihr Bereich bekannt ist.

Im kostenlosen Todoist-Tarif werden Aufgaben in deinen Eingang verschoben, wenn kein Platz für ein weiteres Projekt ist. Das gilt auch, wenn du das Projekt teilst. Jede Aufgabe enthält einen Link zurück zur Aufgabe und zu ihrem Chat.

Wenn eine Aufgabe **Für dich** verlässt, weil sie auf andere wartet oder du sie zurückstellst, wird ihre Kopie in Todoist als erledigt markiert. Sie wird dort wieder geöffnet, sobald die Aufgabe zurück ist. Die Nachrichten der Aufgabe bleiben hier. Ein früher erstelltes Projekt namens **The Machine** wird zu **Arbeit - The Machine**, einschließlich seiner Aufgaben.

- Hier erledigt oder **Nicht nötig**: Die Aufgabe wird auch in Todoist erledigt, selbst wenn sie zu deinen eigenen Aufgaben gehört. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Kopie in Todoist gelöscht: Die Aufgabe wird hier als „Nicht nötig“ geschlossen und lässt sich mit **Rückgängig** wieder öffnen.
- Aufgabe in ein gemeinsames Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine ändert sie nicht mehr.
- In Todoist erledigt: Die Aufgabe wird hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede App jede Aufgabe. Erledigst du eine Aufgabe in einer App, wird sie hier und in den anderen Apps geschlossen.

Damit das nicht passiert, deaktiviere **Kann Dinge tun** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, wird nur noch das, was du ab diesem Zeitpunkt entscheidest, an Todoist gesendet.

## Verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Todoist. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Todoist. Auf deinem eigenen Computer musst du die Machine zuerst mit deinem Konto verbinden.
2. Tippe auf **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und dein Todoist-Konto angezeigt.

Wähle wie bei jeder Verbindung **Arbeit** oder **Privat**. Die Aufgaben werden in diesem Bereich übernommen.

## Stattdessen einen API-Token einfügen

Tippe unter **Oder füge einen API-Token ein** auf **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und tippe auf **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Todoist und tippe auf **Details** und dann auf **Trennen**. Bereits übernommene Aufgaben bleiben erhalten, und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Todoist auf **Entfernen** tippen.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen**, **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
