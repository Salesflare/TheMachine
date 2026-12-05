---
title: Google Tasks
area: connections
summary: Übernimm deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was du auf einer Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## Aufgaben übertragen

Verbinde Google Tasks, um offene Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitsdaten werden mit übernommen. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Bei großen Listen kann es mehrere Durchläufe geben. **Aktivität** zeigt nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie heute fällige und kürzlich überfällige Aufgaben übernommen, sobald sie relevant sind. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, enthält einen Link zurück zur Nachricht. Gibt es für diese Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die Aufgabe ihr zugeordnet.

## Was synchronisiert wird

- Erledigst du eine Aufgabe in Google Tasks, wird die Aufgabe hier geschlossen. Mit **Rückgängig** öffnest du sie wieder.
- Öffnest du eine Aufgabe in Google Tasks erneut, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine Aufgaben unter **Für dich** werden auch in Google Tasks angezeigt, zusammen mit ihrem Fälligkeitsdatum und einem Link zur Aufgabe in den Notizen. Persönliche Aufgaben kommen in eine Liste namens **Persönlich - The Machine**, berufliche Aufgaben in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, kommt in „Arbeit“ und wird verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten der Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt die Verknüpfung bestehen, solange der Link in den Notizen erhalten bleibt.

- Wenn du eine Aufgabe hier als erledigt oder **Nicht nötig** markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** öffnest du sie dort wieder. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier als **Nicht nötig** geschlossen. Du kannst das mit **Rückgängig** rückgängig machen.
- Erledigst du eine Aufgabe in Google Tasks, wird sie auch hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu beenden, deaktiviere **Kann Dinge tun** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur die Aufgaben, die du ab dann auswählst, an Google Tasks übertragen.

## Verbinden

Öffne **Verbindungen**, tippe auf **+ Hinzufügen** und wähle Google Tasks. Tippe dann auf **Mit Google anmelden** und erlaube den Zugriff auf deine Aufgaben. Google fragt nur dann danach, wenn du Google Tasks hinzufügst. Bei deiner ersten Google-Anmeldung wird dieser Zugriff nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verknüpfe es zuerst mit deinem Konto.

## Verbindung trennen

Öffne unter **Verbindungen** Google Tasks und tippe dann auf **Details** und **Trennen**. Dadurch wird nur der Zugriff auf deine Aufgaben aufgehoben. Gmail und Calendar bleiben verbunden. Bereits übernommene Aufgaben bleiben hier erhalten und deine Google-Tasks-Listen bleiben unverändert.
