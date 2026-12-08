---
title: Todoist
area: connections
summary: Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben in The Machine. Deine Aufgaben in The Machine erscheinen auch in Todoist. Erledigst du eine Aufgabe in einer der beiden Apps, ist sie in beiden erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 145c570782bd4727
---
## Was gelesen wird

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird übernommen, wenn sie jetzt wichtig ist:

- Sie ist heute oder in den letzten zwei Wochen fällig.
- Du hast sie in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht als Aufgabe übernommen. Sobald eine Aufgabe fällig wird, wird sie übernommen.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt die restlichen Angaben wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte und Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat, bleiben außen vor.

Todoist umfasst Arbeit und Privates. Je nach Inhalt landet jede Aufgabe bei Arbeit oder Privates, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Work - The Machine** oder **Personal - The Machine** ablegst, landet im entsprechenden Bereich. Verschiebst du sie in den anderen Bereich, wird auch die dazugehörige Aufgabe verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## In beiden Apps erledigt

- In Todoist erledigt: Die dazugehörige Aufgabe wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Erledigst du dort eine wiederkehrende Aufgabe, wird die zugehörige Aufgabe für diesen Termin geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die zugehörige Aufgabe verschoben.
- In Todoist wieder geöffnet: Die dazugehörige Aufgabe wird ebenfalls wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die Angaben werden für die zugehörige Aufgabe übernommen.
- In Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, erscheint die zurückgestellte Aufgabe wieder. Bei einer Aufgabe mit **Später senden** bleibt die Uhrzeit erhalten.
- In Todoist gelöscht: Die Aufgabe bleibt hier bestehen und ist nicht mehr mit dem Todoist-Eintrag verknüpft.

## Deine Aufgaben in Todoist

Deine offenen Aufgaben erscheinen auch in Todoist, einschließlich zurückgestellter Aufgaben und Aufgaben, bei denen du auf andere wartest. Titel und Fälligkeitsdatum werden übernommen. Private Aufgaben landen in einem Projekt namens **Personal - The Machine**, Arbeitsaufgaben in **Work - The Machine**. Du kannst diese Projekte umbenennen. Ist der Bereich einer Aufgabe noch unklar, landet sie in Work und wird verschoben, sobald der Bereich feststeht.

Im kostenlosen Todoist-Abo landen Aufgaben in deinem Posteingang, wenn kein Platz für ein weiteres Projekt ist. Dasselbe gilt, wenn du das Projekt teilst. Jede Aufgabe enthält in der Beschreibung einen Link **In The Machine öffnen**. Eine Kopie ohne diesen Link erhält stattdessen die Bezeichnung **machine**.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder erscheint. Wenn du auf andere wartest, wird die Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Das Fälligkeitsdatum der Aufgabe bleibt als Deadline der Todoist-Aufgabe erhalten (bei Todoist Pro und Business, sofern du kein eigenes Fälligkeitsdatum festgelegt hast) oder erscheint als Zeile **Fällig** in der Beschreibung. Unter **Für dich** werden nur Aufgaben angezeigt, die deine Machine hinzugefügt hat.

In jedem Projekt legt deine Machine drei Abschnitte an, in derselben Reihenfolge wie deine Aufgaben in The Machine: **Braucht dich** oben, dann **Wartet** und **Später** (zurückgestellt), jeweils mit dem Datum, an dem die Aufgabe wieder erscheint. Diese Abschnitte werden einmal erstellt und nie gelöscht. Deine eigenen Abschnitte bleiben unverändert. Verschiebst du eine Kopie an eine andere Stelle, bleibt sie dort, bis die zugehörige Aufgabe in einen anderen Abschnitt verschoben wird.

Eine Aufgabe, die erledigt aussieht, wird in Todoist abgehakt und wieder geöffnet, wenn sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Todoist geändert. Dann hat deine Änderung Vorrang.

Die Nachrichten einer Aufgabe bleiben hier. Ein früheres Projekt namens **The Machine** wird zu **Work - The Machine**, einschließlich seiner Aufgaben.

- Eine Kopie in Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt und ihr Fälligkeitsdatum bleibt erhalten.
- Hier erledigt oder als **Nicht nötig** markiert: Die Aufgabe wird auch in Todoist erledigt, selbst wenn es eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Die Kopie in Todoist gelöscht: Die zugehörige Aufgabe wird als „Nicht nötig“ geschlossen und du kannst sie mit **Rückgängig** wieder öffnen.
- Eine Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine nimmt keine Änderungen mehr daran vor.
- In Todoist erledigt: Die zugehörige Aufgabe wird auch hier geschlossen, genauso wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind (Todoist und Microsoft To Do oder zwei Todoist-Konten), erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und in den anderen Apps geschlossen.

Wenn du das nicht möchtest, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Aktivierst du die Option wieder, werden nur die Aufgaben mit Todoist synchronisiert, die du ab dann auswählst.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, **+ Hinzufügen** und dann Todoist. Oder wähle auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und dann Todoist. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und dein Todoist-Konto angezeigt.

Du wirst nicht nach Arbeit oder Privatem gefragt. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Wähle unter **Oder füge einen API-Token ein** die Option **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen** und **Entwickler**. Kopiere deinen API-Token, füge ihn ein und wähle **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, wähle Todoist und dann **Details** und **Trennen**. Bereits übernommene Aufgaben bleiben erhalten und in Todoist wird nichts geändert. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Todoist **Entfernen** wählen.

## Zugriff in Todoist widerrufen

Wähle in Todoist **Einstellungen**, **Integrationen** und **Verbunden** und entferne dann The Machine. Bei einem eingefügten Token kannst du ihn unter **Entwickler** zurücksetzen.
