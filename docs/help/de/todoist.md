---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben. Deine Aufgaben erscheinen auch in Todoist. Was du auf der einen Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76846a55ac5e2b7
---
## Welche Aufgaben gelesen werden

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird übernommen, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht als Aufgabe übernommen. Eine Aufgabe wird übernommen, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben erhalten. Deine Machine ergänzt alles Weitere, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anders hinzugefügt oder dir zugewiesen hat.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die Aufgabe wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wenn du dort eine wiederkehrende Aufgabe erledigst, wird sie für diesen Termin geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die Aufgabe hier verschoben.
- In Todoist wieder geöffnet: Die Aufgabe wird auch hier wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die Aufgabe hier wird entsprechend aktualisiert.
- In Todoist gelöscht: Die Aufgabe bleibt hier bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Neue Aufgaben im Bereich der Verbindung (**Arbeit** oder **Privat**) erscheinen auch in Todoist, in einem Projekt namens **The Machine**, mit dem Label **machine** und ihrem Fälligkeitsdatum. Im kostenlosen Todoist-Tarif landen sie im Posteingang, wenn kein Platz für ein weiteres Projekt ist. Das gilt auch, sobald du dieses Projekt teilst. Jede Aufgabe enthält einen Link zurück zur Aufgabe und zum Chat.

Die Nachrichten zur Aufgabe bleiben hier. Aufgaben, deren Bereich nicht eindeutig ist, werden nicht übernommen.

- Hier als **Erledigt** oder **Nicht nötig** markiert: Die Aufgabe wird auch in Todoist erledigt, selbst wenn sie zu deinen eigenen Aufgaben gehört. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Die Kopie in Todoist gelöscht: Die Aufgabe wird hier als „Nicht nötig“ geschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Eine Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine ändert sie nicht mehr.
- In Todoist erledigt: Die Aufgabe wird hier geschlossen, genau wie bei deinen eigenen Aufgaben.

Um das zu beenden, schalte **Kann Dinge tun** unter **Details** aus. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder einschaltest, wird ab dann nur noch übernommen, was du entscheidest. Wenn es in einem Bereich zwei Todoist-Verbindungen gibt, werden Kopien an die erste Verbindung gesendet.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, wähle Todoist und dann **+ Hinzufügen**. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und wähle Todoist. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto koppeln.
2. Wähle **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und dein Todoist-Konto angezeigt.

Wähle wie bei jeder Verbindung **Arbeit** oder **Privat**. Die Aufgaben werden in diesem Bereich übernommen.

## Stattdessen einen API-Token einfügen

Wähle unter **Oder füge einen API-Token ein** die Option **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen** und **Entwickler**. Kopiere deinen API-Token, füge ihn ein und wähle **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, wähle Todoist, dann **Details** und anschließend **Trennen**. Bereits übernommene Aufgaben bleiben erhalten, und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Todoist **Entfernen** wählen.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen** und **Verbunden**. Entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
