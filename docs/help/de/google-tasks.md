---
title: Google Tasks
area: connections
summary: Importiere deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was du auf der einen Seite erledigst, ist auf beiden Seiten erledigt.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1c28cc1a53d36d91
---
## Aufgaben verschieben

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitsdaten werden mit übernommen. Jede Aufgabe wird je nach Inhalt Work oder Personal zugeordnet, wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Work - The Machine** oder **Personal - The Machine** ablegst, wird diesem Bereich zugeordnet. Auf ihrer Karte steht **Arbeit und Privates**. Kürzlich erledigte Aufgaben bleiben zur Orientierung erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe verschoben. Google Tasks wird niemals mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe benötigen. Unter „**Aktivität**“ siehst du, wie viele Aufgaben importiert wurden, sobald der Import abgeschlossen ist. Danach werden neue Aufgaben sowie Aufgaben, die heute oder seit Kurzem überfällig sind, übernommen, sobald sie relevant sind. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, führt zurück zu dieser Nachricht. Gibt es in der Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die neue Aufgabe ihr zugeordnet.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Google Tasks erledigst, wird die entsprechende Aufgabe hier abgeschlossen. Mit „**Rückgängig**“ kannst du sie wieder öffnen.
- Öffnest du eine Aufgabe in Google Tasks erneut, kann auch die entsprechende Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird sie hier bis dahin zurückgestellt. Verschiebst du sie auf heute oder früher, wird die zurückgestellte Aufgabe wieder eingeblendet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine offenen Aufgaben erscheinen auch in Google Tasks, einschließlich zurückgestellter und wartender Aufgaben. Sie haben jeweils ein Fälligkeitsdatum und einen Link in den Notizen, der zur Aufgabe in The Machine führt: persönliche Aufgaben in einer Liste namens **Personal - The Machine**, berufliche in **Work - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, kommt zu Work und wird verschoben, sobald ihr Bereich bekannt ist.

Die Kopien haben dieselbe Reihenfolge wie deine Aufgaben in The Machine: zuerst die, um die du dich kümmern musst, dann die wartenden und schließlich die zurückgestellten, jeweils mit dem Datum, an dem sie wieder anstehen. Ziehst du eine Kopie an eine andere Stelle, bleibt sie dort, bis sich die Reihenfolge in The Machine ändert.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt bei der Aufgabe in The Machine erhalten. In den Notizen der Kopie steht neben deinen eigenen Notizen eine Zeile „**Open in The Machine**“.

Google Tasks speichert nur den Tag. Verschiebst du eine Kopie selbst auf einen späteren Tag, wird die Aufgabe samt ihren anderen Kopien mitverschoben. Ein Datum, das The Machine festgelegt hat, gilt nicht als neue Zurückstellung.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die Aufgabe abgeschlossen ist oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die erledigt aussieht, in Google Tasks abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Google Tasks geändert. Dann gilt dein Titel in Google Tasks.

Die Nachrichten der Aufgabe bleiben hier. Verschiebst du eine Kopie in eine andere Liste, bleibt der Link erhalten, solange er in den Notizen steht.

- Wenn du eine Aufgabe hier als Erledigt oder Nicht nötig markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit „**Rückgängig**“ wird sie dort wieder geöffnet. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier als Nicht nötig abgeschlossen. Du kannst das mit „**Rückgängig**“ rückgängig machen.
- Wenn du eine Aufgabe in Google Tasks erledigst, wird auch die zugehörige Aufgabe hier abgeschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind (Google Tasks und Todoist oder zwei Google Tasks-Konten), erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps abgeschlossen.

Um das zu beenden, deaktiviere unter „**Details**“ die Option „**Aufgaben hinzufügen und abschließen**“. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben, die du ab dann entscheidest, an Google Tasks übertragen.

## Verbinden

Öffne unter **Verbindungen** den Bereich **Projekte und Aufgaben**, wähle Google Tasks und dann **Mit Google anmelden**. Erlaube den Zugriff auf deine Aufgaben. Google fragt dich nur dann selbst nach diesem Zugriff, wenn du Google Tasks hinzufügst. Bei deiner ersten Anmeldung bei Google wird dieser Zugriff nie angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben verbunden. Wenn du The Machine selbst betreibst, kopple sie zuerst mit deinem Konto.

## Entfernen

Öffne unter „**Verbindungen**“ Google Tasks und wähle dann „**Details**“ und „**Trennen**“. Dadurch wird nur der Zugriff auf deine Aufgaben aufgehoben. Gmail und Calendar bleiben verbunden. Die bereits übernommenen Aufgaben bleiben hier erhalten und deine Google Tasks-Listen bleiben unverändert.
