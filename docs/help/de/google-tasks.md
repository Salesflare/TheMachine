---
title: Google Tasks
area: connections
summary: Übernimm deine offenen Google Tasks in The Machine und sieh deine Aufgaben auch dort. Was du auf einer Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b095632d297baaa2
---
## Aufgaben verschieben

Verbinde Google Tasks, um die offenen Aufgaben aus deinen Listen zu übernehmen. Titel und Fälligkeitsdaten werden mit übernommen. Je nach Thema wird jede Aufgabe „Arbeit“ oder „Privates“ zugeordnet, wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Work - The Machine** oder **Personal - The Machine** ablegst, wird der entsprechenden Seite zugeordnet. Auf ihrer Karte wird **Arbeit und Privates** angezeigt. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch ihre Aufgabe hier verschoben. Google Tasks wird niemals mit einer Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchgängen übernommen. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben übernommen, die heute oder seit Kurzem überfällig sind, sobald sie relevant werden. Eine Aufgabe, die du aus einer Gmail-Nachricht erstellst, führt zurück zu dieser Nachricht. Gibt es in der Unterhaltung bereits eine offene Aufgabe von derselben Gmail-Adresse, wird die neue Aufgabe damit verknüpft.

## Was synchronisiert wird

- Wenn du eine Aufgabe in Google Tasks erledigst, wird die Aufgabe hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Öffnest du eine Aufgabe in Google Tasks wieder, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird sie bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Für eine Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Google Tasks löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Google Tasks

Deine offenen Aufgaben erscheinen ebenfalls in Google Tasks. Dazu gehören auch zurückgestellte Aufgaben und Aufgaben, die auf andere warten. Sie enthalten ihr Fälligkeitsdatum und einen Link zur Aufgabe in den Notizen: private Aufgaben in einer Liste namens **Personal - The Machine**, berufliche Aufgaben in **Work - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird „Arbeit“ zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Kopien haben dieselbe Reihenfolge wie deine Aufgaben in The Machine: zuerst die Aufgaben, um die du dich kümmern musst, dann die wartenden und zuletzt die zurückgestellten Aufgaben. Bei jeder steht das Datum, an dem sie wieder ansteht. Ziehst du eine Kopie an eine andere Stelle, bleibt sie dort, bis sich die Reihenfolge in The Machine ändert.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, erhält ihre Kopie in den Notizen die Zeile „Wartet auf andere“ und wird auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufassen. Das Fälligkeitsdatum der Aufgabe bleibt als Zeile „Fällig“ in den Notizen erhalten. Unter **Für dich** erscheinen nur Aufgaben, die deine Machine hinzugefügt hat.

Eine Aufgabe, die hier als erledigt gilt, wird in Google Tasks abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel seitdem in Google Tasks geändert. Dann hat deine Änderung Vorrang.

Die Nachrichten der Aufgabe bleiben hier. Wenn du eine Kopie in eine andere Liste verschiebst, bleibt die Verknüpfung erhalten, solange sie in den Notizen steht.

- Wenn du eine Aufgabe hier als „Erledigt“ oder „Nicht nötig“ markierst, wird sie in Google Tasks abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** wird sie dort wieder geöffnet. In Google Tasks wird nichts gelöscht.
- Wenn du eine Kopie in Google Tasks löschst, wird die zugehörige Aufgabe hier mit „Nicht nötig“ geschlossen. Du kannst sie mit **Rückgängig** wieder öffnen.
- Wenn du eine Aufgabe in Google Tasks erledigst, wird sie hier geschlossen, genau wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Google Tasks und Todoist oder zwei Google-Tasks-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und in den anderen Apps geschlossen.

Um das zu beenden, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch die Aufgaben an Google Tasks übermittelt, die du ab diesem Zeitpunkt auswählst.

## Verbinden

Tippe unter **Verbindungen** auf **+ Hinzufügen**, wähle Google Tasks und tippe dann auf **Mit Google anmelden**. Erlaube anschließend den Zugriff auf deine Aufgaben. Google fragt nur dann danach, wenn du Google Tasks hinzufügst. Bei deiner ersten Google-Anmeldung wird der Zugriff nicht angefragt. Wenn du ablehnst, ändert sich sonst nichts: Gmail und Calendar bleiben wie bisher verbunden. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Entfernen

Öffne unter **Verbindungen** Google Tasks und tippe dann auf **Details** und **Trennen**. Dadurch wird nur der Zugriff auf deine Aufgaben aufgehoben. Gmail und Calendar bleiben verbunden. Die bereits übernommenen Aufgaben bleiben hier und deine Google-Tasks-Listen bleiben unverändert.
