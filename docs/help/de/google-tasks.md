---
title: Google Tasks
area: connections
summary: Übertrage deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was auf der einen Seite erledigt ist, ist es auf beiden.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 2a81cd677571f29e
---
## Aufgaben übertragen

Verbinde Google Tasks, um offene Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitsdaten werden mit übernommen. Jede Aufgabe kommt je nach Thema zu Arbeit oder Privates, so wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privat - The Machine** einfügst, kommt in den entsprechenden Bereich. Auf ihrer Karte wird **Arbeit und Privates** angezeigt. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Wenn du eine Aufgabe zwischen diesen beiden Listen verschiebst, wird auch die zugehörige Aufgabe verschoben. Google Tasks wird nie mit einer Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchläufen importiert. Unter **Aktivität** siehst du, wie viele Aufgaben übernommen wurden, sobald der Import abgeschlossen ist. Danach werden neue Aufgaben sowie Aufgaben mit Fälligkeit heute oder vor Kurzem überfällige Aufgaben übernommen, wenn sie relevant sind. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, führt zurück zu dieser Nachricht. Wenn es in dieser Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse gibt, wird die Aufgabe damit verknüpft.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Google Tasks als erledigt markierst, wird die entsprechende Aufgabe hier abgeschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Google Tasks wieder öffnest, kann auch die entsprechende Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Wenn du eine Aufgabe auf einen späteren Tag verschiebst, wird die entsprechende Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit **Später senden** bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine offenen Aufgaben erscheinen auch in Google Tasks, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten ihr Fälligkeitsdatum und einen Link zur Aufgabe in den Notizen: private Aufgaben in einer Liste namens **Privat - The Machine**, Aufgaben aus dem Arbeitsbereich in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, kommt zu Arbeit und wird verschoben, sobald ihr Bereich bekannt ist.

Die Kopien haben dieselbe Reihenfolge wie deine Aufgaben in The Machine: zuerst die Aufgaben, um die du dich kümmern musst, dann wartende Aufgaben und schließlich zurückgestellte Aufgaben, jeweils mit dem Datum, an dem sie wieder anstehen. Wenn du eine Kopie an eine andere Stelle ziehst, bleibt sie dort, bis sich die Reihenfolge in The Machine ändert.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt bei der Aufgabe in The Machine erhalten. In den Notizen einer Kopie steht neben allem, was du hinzugefügt hast, eine Zeile **In The Machine öffnen**.

Google Tasks speichert nur den Tag. Verschiebst du eine Kopie selbst auf einen späteren Tag, wird die Aufgabe samt ihren anderen Kopien ebenfalls verschoben. Ein von The Machine festgelegtes Datum gilt nie als neue Zurückstellung.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die Aufgabe abgeschlossen ist oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die als erledigt erscheint, in Google Tasks abgehakt und wieder geöffnet, wenn sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel seitdem in Google Tasks geändert. In diesem Fall gilt deine Änderung.

Die Nachrichten der Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt die Verknüpfung erhalten, solange sie in den Notizen steht.

- Wenn du eine Aufgabe hier als erledigt oder **Nicht nötig** markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit **Rückgängig** wird sie dort wieder geöffnet. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier als „Nicht nötig“ abgeschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Wenn du eine Aufgabe in Google Tasks als erledigt markierst, wird die zugehörige Aufgabe hier abgeschlossen, genau wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App als erledigt markierst, wird sie hier und auch in den anderen Apps abgeschlossen.

Um das zu verhindern, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben, die du ab dann auswählst, zu Google Tasks übertragen.

## Verbinden

Öffne **Verbindungen**, tippe auf **+ Hinzufügen**, wähle Google Tasks und dann **Mit Google anmelden**. Erlaube anschließend den Zugriff auf deine Aufgaben. Google fragt nur dann danach, wenn du Google Tasks hinzufügst. Bei deiner ersten Anmeldung bei Google wird dieser Zugriff nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verknüpfe sie zuerst mit deinem Konto.

## Entfernen

Öffne unter **Verbindungen** Google Tasks und gehe dann zu **Details** und **Trennen**. Dadurch wird nur der Zugriff auf deine Aufgaben aufgehoben. Gmail und Calendar bleiben verbunden. Die bereits übernommenen Aufgaben bleiben hier und deine Google-Tasks-Listen bleiben unverändert.
