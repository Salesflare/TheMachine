---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Microsoft To Do-Aufgaben in The Machine und sieh deine Aufgaben auch dort. Was du auf der einen Seite erledigst, ist auf beiden erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: db9c2aa2e6a13624
---
## Aufgaben verschieben

Verbinde Microsoft To Do, um offene Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie nicht vorher exportieren. Titel und Fälligkeitsdaten werden mit übernommen. Freigegebene Listen bleiben außen vor. Jede Aufgabe landet je nach Thema unter Arbeit oder Privates, wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privates - The Machine** ablegst, landet auf der entsprechenden Seite. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch ihre Aufgabe hier verschoben. Microsoft To Do wird niemals mit einem Work Fleet geteilt.

Große Listen werden möglicherweise in mehreren Durchläufen importiert. **Aktivität** zeigt nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben, die heute fällig oder kürzlich überfällig sind, übernommen, sobald sie relevant sind. Eine markierte E-Mail führt zurück zu Outlook. Gibt es für dieselbe Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit verknüpft.

## Was synchronisiert wird

- Wird eine Aufgabe in Microsoft To Do als erledigt markiert, wird sie auch hier abgeschlossen. Mit **Rückgängig** kannst du sie wiederherstellen.
- Öffnest du eine Aufgabe in Microsoft To Do wieder, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird ihre Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder früher, wird eine zurückgestellte Aufgabe wieder angezeigt. Eine Aufgabe mit „Später senden“ behält ihre Uhrzeit.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier.

## Deine Aufgaben in Microsoft To Do

Deine Aufgaben unter **Für dich** erscheinen auch in Microsoft To Do, mit ihrem Fälligkeitsdatum und einem Link zurück zur Aufgabe: persönliche Aufgaben in einer Liste namens **Privates - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch unklar ist, landet unter Arbeit und wird verschoben, sobald ihr Bereich feststeht.

Die Nachrichten der Aufgabe bleiben hier. Eine bereits vorhandene Liste namens **The Machine** wird samt Aufgaben zu **Arbeit - The Machine**.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wartet sie auf andere, erhält ihre Kopie die Kategorie **Wartet** und wird auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufragen. Das Fälligkeitsdatum der Aufgabe bleibt als Zeile „Fällig“ in den Notizen erhalten, es sei denn, die Notizen sind formatiert. Formatierte Notizen werden nie geändert. Zurück in **Für dich** gelangt nur, was deine Machine hinzugefügt hat.

Wenn eine dieser Listen freigegeben ist, werden keine Kopien dorthin übertragen. Verschiebst du eine Kopie in eine andere eigene, nicht freigegebene Liste, bleibt die Verknüpfung bestehen. Verschiebst du eine Aufgabe in eine freigegebene Liste oder gibst ihre Liste frei, ändert deine Machine sie nicht mehr.

- Markierst du eine Aufgabe hier als Erledigt oder Nicht nötig, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit **Rückgängig** wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Da Microsoft To Do Aufgaben nicht zwischen Listen verschieben kann, wird eine Kopie, deren Bereich sich ändert, in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt, wo sie ist.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die zugehörige Aufgabe hier als Nicht nötig abgeschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Wird eine Aufgabe in Microsoft To Do als erledigt markiert, wird sie auch hier abgeschlossen, genau wie deine eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind (Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten), erhält jede App jede Aufgabe. Wird eine Aufgabe in einer App erledigt, wird sie hier und auch in den anderen Apps abgeschlossen.

Deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**, um das zu verhindern. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, wird nur noch das, wofür du dich ab dann entscheidest, an Microsoft To Do übertragen.

## Verbinden

Öffne **Verbindungen**, drücke **+ Hinzufügen**, wähle Microsoft To Do und dann **Mit Microsoft anmelden**. Erlaube anschließend den Zugriff. Du kannst ein privates, geschäftliches oder Schulkonto verwenden. Du musst nicht zwischen Arbeit und Privates wählen: Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du Microsoft To Do auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Entfernen

Öffne unter **Verbindungen** Microsoft To Do und wähle **Details** und dann **Trennen**. Bei einer gehosteten Machine kannst du auf der Einrichtungsseite **Entfernen** wählen. Die bereits übernommenen Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
