---
title: Todoist
area: connections
summary: Deine wichtigen Todoist-Aufgaben werden zu Aufgaben in The Machine. Deine Aufgaben in The Machine erscheinen auch in Todoist. Was du in einer der beiden Apps erledigst, ist auch in der anderen erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76253a3d285f53b
---
## Was The Machine liest

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird zu einer Aufgabe in The Machine, wenn sie gerade wichtig ist:

- Sie ist heute oder in den letzten zwei Wochen fällig.
- Sie wurde in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht zu einer Aufgabe in The Machine. Eine Aufgabe wird zu einer Aufgabe in The Machine, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anders hinzugefügt oder dir zugewiesen hat.

Todoist umfasst Arbeit und Privates. Deshalb wird jede Aufgabe je nach Inhalt dem Bereich Arbeit oder Privat zugeordnet, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du zu **Work - The Machine** oder **Personal - The Machine** hinzufügst, wird dem entsprechenden Bereich zugeordnet. Verschiebst du sie in den anderen Bereich, wird auch die Aufgabe in The Machine verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## Was du auf einer Seite erledigst, ist auch auf der anderen erledigt

- In Todoist erledigt: Die Aufgabe in The Machine wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wenn du dort eine wiederkehrende Aufgabe erledigst, wird die Aufgabe in The Machine für diesen Durchgang geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die Aufgabe in The Machine verschoben.
- In Todoist wieder geöffnet: Die Aufgabe in The Machine wird ebenfalls wieder geöffnet.
- Titel oder Fälligkeitsdatum in Todoist geändert: Die Aufgabe in The Machine wird entsprechend aktualisiert.
- In Todoist auf einen späteren Tag verschoben: Die Aufgabe in The Machine wird bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird die zurückgestellte Aufgabe wieder angezeigt. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- In Todoist gelöscht: Die Aufgabe in The Machine bleibt bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine offenen Aufgaben erscheinen auch in Todoist, einschließlich zurückgestellter Aufgaben und Aufgaben, bei denen du auf andere wartest. Sie werden mit Titel und Fälligkeitsdatum angezeigt: private Aufgaben in einem Projekt namens **Personal - The Machine**, Aufgaben für die Arbeit in **Work - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird zunächst der Arbeit zugeordnet und verschoben, sobald der Bereich bekannt ist.

Wenn im kostenlosen Todoist-Tarif kein Platz für ein weiteres Projekt ist, werden die Aufgaben in deinen Posteingang verschoben. Das gilt auch, wenn du das Projekt teilst. Jede Aufgabe enthält in der Beschreibung einen Link **In The Machine öffnen**. Eine Kopie ohne diesen Link erhält stattdessen die Bezeichnung **Machine**.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie geöffnet und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wenn du auf andere wartest, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt in The Machine und im Fristfeld von Todoist bei Pro und Business erhalten, außer du hast dort bereits eine Frist festgelegt.

In jedem Projekt erstellt deine Machine drei Abschnitte. Sie stehen in derselben Reihenfolge wie deine Aufgaben in The Machine: **Braucht dich** zuerst, dann **Wartet**, dann **Später** (zurückgestellt), jeweils mit dem Datum, an dem die Aufgabe wieder angezeigt wird. Die Abschnitte werden einmal erstellt und nie gelöscht. Deine eigenen Abschnitte bleiben unverändert. Wenn du eine Kopie an eine andere Stelle ziehst, bleibt sie dort, bis ihre Aufgabe in einen anderen Abschnitt verschoben wird.

Eine Aufgabe, die erledigt aussieht, wird in Todoist abgehakt. Sie wird wieder geöffnet, wenn sie zurückkommt. Ein neuer Titel in The Machine wird auch für die Kopie übernommen, außer du hast den Titel inzwischen in Todoist geändert. Dann bleibt deine Änderung erhalten.

Die Nachrichten der Aufgabe bleiben in The Machine. Ein früher erstelltes Projekt namens **The Machine** wird in **Work - The Machine** umbenannt, einschließlich seiner Aufgaben.

- Eine Kopie in Todoist auf einen späteren Tag verschoben: Die Aufgabe in The Machine wird bis dahin zurückgestellt, ihr Fälligkeitsdatum bleibt aber unverändert.
- In The Machine erledigt oder **Nicht nötig**: Die Aufgabe wird auch in Todoist erledigt, selbst wenn es eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Die Kopie in Todoist gelöscht: Die Aufgabe in The Machine wird als „Nicht nötig“ geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Eine Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine nimmt keine Änderungen mehr daran vor.
- In Todoist erledigt: Die Aufgabe wird auch hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und in den anderen Apps geschlossen.

Wenn du das verhindern möchtest, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch die Aufgaben an Todoist gesendet, die du ab diesem Zeitpunkt auswählst.

## Todoist verbinden

1. Öffne im Dashboard **Verbindungen**, wähle **+ Hinzufügen** und dann Todoist. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und wähle Todoist. Wenn du The Machine auf deinem eigenen Computer verwendest, musst du sie zuerst mit deinem Konto verbinden.
2. Wähle **Bei Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine wird die Anmeldung sofort überprüft und dein Todoist-Konto angezeigt.

Du wirst nicht nach Arbeit oder Privatem gefragt. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Wähle unter **Oder füge einen API-Token ein** die Option **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Developer**. Kopiere deinen API-Token, füge ihn ein und wähle **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Todoist entfernen

- Öffne im Dashboard **Verbindungen**, wähle Todoist und dann **Details** und **Trennen**. Alles, was bereits übernommen wurde, bleibt erhalten. In Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du Todoist auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen**, **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Developer** zurück.
