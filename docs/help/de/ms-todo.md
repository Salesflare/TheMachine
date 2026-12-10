---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Microsoft To Do-Aufgaben in The Machine und sieh deine Aufgaben auch dort. Was du in einer der Apps erledigst, ist in beiden erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9b0bfc5f6eb183b2
---
## Aufgaben verschieben

Verbinde Microsoft To Do, um die offenen Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden mit übernommen. Geteilte Listen werden nicht übernommen. Jede Aufgabe wird je nach Inhalt „Arbeit“ oder „Privat“ zugeordnet, genau wie eine Aufgabe, die du selbst hinzufügst. Aufgaben, die du in **Arbeit - The Machine** oder **Privat - The Machine** ablegst, werden dem jeweiligen Bereich zugeordnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe verschoben. Microsoft To Do wird niemals mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe benötigen. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie heute fällige oder kürzlich überfällige Aufgaben übernommen, sobald sie relevant werden. Eine markierte E-Mail führt zurück zu Outlook. Gibt es für dieselbe Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit verknüpft.

## Was synchronisiert wird

- Erledigst du eine Aufgabe in Microsoft To Do, wird die Aufgabe hier abgeschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Öffnest du eine Aufgabe in Microsoft To Do erneut, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird die zugehörige Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Löschst du eine deiner Aufgaben in Microsoft To Do, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben werden auch in Microsoft To Do angezeigt, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten ihr Fälligkeitsdatum und einen Link zurück zur Aufgabe: private Aufgaben in einer Liste namens **Privat - The Machine**, Aufgaben aus dem Arbeitsbereich in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird zunächst dem Arbeitsbereich zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Was in den Nachrichten der Aufgabe steht, bleibt hier. Eine zuvor **The Machine** genannte Liste wird zu **Arbeit - The Machine**, einschließlich ihrer Aufgaben.

Microsoft To Do kann keine Sortierreihenfolge von anderen Apps übernehmen. Deshalb werden Kopien von Aufgaben, die deine Aufmerksamkeit brauchen, als wichtig markiert, wartende und zurückgestellte Aufgaben dagegen nicht. Sortiere eine Liste nach Wichtigkeit, damit diese Aufgaben oben stehen. Änderst du die Markierung selbst, bleibt sie bestehen, bis die Aufgabe verschoben wird.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, erhält ihre Kopie die Kategorie **Wartend** und wird auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt bei der Aufgabe in The Machine. Deine eigenen Notizen bleiben unverändert.

Eine Aufgabe, die erledigt aussieht, wird in Microsoft To Do abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch in die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Microsoft To Do geändert. Dann gilt deine Änderung.

Wenn eine dieser Listen geteilt wird, werden keine Kopien dorthin übertragen. Verschiebst du eine Kopie in eine andere eigene, nicht geteilte Liste, bleibt die Verknüpfung bestehen. Verschiebst du eine Aufgabe in eine geteilte Liste oder teilst du ihre Liste, kann deine Machine die Aufgabe nicht mehr ändern.

- Wenn du eine Aufgabe hier als erledigt oder **Nicht nötig** markierst, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do niemals gelöscht. Microsoft To Do kann Aufgaben nicht zwischen Listen verschieben. Ändert eine Kopie den Bereich, wird sie daher in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, zu der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Löschst du eine Kopie in Microsoft To Do, wird die zugehörige Aufgabe hier mit **Rückgängig** als „Nicht nötig“ geschlossen.
- Erledigst du eine Aufgabe in Microsoft To Do, wird die zugehörige Aufgabe hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu deaktivieren, schalte **Aufgaben hinzufügen und abschließen** unter **Details** aus. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder einschaltest, werden nur noch Aufgaben an Microsoft To Do gesendet, die du ab dann auswählst.

## Verbinden

Öffne **Verbindungen**, drücke **+ Hinzufügen**, wähle Microsoft To Do und dann **Mit Microsoft anmelden**. Erlaube anschließend den Zugriff. Du kannst ein privates, geschäftliches oder Schulkonto verwenden. Eine Auswahl zwischen Arbeit und Privat gibt es nicht. Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du Microsoft To Do auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Verbindung trennen

Öffne **Verbindungen**, wähle Microsoft To Do und dann **Details** und **Trennen**. Bei einer gehosteten Machine kannst du auf der Einrichtungsseite **Entfernen** wählen. Die bereits übernommenen Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
