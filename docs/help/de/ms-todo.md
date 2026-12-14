---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Was auf der einen Seite erledigt ist, ist es auf beiden.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 33d930e60f0cf7a8
---
## Aufgaben verschieben

Verbinde Microsoft To Do, um die offenen Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden übernommen. Geteilte Listen werden nicht übernommen. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privates - The Machine** ablegst, wird dem entsprechenden Bereich zugeordnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Wenn du eine Aufgabe zwischen diesen beiden Listen verschiebst, wird auch die zugehörige Aufgabe hier verschoben. Microsoft To Do wird niemals mit einer Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchgängen übernommen. Unter „**Aktivität**“ siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben fällig für heute oder kürzlich überfällige Aufgaben übernommen, sobald sie relevant sind. Eine markierte E-Mail führt zurück zu Outlook. Gibt es bereits eine offene Aufgabe zur selben Unterhaltung aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit zusammengeführt.

## Was synchronisiert bleibt

- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird die zugehörige Aufgabe hier abgeschlossen. Mit „**Rückgängig**“ kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Microsoft To Do wieder öffnest, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Wenn du eine Aufgabe auf einen späteren Tag verschiebst, wird sie bis dahin zurückgestellt. Verschiebst du sie auf heute oder früher, wird die zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben erscheinen auch in Microsoft To Do, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten das Fälligkeitsdatum und einen Link zurück zur Aufgabe: Private Aufgaben findest du in einer Liste namens **Privates - The Machine**, berufliche Aufgaben in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten zur Aufgabe bleiben hier. Eine Liste namens **The Machine** wird mitsamt ihren Aufgaben in **Arbeit - The Machine** umbenannt.

Microsoft To Do kann keine Anweisungen von anderen Apps übernehmen. Deshalb werden Kopien, bei denen du etwas tun musst, als wichtig markiert, wartende und zurückgestellte Kopien dagegen nicht. Sortiere eine Liste nach Wichtigkeit, um sie ganz oben zu sehen. Wenn du die Wichtigkeit selbst änderst, bleibt sie so, bis die Aufgabe verschoben wird.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wenn sie auf andere wartet, erhält ihre Kopie die Kategorie **Wartend** und wird auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt für die Aufgabe in The Machine erhalten. Deine eigenen Notizen bleiben unverändert.

Wenn du eine Kopie selbst auf einen späteren Tag verschiebst, wird die Aufgabe samt ihren anderen Kopien ebenfalls verschoben. Ein von The Machine festgelegtes Datum zählt nie als neue Zurückstellung.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die Aufgabe abgeschlossen ist oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die als erledigt gilt, in Microsoft To Do abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel seitdem in Microsoft To Do geändert. Dann gilt deine Version.

Wenn eine dieser Listen geteilt wird, werden keine Kopien dort abgelegt. Wenn du eine Kopie in eine andere deiner nicht geteilten Listen verschiebst, bleibt die Verknüpfung bestehen. Wenn du eine Aufgabe in eine geteilte Liste verschiebst oder ihre Liste teilst, kann deine Machine sie nicht mehr ändern.

- Wenn du eine Aufgabe hier als erledigt oder „Nicht nötig“ markierst, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit „**Rückgängig**“ wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do niemals gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Ändert eine Kopie ihren Bereich, wird sie deshalb in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, zu der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die zugehörige Aufgabe hier mit „Nicht nötig“ abgeschlossen. Das lässt sich mit „**Rückgängig**“ rückgängig machen.
- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird sie hier abgeschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps abgeschlossen.

Um das zu verhindern, deaktiviere unter „**Details**“ die Option „**Aufgaben hinzufügen und abschließen**“. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur Aufgaben, die du ab diesem Zeitpunkt dafür auswählst, an Microsoft To Do übertragen.

## Verbinden

Tippe unter „**Verbindungen**“ auf „**+ Hinzufügen**“, wähle Microsoft To Do und dann „**Mit Microsoft anmelden**“. Erlaube anschließend den Zugriff. Du kannst ein persönliches, geschäftliches oder Schulkonto verwenden. Du wirst nicht nach Arbeit oder Privates gefragt. Auf der Karte steht „**Arbeit und Privates**“. Auf einer gehosteten Machine findest du Microsoft To Do auch unter „**Weitere Quellen**“ auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, musst du sie zuerst mit deinem Konto koppeln.

## Verbindung entfernen

Öffne unter „**Verbindungen**“ Microsoft To Do und tippe dann auf „**Details**“ und „**Trennen**“. Auf einer gehosteten Machine kannst du auf der Einrichtungsseite „**Entfernen**“ auswählen. Bereits übernommene Aufgaben bleiben hier erhalten, und deine Microsoft To Do-Listen bleiben unverändert.
