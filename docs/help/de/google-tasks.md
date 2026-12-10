---
title: Google Tasks
area: connections
summary: Hol deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was auf einer Seite erledigt ist, ist es auch auf der anderen.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1f99fc56da4a1429
---
## Aufgaben übertragen

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitsdaten werden mit übertragen. Jede Aufgabe wird je nach Thema Arbeit oder Privates zugeordnet, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe in **Arbeit - The Machine** oder **Privat - The Machine** wird dem jeweiligen Bereich zugeordnet, und ihre Karte zeigt **Arbeit und Privates**. Kürzlich erledigte Aufgaben bleiben zur Orientierung erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe hier verschoben. Google Tasks wird niemals mit einer Work Fleet geteilt.

Große Listen müssen möglicherweise in mehreren Durchläufen importiert werden. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben mit Fälligkeitsdatum heute oder kürzlich überschrittenem Fälligkeitsdatum übernommen, sobald sie relevant sind. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, führt zurück zu dieser Nachricht. Gibt es in der Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die neue Aufgabe ihr hinzugefügt.

## Was synchronisiert wird

- Wird eine Aufgabe in Google Tasks erledigt, wird die Aufgabe hier abgeschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Öffnest du eine Aufgabe in Google Tasks erneut, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird die zugehörige Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Löschst du eine deiner Aufgaben in Google Tasks, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine offenen Aufgaben erscheinen auch in Google Tasks, einschließlich zurückgestellter Aufgaben und Aufgaben, bei denen du auf andere wartest. Sie enthalten ihr Fälligkeitsdatum und einen Link zur Aufgabe in The Machine in den Notizen: private Aufgaben in einer Liste namens **Privat - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird der Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Kopien haben dieselbe Reihenfolge wie deine Aufgaben in The Machine: zuerst die, um die du dich kümmern musst, dann die, bei denen du auf andere wartest, und schließlich die zurückgestellten, jeweils mit dem Datum, an dem sie wieder anstehen. Verschiebst du eine Kopie an eine andere Stelle, bleibt sie dort, bis sich die Reihenfolge in The Machine ändert.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt bei der Aufgabe in The Machine. In den Notizen einer Kopie steht neben allem, was du hinzugefügt hast, eine Zeile **In The Machine öffnen**.

Eine Aufgabe, die als erledigt markiert wird, wird in Google Tasks abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel seitdem in Google Tasks geändert. In diesem Fall bleibt deine Änderung erhalten.

Die Nachrichten der Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt die Verknüpfung erhalten, solange der Link in den Notizen steht.

- Wenn du eine Aufgabe hier als **Erledigt** oder **Nicht nötig** markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit **Rückgängig** wird sie dort wieder geöffnet. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier als „Nicht nötig“ abgeschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Wird eine Aufgabe in Google Tasks erledigt, wird auch die zugehörige Aufgabe hier abgeschlossen, genau wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App jede Aufgabe. Wird eine Aufgabe in einer App erledigt, wird sie hier und auch in den anderen Apps abgeschlossen.

Um das zu beenden, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Aktivierst du die Option wieder, werden nur Aufgaben, die du ab dann auswählst, an Google Tasks übertragen.

## Verbinden

Tippe unter **Verbindungen** auf **+ Hinzufügen**, wähle Google Tasks und dann **Mit Google anmelden**. Erlaube anschließend den Zugriff auf deine Aufgaben. Google fragt diese Berechtigung selbst ab, und zwar nur, wenn du Google Tasks hinzufügst. Bei deiner ersten Google-Anmeldung wird sie nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verbinde es zuerst mit deinem Konto.

## Entfernen

Öffne unter **Verbindungen** Google Tasks und tippe dann auf **Details** und **Trennen**. Dadurch wird nur der Zugriff auf deine Aufgaben entfernt. Gmail und Calendar bleiben verbunden. Die bereits übernommenen Aufgaben bleiben hier und deine Google-Tasks-Listen bleiben unverändert.
