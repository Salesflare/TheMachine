---
title: Todoist
area: connections
summary: Deine aktuell wichtigen Todoist-Aufgaben werden in The Machine zu Aufgaben. Deine Aufgaben erscheinen auch in Todoist. Was du auf einer Seite erledigst, ist auf beiden erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c78d25f8ee88375d
---
## Was The Machine liest

Deine eigenen Aufgaben in Todoist. Eine Todoist-Aufgabe wird in The Machine als Aufgabe übernommen, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht als Aufgabe übernommen. Eine Todoist-Aufgabe wird übernommen, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anders hinzugefügt oder dir zugewiesen hat.

Todoist enthält sowohl Arbeit als auch Privates. Deshalb wird jede Aufgabe je nach Inhalt Arbeit oder Privates zugeordnet, genau wie eine Aufgabe, die du hinzufügst. Eine Aufgabe in **Work - The Machine** oder **Personal - The Machine** wird der entsprechenden Seite zugeordnet. Verschiebst du sie auf die andere Seite, wird auch die Aufgabe in The Machine verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die zugehörige Aufgabe in The Machine wird automatisch abgeschlossen. Mit „**Rückgängig**“ öffnest du sie wieder. Wird eine wiederkehrende Aufgabe dort erledigt, wird die Aufgabe in The Machine für diesen Termin abgeschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die Aufgabe in The Machine verschoben.
- In Todoist wieder geöffnet: Auch die zugehörige Aufgabe in The Machine wird wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die Aufgabe in The Machine übernimmt die Änderung.
- In Todoist auf einen späteren Tag verschoben: Die Aufgabe in The Machine wird bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird die zurückgestellte Aufgabe wieder angezeigt. Eine Aufgabe mit dem Status „Später senden“ behält ihre Uhrzeit.
- In Todoist gelöscht: Die Aufgabe in The Machine bleibt bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine offenen Aufgaben erscheinen auch in Todoist, einschließlich zurückgestellter und wartender Aufgaben. Titel und Fälligkeitsdatum werden übernommen. Private Aufgaben kommen in ein Projekt namens **Personal - The Machine**, Arbeitsaufgaben in **Work - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird Arbeit zugeordnet und verschoben, sobald der Bereich bekannt ist.

Im kostenlosen Todoist-Tarif kommen die Aufgaben in deinen Posteingang, wenn kein Platz für ein weiteres Projekt ist. Das gilt auch, wenn du das Projekt teilst. Jede Aufgabe enthält in der Beschreibung einen Link **In The Machine öffnen**. Eine Kopie ohne diesen Link erhält stattdessen das Label **machine**.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wartet sie auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufragen. Die ursprüngliche Frist bleibt in The Machine und im Fristfeld von Todoist bei Pro und Business erhalten, sofern du dort nicht bereits eine Frist festgelegt hast.

Verschiebst du eine Kopie selbst auf einen späteren Tag, folgt die Aufgabe mit ihren anderen Kopien. Ein von The Machine festgelegtes Datum gilt nie als erneutes Zurückstellen.

In jedem Projekt legt deine Machine drei Abschnitte an. Sie erscheinen in derselben Reihenfolge wie deine Aufgaben in The Machine: oben **Braucht dich**, dann **Wartend** und anschließend **Später** (zurückgestellt). Bei jedem Abschnitt wird das Datum angezeigt, an dem die Aufgabe wieder erscheint. Die Abschnitte werden einmal erstellt und nie gelöscht. Deine eigenen Abschnitte bleiben unverändert. Ziehst du eine Kopie an eine andere Stelle, bleibt sie dort, bis die Aufgabe in einen anderen Abschnitt verschoben wird.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die Aufgabe abgeschlossen wird oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die als erledigt erscheint, in Todoist abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, sofern du den Titel nicht inzwischen in Todoist geändert hast. In diesem Fall bleibt deine Änderung bestehen.

Die Nachrichten der Aufgabe bleiben in The Machine. Ein früheres Projekt namens **The Machine** wird zu **Work - The Machine**, einschließlich seiner Aufgaben.

- Eine Kopie in Todoist auf einen späteren Tag verschoben: Die Aufgabe in The Machine wird bis dahin zurückgestellt, ihr Fälligkeitsdatum bleibt jedoch unverändert.
- Hier erledigt oder als Nicht nötig markiert: Die Aufgabe wird auch in Todoist erledigt, selbst wenn es eine deiner eigenen Aufgaben ist. Mit „**Rückgängig**“ öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Kopie in Todoist gelöscht: Die Aufgabe in The Machine wird als Nicht nötig abgeschlossen. Mit „**Rückgängig**“ kannst du das rückgängig machen.
- Eine Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine nimmt keine Änderungen mehr daran vor.
- In Todoist erledigt: Die Aufgabe in The Machine wird ebenfalls abgeschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede App alle Aufgaben. Wird eine Aufgabe in einer App erledigt, wird sie hier und in den anderen Apps ebenfalls abgeschlossen.

Deaktiviere dafür **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Aktivierst du die Option wieder, werden nur die Aufgaben, die du ab dann auswählst, an Todoist übertragen.

## Todoist verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Todoist. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Todoist. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke „**Mit Todoist anmelden**“ und erlaube den Zugriff.
3. Kehre zu The Machine zurück. Sie prüft die Anmeldung sofort und zeigt dein Todoist-Konto an.

Du wirst nicht gefragt, ob es um Arbeit oder Privates geht. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Unter **Oder füge einen API-Token ein** drücke „**Token holen**“. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und drücke „**Verbinden**“. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Todoist auswählen und dann **Details** und **Trennen**. Bereits übernommene Aufgaben bleiben erhalten und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf „**Entfernen**“ drücken.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen**, **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
