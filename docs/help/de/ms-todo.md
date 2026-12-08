---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Was du auf einer Seite erledigst, ist auf beiden Seiten erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 7a80dc33cae356d7
---
## Aufgaben verschieben

Verbinde Microsoft To Do, um offene Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden übernommen. Geteilte Listen werden nicht übernommen. Jede Aufgabe landet je nach Inhalt unter Arbeit oder Privat, genau wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privat - The Machine** ablegst, wird der entsprechenden Seite zugeordnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Verschiebst du eine Aufgabe zwischen diesen beiden Listen, wird auch die dazugehörige Aufgabe hier verschoben. Microsoft To Do wird niemals mit einer Work Fleet geteilt.

Bei großen Listen kann der Import mehrere Durchläufe dauern. Unter **Aktivität** siehst du nach Abschluss des Imports, wie viele Aufgaben übernommen wurden. Danach werden neue Aufgaben sowie Aufgaben übernommen, die heute fällig oder erst kürzlich überfällig sind. Eine markierte E-Mail enthält einen Link zurück zu Outlook. Gibt es zu derselben Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit verknüpft.

## Was synchron bleibt

- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird sie hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Microsoft To Do wieder öffnest, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Verschiebst du eine Aufgabe auf einen späteren Tag, wird die dazugehörige Aufgabe bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird eine zurückgestellte Aufgabe wieder geöffnet. Bei einer Aufgabe mit „Später senden“ bleibt die Uhrzeit erhalten.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Microsoft To Do

Deine offenen Aufgaben erscheinen auch in Microsoft To Do, einschließlich zurückgestellter Aufgaben und Aufgaben, die auf andere warten. Sie enthalten das Fälligkeitsdatum und einen Link zurück zur Aufgabe: private Aufgaben in einer Liste namens **Privat - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird zunächst der Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichteninhalte der Aufgabe bleiben hier. Eine Liste namens **The Machine** wird samt Aufgaben zu **Arbeit - The Machine**.

Microsoft To Do kann die Sortierung anderer Apps nicht übernehmen. Deshalb werden Kopien, für die du etwas tun musst, als wichtig markiert, Aufgaben, die auf andere warten oder zurückgestellt sind, dagegen nicht. Sortiere eine Liste nach Wichtigkeit, damit diese Aufgaben oben angezeigt werden. Wenn du die Wichtigkeit selbst änderst, bleibt sie so, bis die Aufgabe verschoben wird.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder ansteht. Wartet sie auf andere, erhält die Kopie die Kategorie **Wartend** und wird auf den Tag verschoben, an dem du nachhaken solltest. Das Fälligkeitsdatum der Aufgabe bleibt als Zeile „Fällig“ in den Notizen der Aufgabe erhalten, außer die Notizen sind formatiert. Formatierte Notizen werden nie geändert. Unter **Für dich** erscheinen nur Aufgaben, die deine Machine hinzugefügt hat.

Eine Aufgabe, die als erledigt gilt, wird in Microsoft To Do abgehakt und wieder geöffnet, falls sie zurückkommt. Ein neuer Titel hier wird auch für die Kopie übernommen, es sei denn, du hast den Titel seitdem in Microsoft To Do geändert. Dann bleibt deine Änderung erhalten.

Wenn eine dieser Listen geteilt ist, werden dort keine Kopien abgelegt. Verschiebst du eine Kopie in eine andere eigene, nicht geteilte Liste, bleibt die Verknüpfung bestehen. Verschiebst du eine Aufgabe in eine geteilte Liste oder teilst ihre Liste, ändert deine Machine sie nicht mehr.

- Wenn du eine Aufgabe hier als Erledigt oder Nicht nötig markierst, wird sie in Microsoft To Do abgeschlossen, auch wenn du deine eigenen Aufgaben selbst schließt. Mit **Rückgängig** öffnest du sie dort wieder. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Ändert eine Kopie ihren Bereich, wird sie deshalb in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, zu der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die dazugehörige Aufgabe hier mit **Rückgängig** als Nicht nötig geschlossen.
- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird auch die dazugehörige Aufgabe hier geschlossen, genau wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu verhindern, deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur noch Aufgaben, die du ab dann auswählst, an Microsoft To Do gesendet.

## Verbinden

Öffne unter **Verbindungen** die Option „**+ Hinzufügen**“, wähle Microsoft To Do und dann „**Mit Microsoft anmelden**“. Erlaube anschließend den Zugriff. Du kannst ein persönliches, geschäftliches oder Schulkonto verwenden. Du wirst nicht gefragt, ob es für Arbeit oder privat ist: Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du Microsoft To Do auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, verbinde sie zuerst mit deinem Konto.

## Verbindung trennen

Öffne unter **Verbindungen** Microsoft To Do und wähle dann „**Details**“ und „**Trennen**“. Bei einer gehosteten Machine kannst du auf der Einrichtungsseite „**Entfernen**“ wählen. Bereits übernommene Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
