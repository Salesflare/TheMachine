---
title: Google Tasks
area: connections
summary: Importiere deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was du auf der einen Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 56311b234b9af683
---
## Aufgaben übertragen

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu importieren. Titel und Fälligkeitsdaten werden übernommen. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, so wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Persönlich - The Machine** ablegst, wird dem jeweiligen Bereich zugeordnet und ihre Karte zeigt **Arbeit und Privates**. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe hier verschoben. Google Tasks wird niemals mit einer Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchläufen importiert. Unter **Aktivität** siehst du nach dem Import, wie viele Aufgaben hinzugekommen sind. Danach werden neue Aufgaben sowie Aufgaben importiert, die heute fällig oder kürzlich überfällig sind. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, führt zurück zu dieser Nachricht. Gibt es in der Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die Aufgabe ihr hinzugefügt.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Google Tasks erledigst, wird die Aufgabe hier geschlossen. Mit **Rückgängig** wird sie wieder geöffnet.
- Öffnest du eine Aufgabe in Google Tasks erneut, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird ihre Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier.

## Deine Aufgaben in Google Tasks

Deine offenen Aufgaben erscheinen auch in Google Tasks, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten ihr Fälligkeitsdatum und in den Notizen einen Link zurück zur Aufgabe. Private Aufgaben kommen in eine Liste namens **Persönlich - The Machine**, Arbeitsaufgaben in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch unklar ist, wird Arbeit zugeordnet und verschoben, sobald ihr Bereich feststeht.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder aufgenommen wird. Wartet die Aufgabe auf andere, erhält ihre Kopie in den Notizen die Zeile „Wartet auf andere“ und wird auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Das Fälligkeitsdatum der Aufgabe selbst bleibt als Zeile „Fällig“ in den Notizen erhalten. Unter **Für dich** erscheint weiterhin nur, was deine Machine hinzugefügt hat.

Eine Aufgabe, die erledigt aussieht, wird in Google Tasks abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch in die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Google Tasks geändert. Dann gilt der Titel aus Google Tasks.

Die Nachrichten der Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt die Verknüpfung erhalten, solange sie in den Notizen steht.

- Wenn du eine Aufgabe hier als Erledigt oder Nicht nötig markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** wird sie dort wieder geöffnet. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird ihre Aufgabe hier mit **Rückgängig** als Nicht nötig geschlossen.
- Wenn du eine Aufgabe in Google Tasks erledigst, wird ihre Aufgabe hier geschlossen, genau wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu beenden, deaktiviere unter „**Details**“ die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin importiert. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben, die du ab diesem Zeitpunkt auswählst, an Google Tasks übertragen.

## Verbinden

Öffne unter „**Verbindungen**“ die Option „**+ Hinzufügen**“, wähle Google Tasks aus und klicke dann auf **Mit Google anmelden**, um den Zugriff auf deine Aufgaben zu erlauben. Google fragt nur dann danach, wenn du Google Tasks hinzufügst. Bei deiner ersten Anmeldung bei Google wird dieser Zugriff nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verknüpfe sie zuerst mit deinem Konto.

## Entfernen

Öffne unter „**Verbindungen**“ Google Tasks und dann „**Details**“ und „**Trennen**“. Dadurch wird nur der Zugriff auf deine Aufgaben entfernt. Gmail und Calendar bleiben verbunden. Die bereits importierten Aufgaben bleiben hier und deine Google-Tasks-Listen bleiben unverändert.
