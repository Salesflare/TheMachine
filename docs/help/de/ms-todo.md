---
title: Microsoft To Do
area: connections
summary: Übernimm deine offenen Microsoft To Do-Aufgaben in The Machine und sieh deine Aufgaben auch dort. Was auf der einen Seite erledigt ist, ist es auch auf der anderen.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## Aufgaben übernehmen

Verbinde Microsoft To Do, um die offenen Aufgaben aus deinen eigenen Listen zu übernehmen. Du musst sie vorher nicht exportieren. Titel und Fälligkeitsdaten werden übernommen. Geteilte Listen werden nicht übernommen. Kürzlich erledigte Aufgaben bleiben als Kontext erhalten und werden nicht zu Aufgaben.

Große Listen werden möglicherweise in mehreren Durchgängen übernommen. Unter „**Aktivität**“ siehst du, wie viele Aufgaben importiert wurden, sobald der Import abgeschlossen ist. Danach werden neue Aufgaben sowie Aufgaben übernommen, die heute oder seit Kurzem überfällig sind. Eine markierte E-Mail enthält einen Link zurück zu Outlook. Gibt es für dieselbe Unterhaltung bereits eine offene Aufgabe aus deinem verbundenen Outlook-Postfach, wird die Aufgabe damit zusammengeführt.

## Was synchronisiert bleibt

- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird sie auch hier geschlossen. Mit „**Rückgängig**“ kannst du das rückgängig machen.
- Wenn du eine Aufgabe in Microsoft To Do wieder öffnest, kann sie auch hier wieder geöffnet werden. Änderungen am Titel oder Fälligkeitsdatum einer offenen Aufgabe werden ebenfalls übernommen.
- Wenn du eine deiner Aufgaben in Microsoft To Do löschst, wird die Verknüpfung aufgehoben und die Aufgabe bleibt hier.

## Deine Aufgaben in Microsoft To Do

Deine Aufgaben unter „**Für dich**“ erscheinen auch in Microsoft To Do, mit ihrem Fälligkeitsdatum und einem Link zurück zur Aufgabe: persönliche Aufgaben in einer Liste namens **Persönlich - The Machine**, Aufgaben für die Arbeit in **Arbeit - The Machine**. Du kannst diese Listen umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, wird unter Arbeit abgelegt und verschoben, sobald ihr Bereich bekannt ist.

Die Nachrichten der Aufgabe bleiben hier. Eine Liste namens **The Machine** von früher wird zu **Arbeit - The Machine**, samt ihren Aufgaben.

Wenn eine Aufgabe nicht mehr unter „**Für dich**“ ist, weil andere am Zug sind oder du sie zurückgestellt hast, wird ihre Kopie in Microsoft To Do erledigt. Sobald die Aufgabe wieder da ist, wird sie dort erneut geöffnet. Ist eine dieser Listen geteilt, werden dort keine Kopien abgelegt. Wenn du eine Kopie in eine andere eigene, nicht geteilte Liste verschiebst, bleibt die Verknüpfung bestehen. Wenn du eine Aufgabe in eine geteilte Liste verschiebst oder ihre Liste teilst, kann deine Machine sie nicht mehr ändern.

- Wenn du eine Aufgabe hier als erledigt markierst oder **Nicht nötig** auswählst, wird sie in Microsoft To Do erledigt. Das gilt auch für deine eigenen Aufgaben, wenn du sie selbst schließt. Mit „**Rückgängig**“ wird sie dort wieder geöffnet. Deine eigenen Aufgaben werden in Microsoft To Do nie gelöscht. Microsoft To Do kann eine Aufgabe nicht zwischen Listen verschieben. Ändert sich der Bereich, wird deshalb in der anderen Liste eine neue Kopie erstellt und die alte entfernt. Eine Kopie, der du Notizen, eine Erinnerung oder eine Datei hinzugefügt hast, bleibt an ihrem Platz.
- Wenn du eine Kopie in Microsoft To Do löschst, wird die zugehörige Aufgabe hier als „Nicht nötig“ geschlossen. Mit „**Rückgängig**“ kannst du das rückgängig machen.
- Wenn du eine Aufgabe in Microsoft To Do erledigst, wird sie auch hier geschlossen, genau wie deine eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, etwa Microsoft To Do und Todoist oder zwei Microsoft To Do-Konten, erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu verhindern, schalte unter „**Details**“ die Option „**Kann Dinge tun**“ aus. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder einschaltest, wird nur noch das an Microsoft To Do gesendet, was du von da an auswählst.

## Verbinden

Öffne unter „**Verbindungen**“ die Option „**+ Hinzufügen**“, wähle Microsoft To Do und dann „**Mit Microsoft anmelden**“. Erlaube anschließend den Zugriff. Du kannst ein persönliches Konto sowie ein Arbeits- oder Schulkonto verwenden. Bei einer gehosteten Machine findest du die Option auch unter „**Weitere Quellen**“ auf der Einrichtungsseite. Wenn du The Machine selbst betreibst, musst du sie zuerst mit deinem Konto verknüpfen.

## Entfernen

Öffne unter „**Verbindungen**“ Microsoft To Do und wähle dann „**Details**“ und „**Trennen**“. Bei einer gehosteten Machine kannst du auf der Einrichtungsseite „**Entfernen**“ auswählen. Die bereits übernommenen Aufgaben bleiben hier, und deine Microsoft To Do-Listen bleiben unverändert.
