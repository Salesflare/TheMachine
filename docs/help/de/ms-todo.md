---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Erledigst du eine Aufgabe auf einer Seite, ist sie auf beiden erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 1ad6df7af223a3bb
---
## Aufgaben verschieben

Verbinde Microsoft To Do, um offene Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden übernommen. Geteilte Listen bleiben außen vor. Jede Aufgabe landet je nach Thema bei Arbeit oder Privates, genau wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privates - The Machine** legst, landet auf der entsprechenden Seite. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe verschoben. Microsoft To Do wird nie mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe brauchen. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie heute fällige und kürzlich überfällige Aufgaben übernommen, sobald sie relevant sind. Eine markierte E-Mail führt zurück zu Outlook. Gibt es zu derselben Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe dieser zugeordnet.

## Was synchronisiert wird

- Erledigst du eine Aufgabe in Microsoft To Do, wird die Aufgabe hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Öffnest du eine Aufgabe in Microsoft To Do erneut, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird ihre Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Löschst du eine deiner Aufgaben in Microsoft To Do, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben erscheinen auch in Microsoft To Do, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten das Fälligkeitsdatum und einen Link zurück zur Aufgabe: private Aufgaben in einer Liste namens **Privates - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, landet bei Arbeit und wird verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten zur Aufgabe bleiben hier. Eine Liste namens **The Machine** wird mit ihren Aufgaben zu **Arbeit - The Machine**.

Microsoft To Do kann keine Reihenfolge von anderen Apps übernehmen. Deshalb sind Kopien von Aufgaben, für die du etwas tun musst, als wichtig markiert. Wartende und zurückgestellte Aufgaben sind es nicht. Sortiere eine Liste nach Wichtigkeit, damit sie oben angezeigt werden. Änderst du die Wichtigkeit selbst, bleibt sie so, bis die Aufgabe verschoben wird.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, erhält ihre Kopie die Kategorie **Wartend** und wird auf den Zeitpunkt verschoben, an dem du nachfragen solltest. Die ursprüngliche Frist bleibt bei der Aufgabe in The Machine. Deine eigenen Notizen bleiben unverändert.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die Aufgabe geschlossen wird oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die als erledigt gilt, in Microsoft To Do abgehakt und wieder geöffnet, wenn sie erneut ansteht. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Microsoft To Do geändert. Dann bleibt deine Änderung erhalten.

Ist eine dieser Listen geteilt, werden dort keine Kopien abgelegt. Verschiebst du eine Kopie in eine andere deiner nicht geteilten Listen, bleibt die Verknüpfung erhalten. Verschiebst du eine Aufgabe in eine geteilte Liste oder teilst du ihre Liste, kann deine Machine sie nicht mehr ändern.

- Wenn du eine Aufgabe hier als Erledigt oder **Nicht nötig** markierst, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** kannst du sie dort wieder öffnen. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Microsoft To Do kann Aufgaben nicht zwischen Listen verschieben. Ändert eine Kopie ihren Bereich, wird sie deshalb in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Löschst du eine Kopie in Microsoft To Do, wird ihre Aufgabe hier als „Nicht nötig“ geschlossen. Das kannst du mit **Rückgängig** rückgängig machen.
- Erledigst du eine Aufgabe in Microsoft To Do, wird ihre Aufgabe hier geschlossen. Das gilt auch für deine eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und auch in den anderen Apps geschlossen.

Deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**, um das zu verhindern. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben, die du ab dann auswählst, an Microsoft To Do übertragen.

## Verbinden

Tippe unter **Verbindungen** auf **+ Hinzufügen**, wähle Microsoft To Do und dann **Bei Microsoft anmelden**. Erlaube anschließend den Zugriff. Du kannst ein privates, geschäftliches oder Schulkonto verwenden. Du musst nicht zwischen Arbeit und Privatem wählen: Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du die Verbindung auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Verbindung trennen

Öffne unter **Verbindungen** Microsoft To Do und wähle **Details** und dann **Trennen**. Bei einer gehosteten Machine wählst du auf der Einrichtungsseite **Entfernen**. Bereits übernommene Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
