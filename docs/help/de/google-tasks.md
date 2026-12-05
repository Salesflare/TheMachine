---
title: Google Tasks
area: connections
summary: Übertrage deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was du in einer der beiden Apps erledigst, ist in beiden erledigt.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 9f64aef6d942ab94
---
## Aufgaben übertragen

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu übertragen. Titel und Fälligkeitsdaten werden ebenfalls übernommen. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe in **Work - The Machine** oder **Personal - The Machine** wird dem entsprechenden Bereich zugeordnet. Auf ihrer Karte wird **Arbeit und Privates** angezeigt. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Wenn du eine Aufgabe zwischen diesen beiden Listen verschiebst, wird auch die zugehörige Aufgabe hier verschoben. Google Tasks wird nie mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe benötigen. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übertragen wurden. Danach werden neue Aufgaben sowie Aufgaben, die heute oder seit Kurzem überfällig sind, übernommen, sobald sie relevant werden. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellt hast, führt zurück zu dieser Nachricht. Gibt es in dieser Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die neue Aufgabe damit verknüpft.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Google Tasks erledigst, wird die Aufgabe hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Google Tasks wieder öffnest, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Wenn du eine Aufgabe auf einen späteren Tag verschiebst, wird die zugehörige Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder früher, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine Aufgaben unter **Für dich** erscheinen auch in Google Tasks, zusammen mit ihrem Fälligkeitsdatum und einem Link zur Aufgabe in den Notizen. Persönliche Aufgaben kommen in eine Liste namens **Personal - The Machine**, berufliche in **Work - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird Arbeit zugeordnet und verschoben, sobald der Bereich bekannt ist.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wenn sie auf andere wartet, erhält ihre Kopie in den Notizen die Zeile „Wartet auf andere“ und wird auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufassen. Das Fälligkeitsdatum der Aufgabe bleibt als Zeile „Fällig“ in den Notizen stehen. Zurück in **Für dich** kommen nur Aufgaben, die deine Machine hinzugefügt hat.

Die Nachrichten zur Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt der Link erhalten, solange er in den Notizen steht.

- Wenn du eine Aufgabe hier als „Erledigt“ oder „Nicht nötig“ markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** öffnest du sie dort wieder. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier als „Nicht nötig“ geschlossen. Du kannst das mit **Rückgängig** rückgängig machen.
- Wenn du eine Aufgabe in Google Tasks erledigst, wird auch die zugehörige Aufgabe hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und in den anderen Apps geschlossen.

Um das zu beenden, deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben, die du ab dann auswählst, an Google Tasks übertragen.

## Verbinden

Öffne unter **Verbindungen** **+ Hinzufügen**, wähle Google Tasks und dann **Mit Google anmelden**. Erlaube anschließend den Zugriff auf deine Aufgaben. Google fragt nur dann selbst nach dieser Berechtigung, wenn du Google Tasks hinzufügst. Bei deiner ersten Anmeldung bei Google wird sie nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, musst du sie zuerst mit deinem Konto koppeln.

## Entfernen

Öffne unter **Verbindungen** Google Tasks und dann **Details** und **Trennen**. Dadurch wird nur der Zugriff auf deine Aufgaben aufgehoben. Gmail und Calendar bleiben verbunden. Bereits übertragene Aufgaben bleiben hier erhalten und deine Google-Tasks-Listen bleiben unverändert.
