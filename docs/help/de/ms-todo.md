---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Was du auf einer Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d709207efdc0024c
---
## Aufgaben übertragen

Verbinde Microsoft To Do, um die offenen Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden mit übernommen. Geteilte Listen werden nicht übernommen. Jede Aufgabe wird je nach Thema Arbeit oder Privates zugeordnet, wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du zu **Arbeit - The Machine** oder **Privat - The Machine** hinzufügst, landet im entsprechenden Bereich. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch ihre Aufgabe hier verschoben. Microsoft To Do wird nie mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe brauchen. Unter **Aktivität** siehst du, wie viele Aufgaben nach dem Import übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben übernommen, die heute oder seit Kurzem überfällig sind. Eine markierte E-Mail führt zurück zu Outlook. Gibt es zu derselben Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit verknüpft.

## Was synchron bleibt

- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird sie hier abgeschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Microsoft To Do wieder öffnest, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird sie hier bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird die zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben erscheinen auch in Microsoft To Do, einschließlich zurückgestellter und wartender Aufgaben. Sie enthalten ihr Fälligkeitsdatum und einen Link zurück zur Aufgabe: private Aufgaben in einer Liste namens **Privat - The Machine**, Aufgaben aus dem Arbeitsbereich in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird dem Arbeitsbereich zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten zur Aufgabe bleiben hier. Eine bestehende Liste namens **The Machine** wird zu **Arbeit - The Machine**, einschließlich ihrer Aufgaben.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, erhält ihre Kopie die Kategorie **Wartend** und wird auf den Zeitpunkt verschoben, an dem es Zeit ist, nachzufassen. Das Fälligkeitsdatum der Aufgabe selbst bleibt als Zeile „Fällig“ in den Notizen der Aufgabe erhalten, außer die Notizen sind formatiert. Formatierte Notizen werden nie geändert. In **Für dich** landen nur Aufgaben, die deine Machine hinzugefügt hat.

Eine Aufgabe, die erledigt aussieht, wird in Microsoft To Do abgehakt und wieder geöffnet, wenn sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, außer du hast den Titel inzwischen in Microsoft To Do geändert. Dann hat deine Änderung Vorrang.

Wenn eine dieser Listen geteilt wird, werden dort keine Kopien abgelegt. Verschiebst du eine Kopie in eine andere eigene, nicht geteilte Liste, bleibt die Verknüpfung bestehen. Verschiebst du eine Aufgabe in eine geteilte Liste oder teilst du ihre Liste, ändert deine Machine sie nicht mehr.

- Wenn du eine Aufgabe hier als erledigt oder **Nicht nötig** markierst, wird sie in Microsoft To Do abgeschlossen. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst abschließt. Mit **Rückgängig** wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Ändert eine Kopie ihren Bereich, wird sie deshalb in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die zugehörige Aufgabe hier als „Nicht nötig“ abgeschlossen. Das lässt sich mit **Rückgängig** rückgängig machen.
- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird sie hier abgeschlossen, genauso wie deine eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und auch in den anderen Apps abgeschlossen.

Um das zu beenden, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, wird nur noch das, was du ab diesem Zeitpunkt entscheidest, an Microsoft To Do übertragen.

## Verbinden

Öffne **Verbindungen**, tippe auf **+ Hinzufügen**, wähle Microsoft To Do und dann **Mit Microsoft anmelden**. Erlaube anschließend den Zugriff. Du kannst ein privates, geschäftliches oder Schulkonto verwenden. Es wird nicht nach Arbeit oder Privatem gefragt. Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du Microsoft To Do auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, verknüpfe sie zuerst mit deinem Konto.

## Entfernen

Öffne unter **Verbindungen** Microsoft To Do und tippe dann auf **Details** und **Trennen**. Bei einer gehosteten Machine kannst du Microsoft To Do auf der Einrichtungsseite über **Entfernen** entfernen. Die bereits übernommenen Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
