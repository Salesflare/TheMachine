---
title: Microsoft To Do
area: connections
summary: Hol deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Was du auf einer Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9e501138245af7ea
---
## Aufgaben verschieben

Verbinde Microsoft To Do, um offene Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden übernommen. Geteilte Listen werden nicht übernommen. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privat - The Machine** ablegst, wird dem jeweiligen Bereich zugeordnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe verschoben. Microsoft To Do wird nie mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe benötigen. Unter **Aktivität** siehst du nach dem Import, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben mit Fälligkeit heute oder kürzlich überschrittenem Fälligkeitsdatum übernommen, sobald sie relevant sind. Eine markierte E-Mail enthält einen Link zurück zu Outlook. Gibt es für dieselbe Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit verknüpft.

## Was synchronisiert wird

- Erledigst du eine Aufgabe in Microsoft To Do, wird die zugehörige Aufgabe hier abgeschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Öffnest du eine Aufgabe in Microsoft To Do erneut, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird ihre Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder früher, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Löschst du eine deiner Aufgaben in Microsoft To Do, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben erscheinen auch in Microsoft To Do, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten ihr Fälligkeitsdatum und einen Link zurück zur Aufgabe: private Aufgaben in einer Liste namens **Privat - The Machine**, Aufgaben aus dem Bereich Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten der Aufgabe bleiben hier. Eine frühere Liste namens **The Machine** wird zu **Arbeit - The Machine**, einschließlich ihrer Aufgaben.

Microsoft To Do kann keine Priorität von anderen Apps übernehmen. Deshalb werden Kopien, die deine Aufmerksamkeit brauchen, als wichtig markiert, wartende und zurückgestellte Kopien dagegen nicht. Sortiere eine Liste nach Wichtigkeit, damit sie oben stehen. Änderst du die Einstellung selbst, bleibt sie so, bis die Aufgabe verschoben wird.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, erhält ihre Kopie die Kategorie **Wartend** und wird auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt in The Machine bei der Aufgabe erhalten. Deine eigenen Notizen bleiben unverändert.

Verschiebst du eine Kopie selbst auf einen späteren Tag, wird die Aufgabe samt ihren anderen Kopien ebenfalls verschoben. Ein von The Machine festgelegtes Datum gilt nie als neue Zurückstellung.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die zugehörige Aufgabe abgeschlossen ist oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die als erledigt erscheint, in Microsoft To Do abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch in die Kopie übernommen, es sei denn, du hast den Titel seitdem in Microsoft To Do geändert. Dann gilt deine Änderung.

Ist eine dieser Listen geteilt, werden dort keine Kopien abgelegt. Verschiebst du eine Kopie in eine andere eigene, nicht geteilte Liste, bleibt die Verknüpfung bestehen. Verschiebst du eine Aufgabe in eine geteilte Liste oder teilst ihre Liste, kann deine Machine sie nicht mehr ändern.

- Wenn du eine Aufgabe hier als Erledigt oder Nicht nötig markierst, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit **Rückgängig** wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Ändert eine Kopie also ihren Bereich, wird sie in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, zu der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Löschst du eine Kopie in Microsoft To Do, wird die zugehörige Aufgabe hier als Nicht nötig abgeschlossen. Du kannst das mit **Rückgängig** rückgängig machen.
- Erledigst du eine Aufgabe in Microsoft To Do, wird die zugehörige Aufgabe hier abgeschlossen, genau wie bei deinen eigenen Aufgaben.

Sind mehrere Aufgaben-Apps verbunden, zum Beispiel Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und auch in den anderen Apps abgeschlossen.

Um das zu beenden, deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Aktivierst du die Einstellung wieder, werden nur noch Aufgaben an Microsoft To Do gesendet, die du ab dann selbst auswählst.

## Verbinden

Öffne **Verbindungen**, tippe auf **+ Hinzufügen**, wähle Microsoft To Do und dann **Mit Microsoft anmelden**. Erlaube anschließend den Zugriff. Du kannst ein persönliches, geschäftliches oder Schulkonto verwenden. Du wirst nicht nach Arbeit oder Privates gefragt: Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du die Verbindung auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Verbindung entfernen

Öffne unter **Verbindungen** Microsoft To Do und wähle dann **Details** und **Trennen**. Bei einer gehosteten Machine kannst du auf der Einrichtungsseite **Entfernen** wählen. Bereits übernommene Aufgaben bleiben hier erhalten, und deine Microsoft To Do-Listen bleiben unverändert.
