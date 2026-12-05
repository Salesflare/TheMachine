---
title: Microsoft To Do
area: connections
summary: Hol deine offenen Aufgaben aus Microsoft To Do in The Machine und sieh deine Aufgaben auch dort. Was auf einer Seite erledigt ist, ist auf beiden erledigt.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 150a0831ddb3d939
---
## Aufgaben übernehmen

Verbinde Microsoft To Do, um offene Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden ebenfalls übernommen. Geteilte Listen werden nicht übernommen. Jede Aufgabe wird je nach Inhalt Arbeit oder Privates zugeordnet, genau wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du zu **Arbeit - The Machine** oder **Privates - The Machine** hinzufügst, wird der entsprechenden Seite zugeordnet. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Wenn du eine Aufgabe zwischen diesen beiden Listen verschiebst, wird auch die zugehörige Aufgabe verschoben. Microsoft To Do wird niemals mit einer Work Fleet geteilt.

Bei großen Listen kann der Abgleich mehrere Durchläufe dauern. Unter **Aktivität** siehst du, wie viele Aufgaben übernommen wurden, sobald der Import abgeschlossen ist. Danach werden neue Aufgaben sowie heute fällige oder kürzlich überfällige Aufgaben übernommen, wenn sie relevant werden. Eine markierte E-Mail führt zurück zu Outlook. Gibt es für dieselbe Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe dieser zugeordnet.

## Was synchronisiert wird

- Wird eine Aufgabe in Microsoft To Do erledigt, wird die zugehörige Aufgabe hier geschlossen. Mit **Rückgängig** kannst du sie wieder öffnen.
- Wenn du eine Aufgabe in Microsoft To Do wieder öffnest, kann auch die Aufgabe hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls hier übernommen.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier erhalten.

## Deine Aufgaben in Microsoft To Do

Deine Aufgaben unter **Für dich** werden auch in Microsoft To Do angezeigt, mit ihrem Fälligkeitsdatum und einem Link zurück zur Aufgabe: persönliche Aufgaben in einer Liste namens **Privates - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird der Arbeit zugeordnet und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten zur Aufgabe bleiben hier. Eine Liste namens **The Machine**, die du schon vorher hattest, wird zu **Arbeit - The Machine**, einschließlich ihrer Aufgaben.

Wenn eine Aufgabe **Für dich** verlässt (weil andere darauf warten oder du sie zurückstellst), wird ihre Kopie in Microsoft To Do als erledigt markiert. Sie wird wieder geöffnet, sobald die Aufgabe zurück ist. Wenn eine dieser Listen geteilt wird, werden keine Kopien dort abgelegt. Wenn du eine Kopie in eine andere eigene, nicht geteilte Liste verschiebst, bleibt die Verknüpfung erhalten. Wenn du eine Aufgabe in eine geteilte Liste verschiebst oder ihre Liste teilst, kann deine Machine sie nicht mehr ändern.

- Wenn du eine Aufgabe hier als erledigt oder nicht nötig markierst, wird sie in Microsoft To Do abgeschlossen, auch deine eigenen Aufgaben, wenn du sie selbst schließt. Mit **Rückgängig** wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do niemals gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Deshalb wird eine Kopie, deren Bereich sich ändert, in der anderen Liste neu erstellt und die alte Kopie entfernt. Eine Kopie, der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die zugehörige Aufgabe hier mit **Rückgängig** als nicht nötig geschlossen.
- Wird eine Aufgabe in Microsoft To Do erledigt, wird auch die zugehörige Aufgabe hier geschlossen, genauso wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind (Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten), erhält jede App alle Aufgaben. Wird eine Aufgabe in einer App erledigt, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu verhindern, deaktiviere unter **Details** die Option **Aufgaben hinzufügen und abschließen**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, wird nur das, was du ab dann auswählst, an Microsoft To Do übertragen.

## Verbinden

Drücke unter **Verbindungen** auf **+ Hinzufügen**, wähle Microsoft To Do und dann **Mit Microsoft anmelden**. Erlaube anschließend den Zugriff. Du kannst ein persönliches, geschäftliches oder Schulkonto verwenden. Du wirst nicht gefragt, ob es für Arbeit oder Privates ist: Auf der Karte steht **Arbeit und Privates**. Bei einer gehosteten Machine findest du Microsoft To Do auch unter **Weitere Quellen** auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, musst du sie zuerst mit deinem Konto verbinden.

## Entfernen

Öffne unter **Verbindungen** Microsoft To Do und wähle dann **Details** und **Trennen**. Bei einer gehosteten Machine kannst du auf der Einrichtungsseite **Entfernen** auswählen. Die bereits übernommenen Aufgaben bleiben hier und deine Microsoft To Do-Listen bleiben unverändert.
