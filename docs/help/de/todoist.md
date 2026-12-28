---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die gerade wichtig sind, werden zu Aufgaben. Deine Aufgaben erscheinen auch in Todoist. Erledigst du eine Aufgabe in einer der beiden Apps, ist sie in beiden erledigt.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 88577d16388ca126
---
## Was gelesen wird

Deine eigenen Aufgaben in Todoist. Eine Todoist-Aufgabe wird zu einer Aufgabe, wenn sie gerade wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht als Aufgabe übernommen. Eine Aufgabe wird übernommen, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt alles Weitere, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

Todoist enthält sowohl Arbeit als auch Privates. Deshalb wird jede Aufgabe je nach Inhalt Arbeit oder Privates zugeordnet, wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe in **Work - The Machine** oder **Personal - The Machine** wird dem jeweiligen Bereich zugeordnet. Verschiebst du sie in den anderen Bereich, wird auch die zugehörige Aufgabe verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## In beiden Apps erledigt

- In Todoist erledigt: Die zugehörige Aufgabe wird automatisch abgeschlossen. Mit **Rückgängig** öffnest du sie wieder. Eine wiederkehrende Aufgabe, die du dort erledigst, wird für diesen Termin abgeschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die zugehörige Aufgabe verschoben.
- In Todoist wieder geöffnet: Die zugehörige Aufgabe wird ebenfalls wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die zugehörige Aufgabe wird entsprechend aktualisiert.
- In Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird sie wieder eingeblendet. Bei einer Aufgabe mit **Später senden** bleibt die Uhrzeit erhalten.
- In Todoist gelöscht: Die zugehörige Aufgabe bleibt hier bestehen und ist nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine offenen Aufgaben erscheinen auch in Todoist, einschließlich zurückgestellter und wartender Aufgaben, mit Titel und Fälligkeitsdatum: private Aufgaben in einem Projekt namens **Personal - The Machine**, Aufgaben aus dem Arbeitsbereich in **Work - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Im kostenlosen Todoist-Tarif landen die Aufgaben in deinem Posteingang, wenn kein Platz für ein weiteres Projekt ist. Dasselbe passiert, wenn du das Projekt teilst. Jede Aufgabe enthält in der Beschreibung einen Link **Open in The Machine**. Eine Kopie ohne diesen Link erhält stattdessen die Bezeichnung **machine**.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wartet sie auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Das ursprüngliche Fälligkeitsdatum bleibt in The Machine und im Fälligkeitsfeld von Todoist Pro und Business erhalten, es sei denn, du hast dort bereits ein Fälligkeitsdatum festgelegt.

Verschiebst du eine Kopie selbst auf einen späteren Tag, folgt die Aufgabe mit ihren anderen Kopien. Ein von The Machine festgelegtes Datum zählt nie als erneutes Zurückstellen.

In jedem Projekt fügt deine Machine drei Abschnitte hinzu. Sie erscheinen in derselben Reihenfolge wie deine Aufgaben in The Machine: oben **Needs you** (braucht dich), dann **Waiting** (wartend) und anschließend **Later** (zurückgestellt), jeweils mit dem Datum, an dem die Aufgabe wieder angezeigt wird. Die Abschnitte werden einmal erstellt und nie gelöscht. Deine eigenen Abschnitte bleiben unverändert. Ziehst du eine Kopie an eine andere Stelle, bleibt sie dort, bis ihre Aufgabe in einen anderen Abschnitt verschoben wird.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die zugehörige Aufgabe abgeschlossen wird oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die als erledigt gilt, in Todoist abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel seitdem in Todoist geändert. In diesem Fall gilt deine Änderung.

Die Nachrichten der Aufgabe bleiben hier. Ein früher erstelltes Projekt namens **The Machine** wird zu **Work - The Machine**, einschließlich seiner Aufgaben.

- Kopie in Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt und ihr Fälligkeitsdatum bleibt erhalten.
- Hier **Erledigt** oder **Nicht nötig**: Die Todoist-Aufgabe wird ebenfalls erledigt, auch wenn sie zu deinen eigenen Aufgaben gehört. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Kopie in Todoist gelöscht: Die zugehörige Aufgabe wird als „Nicht nötig“ abgeschlossen. Du kannst sie mit **Rückgängig** wieder öffnen.
- Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine nimmt keine Änderungen mehr daran vor.
- In Todoist erledigt: Die zugehörige Aufgabe wird hier abgeschlossen, wie bei deinen eigenen Aufgaben.

Sind mehrere Aufgaben-Apps verbunden, zum Beispiel Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede App alle Aufgaben. Wird eine Aufgabe in einer App erledigt, wird sie hier und in den anderen Apps abgeschlossen.

Deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**, um das zu beenden. Deine Aufgaben werden weiterhin übernommen. Aktivierst du die Einstellung wieder, werden nur noch die Aufgaben an Todoist gesendet, für die du dich ab diesem Zeitpunkt entscheidest.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, wähle **+ Hinzufügen** und dann Todoist. Auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup wählst du **Weitere Quellen** und dann Todoist. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Wähle **Mit Todoist anmelden** und erlaube den Zugriff.
3. The Machine prüft die Anmeldung sofort und zeigt dein Todoist-Konto an.

Du wirst nicht gefragt, ob es um Arbeit oder Privates geht. Auf der Verbindungskarte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Wähle unter **Oder füge ein API-Token ein** die Option **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen** und **Entwickler**. Kopiere deinen API-Token, füge ihn ein und wähle **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, wähle Todoist und dann **Details** und **Trennen**. Bereits übernommene Aufgaben bleiben erhalten und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du die Verbindung auch über **Entfernen** daneben auf der Einrichtungsseite entfernen.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen** und **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
