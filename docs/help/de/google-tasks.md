---
title: Google Tasks
area: connections
summary: Übernimm deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was du auf der einen Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## Aufgaben verschieben

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitstermine werden mit übernommen. Jede Aufgabe wird je nach Thema „Arbeit“ oder „Privates“ zugeordnet, genauso wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privates - The Machine** ablegst, landet in diesem Bereich. Auf ihrer Karte wird **Arbeit und Privates** angezeigt. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die zugehörige Aufgabe hier verschoben. Google Tasks wird niemals mit einer Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchläufen übernommen. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie heute fällige und kürzlich überfällige Aufgaben übernommen, sobald sie relevant sind. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellst, führt zurück zu dieser Nachricht. Wenn für die Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse besteht, wird die neue Aufgabe ihr zugeordnet.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Google Tasks erledigst, wird die Aufgabe hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Öffnest du eine Aufgabe in Google Tasks wieder, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitstermin einer offenen Aufgabe werden ebenfalls übernommen.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine Aufgaben unter **Für dich** erscheinen auch in Google Tasks, mit ihrem Fälligkeitstermin und einem Link zurück zur Aufgabe hier in den Notizen der Google-Tasks-Aufgabe: private Aufgaben in einer Liste namens **Privates - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch unklar ist, landet zunächst unter Arbeit und wird verschoben, sobald ihr Bereich feststeht.

Die Nachrichten zu einer Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt der Link erhalten, solange der Link in den Notizen steht.

- Wenn du eine Aufgabe hier als Erledigt oder Nicht nötig markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** kannst du sie dort wieder öffnen. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier als Nicht nötig geschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Wenn du eine Aufgabe in Google Tasks erledigst, wird auch die zugehörige Aufgabe hier geschlossen, genauso wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps geschlossen.

Deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**, um das zu beenden. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben an Google Tasks gesendet, die du ab diesem Zeitpunkt auswählst.

## Verbinden

Öffne **Verbindungen**, tippe auf **+ Hinzufügen** und wähle Google Tasks. Tippe dann auf **Mit Google anmelden** und erlaube den Zugriff auf deine Aufgaben. Google fragt die Berechtigung selbst ab, und zwar nur, wenn du Google Tasks hinzufügst. Bei deiner ersten Google-Anmeldung wird sie nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Kalender bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Verbindung trennen

Öffne unter **Verbindungen** Google Tasks und tippe dann auf **Details** und **Trennen**. Dadurch wird nur der Zugriff auf deine Aufgaben entfernt. Gmail und Kalender bleiben verbunden. Die bereits übernommenen Aufgaben bleiben hier erhalten und deine Google-Tasks-Listen bleiben unverändert.
