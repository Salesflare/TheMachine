---
title: Google Tasks
area: connections
summary: Übertrage deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was auf einer Seite erledigt ist, ist es auf beiden.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: a959c08df30d0958
---
## Aufgaben übertragen

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitsdaten werden mit übernommen. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privates - The Machine** ablegst, wird dem entsprechenden Bereich zugeordnet und auf ihrer Karte mit **Arbeit und Privates** gekennzeichnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe hier verschoben. Google Tasks wird niemals mit einem Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchläufen übernommen. Unter **Aktivität** siehst du, wie viele Aufgaben nach Abschluss des Imports übernommen wurden. Danach werden neue Aufgaben sowie heute fällige oder kürzlich überfällige Aufgaben übernommen, sobald sie relevant werden. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, führt zurück zu dieser Nachricht. Gibt es in der Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die neue Aufgabe ihr hinzugefügt.

## Was synchronisiert wird

- Markierst du eine Aufgabe in Google Tasks als erledigt, wird die Aufgabe hier geschlossen. Mit **Rückgängig** holst du sie zurück.
- Öffnest du eine Aufgabe in Google Tasks wieder, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird die zugehörige Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird die zurückgestellte Aufgabe wieder geöffnet. Eine Aufgabe mit „Später senden“ behält ihre Uhrzeit.
- Löschst du eine deiner Aufgaben in Google Tasks, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine offenen Aufgaben erscheinen auch in Google Tasks, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten ihr Fälligkeitsdatum und einen Link zur Aufgabe in den Notizen: private Aufgaben in einer Liste namens **Privates - The Machine**, Aufgaben aus dem Arbeitsbereich in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch unklar ist, kommt zunächst in den Arbeitsbereich und wird verschoben, sobald ihr Bereich feststeht.

Die Kopien haben dieselbe Reihenfolge wie deine Aufgaben in The Machine: zuerst die Aufgaben, um die du dich kümmern musst, dann die wartenden und zuletzt die zurückgestellten, jeweils mit dem Datum, an dem sie wieder anstehen. Ziehst du eine Kopie an eine andere Stelle, bleibt sie dort, bis sich die Reihenfolge in The Machine ändert.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfragen solltest. Die ursprüngliche Frist bleibt bei der Aufgabe in The Machine. In den Notizen einer Kopie steht neben allem, was du hinzugefügt hast, die Zeile **In The Machine öffnen**.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis ihre Aufgabe geschlossen wird oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die erledigt aussieht, in Google Tasks abgehakt und wieder geöffnet, wenn sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel inzwischen in Google Tasks geändert. Dann bleibt deine Änderung erhalten.

Was in den Nachrichten zur Aufgabe steht, bleibt hier. Verschiebst du eine Kopie in eine andere Liste, bleibt die Verknüpfung bestehen, solange der Link in den Notizen erhalten bleibt.

- Markierst du eine Aufgabe hier als „Erledigt“ oder „Nicht nötig“, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** wird sie dort wieder geöffnet. In Google Tasks wird nichts gelöscht.
- Löschst du eine Kopie in Google Tasks, wird die zugehörige Aufgabe hier mit „Nicht nötig“ geschlossen. Das kannst du mit **Rückgängig** rückgängig machen.
- Markierst du eine Aufgabe in Google Tasks als erledigt, wird sie hier geschlossen, genau wie deine eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Wird eine Aufgabe in einer App als erledigt markiert, wird sie hier und auch ihre Kopien in den anderen Apps geschlossen.

Deaktiviere dazu unter „**Details**“ die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur Aufgaben an Google Tasks gesendet, die du ab diesem Zeitpunkt dafür bestimmst.

## Verbinden

Tippe unter „**Verbindungen**“ auf „**+ Hinzufügen**“, wähle Google Tasks und tippe dann auf „**Mit Google anmelden**“. Erlaube anschließend den Zugriff auf deine Aufgaben. Google fragt nur dann gesondert danach, wenn du Google Tasks hinzufügst. Bei deiner ersten Google-Anmeldung wird dieser Zugriff nicht eingeschlossen. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Entfernen

Öffne unter „**Verbindungen**“ Google Tasks und tippe dann auf „**Details**“ und „**Trennen**“. Dadurch wird nur der Zugriff auf deine Aufgaben aufgehoben. Gmail und Calendar bleiben verbunden. Bereits übernommene Aufgaben bleiben hier und deine Google-Tasks-Listen bleiben unverändert.
