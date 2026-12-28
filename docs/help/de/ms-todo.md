---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Was du auf der einen Seite erledigst, ist auf der anderen ebenfalls erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d4f6315d9006ca5e
---
## Aufgaben übertragen

Verbinde Microsoft To Do, um die offenen Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden mit übernommen. Geteilte Listen bleiben außen vor. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, genau wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du zu **Work - The Machine** oder **Personal - The Machine** hinzufügst, wird dem entsprechenden Bereich zugeordnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Wenn du eine Aufgabe zwischen diesen beiden Listen verschiebst, wechselt auch die zugehörige Aufgabe die Liste. Microsoft To Do wird nie mit einer Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchläufen übernommen. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie heute fällige oder kürzlich überfällige Aufgaben übernommen, sobald sie relevant sind. Eine markierte E-Mail führt zurück zu Outlook. Gibt es für dieselbe Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit verknüpft.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Microsoft To Do als erledigt markierst, wird sie auch hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Microsoft To Do wieder öffnest, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Wenn du eine Aufgabe auf einen späteren Tag verschiebst, wird die zugehörige Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Eine Aufgabe mit „Später senden“ behält ihre Uhrzeit.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben erscheinen auch in Microsoft To Do. Dazu gehören auch zurückgestellte und wartende Aufgaben. Sie enthalten ihr Fälligkeitsdatum und einen Link zurück zur Aufgabe: Private Aufgaben erscheinen in einer Liste namens **Personal - The Machine**, Aufgaben für die Arbeit in **Work - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird der Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten zu einer Aufgabe bleiben hier. Eine zuvor **The Machine** genannte Liste wird zu **Work - The Machine**, einschließlich ihrer Aufgaben.

Microsoft To Do kann keine Priorisierung von anderen Apps übernehmen. Deshalb werden Kopien, die deine Aufmerksamkeit brauchen, als wichtig markiert, wartende und zurückgestellte dagegen nicht. Sortiere eine Liste nach Wichtigkeit, damit sie oben angezeigt werden. Änderst du die Wichtigkeit selbst, bleibt sie so, bis die Aufgabe verschoben wird.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder aufgenommen wird. Wenn andere am Zug sind, erhält ihre Kopie die Kategorie **Waiting** (wartend) und wird auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufragen. Die ursprüngliche Frist bleibt in The Machine bei der Aufgabe. Deine eigenen Notizen bleiben so, wie du sie geschrieben hast.

Wenn du eine Kopie selbst auf einen späteren Tag verschiebst, wird die Aufgabe samt ihren anderen Kopien ebenfalls verschoben. Ein von The Machine festgelegtes Datum zählt nie als neue Zurückstellung.

Eine Kopie, die für eine geplante Benachrichtigung vorgemerkt ist, bleibt offen und erhält dieses Datum, bis die Aufgabe geschlossen wird oder die Vormerkung endet. Andernfalls wird eine Aufgabe, die erledigt aussieht, in Microsoft To Do abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Microsoft To Do geändert. Dann gilt deine Änderung.

Wenn eine dieser Listen geteilt ist, werden dort keine Kopien abgelegt. Verschiebst du eine Kopie in eine andere eigene, nicht geteilte Liste, bleibt die Verknüpfung bestehen. Verschiebst du eine Aufgabe in eine geteilte Liste oder teilst ihre Liste, kann deine Machine sie nicht mehr ändern.

- Wenn du eine Aufgabe hier als Erledigt oder Nicht nötig markierst, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Ändert eine Kopie ihren Bereich, wird sie deshalb in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die zugehörige Aufgabe hier als Nicht nötig geschlossen. Das lässt sich mit **Rückgängig** rückgängig machen.
- Wenn du eine Aufgabe in Microsoft To Do als erledigt markierst, wird sie auch hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu beenden, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben an Microsoft To Do gesendet, die du ab dann dafür auswählst.

## Verbinden

Öffne unter **Verbindungen** den Bereich **Projekte und Aufgaben**, wähle Microsoft To Do und dann **Mit Microsoft anmelden**. Erteile anschließend den Zugriff. Du kannst ein persönliches, geschäftliches oder Schulkonto verwenden. Du wirst nicht gefragt, ob es zu Arbeit oder Privat gehört: Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du Microsoft To Do auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, kopple sie zuerst mit deinem Konto.

## Entfernen

Öffne unter **Verbindungen** Microsoft To Do und tippe auf **Details** und dann auf **Trennen**. Bei einer gehosteten Machine öffnet **Entfernen ↗** Microsoft To Do auf deiner Einrichtungsseite. Tippe dort auf **Entfernen**. Die bereits übernommenen Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
