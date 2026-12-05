---
title: Todoist
area: connections
summary: Deine jetzt wichtigen Todoist-Aufgaben werden zu Aufgaben in The Machine. Deine Aufgaben aus The Machine erscheinen auch in Todoist. Was du auf einer Seite erledigst, ist auf beiden erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 8c4c8b693b463b2e
---
## Was gelesen wird

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird zu einer Aufgabe in The Machine, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, ohne dass daraus eine Aufgabe wird. Sobald eine Aufgabe fällig wird, wird sie übernommen.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt alles Weitere, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte werden nicht übernommen. Das gilt auch für Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die zugehörige Aufgabe wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wird eine wiederkehrende Aufgabe dort erledigt, wird sie für diesen Termin geschlossen. Wird sie auf einen anderen Tag verschoben, verschiebt sich auch die zugehörige Aufgabe.
- In Todoist wieder geöffnet: Die zugehörige Aufgabe wird ebenfalls wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die Aufgabe übernimmt die Änderung.
- In Todoist gelöscht: Die Aufgabe bleibt hier bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine Aufgaben unter **Für dich** erscheinen auch in Todoist, mit dem Label **machine** und ihrem Fälligkeitsdatum: Aufgaben aus **Privat** in einem Projekt namens **Privat - The Machine**, Aufgaben aus **Arbeit** in **Arbeit - The Machine**. Du kannst diese Projekte umbenennen. Wenn noch nicht klar ist, zu welchem Bereich eine Aufgabe gehört, wird sie zunächst **Arbeit** zugeordnet und später verschoben, sobald der Bereich feststeht.

Im kostenlosen Todoist-Abo werden die Aufgaben in deinen Posteingang gelegt, wenn kein Platz für ein weiteres Projekt ist. Das passiert auch, sobald du das Projekt teilst. Jede Aufgabe enthält einen Link zurück zur Aufgabe und ihrem Chat.

Wenn eine Aufgabe nicht mehr unter **Für dich** erscheint, weil sie auf andere wartet oder du sie zurückstellst, wird ihre Kopie in Todoist als erledigt markiert. Sie wird wieder geöffnet, sobald die Aufgabe zurück ist. Die Nachrichten der Aufgabe bleiben hier. Ein früher angelegtes Projekt namens **The Machine** wird zu **Arbeit - The Machine**, samt seinen Aufgaben.

- Hier erledigt oder **Nicht nötig**: Die Aufgabe wird auch in Todoist erledigt, selbst wenn es eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Kopie in Todoist gelöscht: Die Aufgabe wird hier als **Nicht nötig** geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine ändert sie nicht mehr.
- In Todoist erledigt: Die Aufgabe wird hier ebenfalls geschlossen, wie bei deinen eigenen Aufgaben.

Um das zu beenden, deaktiviere **Kann Dinge tun** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, wird nur noch das, was du ab dann festlegst, an Todoist übertragen. Ist eine Aufgaben-App verbunden, erhält sie alle deine Aufgaben. Sind mehrere verbunden, etwa Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede die Aufgaben ihres eigenen Bereichs. Sind zwei mit demselben Bereich verbunden, erhält sie die erste.

## Todoist verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Todoist. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Todoist. Auf deinem eigenen Computer musst du die Machine zuerst mit deinem Konto verbinden.
2. Drücke **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine prüft sie die Anmeldung sofort und zeigt dein Todoist-Konto an.

Wähle wie bei jeder Verbindung **Arbeit** oder **Privat**. Die Aufgaben werden in diesem Bereich übernommen.

## Stattdessen einen API-Token einfügen

Unter **Oder füge einen API-Token ein** drücke **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und drücke **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Todoist trennen

- Im Dashboard: **Verbindungen** öffnen, Todoist auswählen und dann **Details** und **Trennen**. Bereits übernommene Aufgaben bleiben erhalten und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## Zugriff in Todoist widerrufen

In Todoist: **Einstellungen**, **Integrationen**, **Verbunden** und dann The Machine entfernen. Bei einem eingefügten Token kannst du ihn unter **Entwickler** zurücksetzen.
