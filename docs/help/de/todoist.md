---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben, und deine Aufgaben erscheinen auch in Todoist. Was du auf einer Seite erledigst, ist auf beiden Seiten erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 9ce07ab0d6bc55cb
---
## Was gelesen wird

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird zu einer Aufgabe in The Machine, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund: Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, ohne daraus eine Aufgabe zu machen. Eine Aufgabe wird erst dann übernommen, wenn sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

Todoist umfasst Arbeit und Privates. Deshalb wird jede Aufgabe je nach Inhalt der Arbeit oder dem Privaten zugeordnet, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Work - The Machine** oder **Personal - The Machine** ablegst, wird diesem Bereich zugeordnet. Verschiebst du sie in den anderen Bereich, wird auch die zugehörige Aufgabe verschoben. Todoist wird nie mit einem Work Fleet geteilt.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die zugehörige Aufgabe wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wird eine wiederkehrende Aufgabe dort erledigt, wird die zugehörige Aufgabe für diesen Durchgang geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die zugehörige Aufgabe verschoben.
- In Todoist wieder geöffnet: Die zugehörige Aufgabe wird ebenfalls wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die zugehörige Aufgabe wird entsprechend aktualisiert.
- In Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt. Wird sie auf heute oder einen früheren Tag verschoben, wird eine zurückgestellte Aufgabe wieder angezeigt. Bei einer Aufgabe mit **Später senden** bleibt die Uhrzeit erhalten.
- In Todoist gelöscht: Die zugehörige Aufgabe bleibt hier bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine Aufgaben unter **Für dich** erscheinen auch in Todoist. Sie tragen das Label **machine** und ihr Fälligkeitsdatum. Aufgaben aus dem privaten Bereich kommen in ein Projekt namens **Personal - The Machine**, Aufgaben aus dem Arbeitsbereich in **Work - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird dem Arbeitsbereich zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Im kostenlosen Todoist-Tarif landen die Aufgaben in deinem Posteingang, wenn kein Platz für ein weiteres Projekt ist. Das gilt auch, wenn du das Projekt teilst. Jede Aufgabe enthält einen Link zurück zur zugehörigen Aufgabe und ihrem Chat.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie geöffnet und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wenn sie auf andere wartet, erhält ihre Kopie das Label **wartet** und wird auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufassen. Das Fälligkeitsdatum der Aufgabe bleibt die Frist der Todoist-Aufgabe (mit Todoist Pro und Business, sofern du kein eigenes Fälligkeitsdatum festgelegt hast) oder erscheint als Zeile „Due“ in ihrer Beschreibung. Zurück in **Für dich** kommen nur Aufgaben, die deine Machine hinzugefügt hat.

Die Nachrichten der Aufgabe bleiben hier erhalten. Ein bestehendes Projekt namens **The Machine** wird zu **Work - The Machine**, einschließlich seiner Aufgaben.

- Eine Kopie in Todoist auf einen späteren Tag verschoben: Die zugehörige Aufgabe wird bis dahin zurückgestellt, ihr Fälligkeitsdatum bleibt aber unverändert.
- Hier als **Erledigt** oder **Nicht nötig** markiert: Die Todoist-Aufgabe wird ebenfalls erledigt, auch wenn es eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Die Kopie in Todoist gelöscht: Die zugehörige Aufgabe wird als „Nicht nötig“ geschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Eine Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine ändert sie nicht mehr.
- In Todoist erledigt: Die zugehörige Aufgabe wird hier geschlossen, genauso wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind (Todoist und Microsoft To Do oder zwei Todoist-Konten), erhält jede App alle Aufgaben. Wird eine Aufgabe in einer App erledigt, wird sie hier und auch in den anderen Apps geschlossen.

Deaktiviere dazu **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben an Todoist gesendet, die du ab diesem Zeitpunkt dafür auswählst.

## Verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Todoist. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Todoist. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Tippe auf **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und dein Todoist-Konto angezeigt.

Du wirst nicht gefragt, ob es um Arbeit oder Privates geht. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Tippe unter **Oder füge einen API-Token ein** auf **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und tippe auf **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Todoist auswählen und dann **Details** und **Trennen**. Alles, was bereits übernommen wurde, bleibt erhalten. In Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Todoist auf **Entfernen** tippen.

## Zugriff in Todoist widerrufen

In Todoist: **Einstellungen**, **Integrationen**, **Verbunden** und dann The Machine entfernen. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
