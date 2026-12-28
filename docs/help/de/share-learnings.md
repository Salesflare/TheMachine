---
title: Erkenntnisse mit dem Team teilen
area: security
summary: Höchstens einmal täglich bietet deine Machine dem Team von The Machine einige allgemeine Erkenntnisse an und stimmt über Erkenntnisse anderer Machines ab. Persönliche Informationen werden nicht geteilt.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: 9b971e51616bbfe3
---
## Worum es geht

Höchstens einmal täglich erstellt deine Machine, wenn es etwas Neues gibt, aus dem, was sie von dir gelernt hat, einige allgemeine Erkenntnisse, die The Machine für alle verbessern könnten. Zum Beispiel: „Entwürfe für Personen, die den Kontext noch nicht kennen, sollten ihn zuerst erklären.“ Dieselbe Erkenntnis wird nie zweimal angeboten.

Zu jeder Erkenntnis gehören 1 bis 3 Anwendungsfälle: eine Situation, was du tust und was passieren sollte. Zum Beispiel: eine erste Antwort an einen Kunden, der noch nichts von dir gehört hat; du öffnest den Entwurf; darin steht zuerst, wer du bist, bevor du um etwas bittest. Das Team entwickelt darauf aufbauend.

## Was geteilt wird und was nie

- Nur das allgemeine Muster, mit einem kurzen erfundenen Beispiel, wenn es hilfreich ist.
- Namen, E-Mail-Adressen, Links, Telefonnummern, Datumsangaben und Beträge werden entfernt, bevor du die Erkenntnis siehst. Bei jeder Erkenntnis steht, was entfernt wurde.
- Anwendungsfälle werden strenger geprüft: keine Zitate und keine Namen. Anwendungsfälle, die diese Prüfung nicht bestehen, werden weggelassen, auch nachdem du sie bearbeitet hast.
- Beim Filtern können Details übersehen werden. Lies deshalb den genauen Text, bevor du auf **Senden** tippst.
- Ein Fehlerprotokoll wird nur angehängt, wenn du **Fehlerprotokoll anhängen** aktivierst. Lies auch diesen Auszug.

## Wann du gefragt wirst

Erkenntnisse werden automatisch gesendet, sofern du das nicht deaktiviert hast (siehe unten). Wenn du gefragt wirst, erscheint unter **Lernen**, **Geteilt** die Meldung „3 Erkenntnisse mit dem Team von The Machine teilen?“ Tippe auf **Prüfen**, um genau zu sehen, was geteilt würde. Bearbeite oder entferne Erkenntnisse und Anwendungsfälle. Jede Erkenntnis muss mindestens einen Anwendungsfall behalten. Tippe danach auf **Senden**. Oder wähle **Nicht jetzt** oder **Nie fragen**. Ein neues Angebot ersetzt ein Angebot, auf das du noch nicht geantwortet hast.

Für das Team bleibt alles anonym, und es wird unter einem erfundenen Namen gesendet, sofern du nicht **Meine E-Mail-Adresse anhängen, damit das Team antworten kann** aktivierst.

Andere Machines können über eine geteilte Erkenntnis abstimmen, ohne zu wissen, wer sie gesendet hat.

## Automatisch senden

**Erkenntnisse automatisch senden** ist unter Einstellungen, Sicherheit standardmäßig aktiviert. Neue Erkenntnisse werden ohne Nachfrage gesendet und genauso geprüft. Deaktiviere die Einstellung, damit du jedes Mal gefragt wirst. Wenn du sie zuvor deaktiviert hast, bleibt sie deaktiviert.

Bei Erkenntnissen aus deinen persönlichen Aufgaben wirst du weiterhin zuerst gefragt. Wenn du die automatische Freigabe dafür zuvor selbst aktiviert hast, werden sie ebenfalls automatisch gesendet, wie von dir festgelegt.

Jede gesendete Erkenntnis wird unter Einstellungen, **Aktivität** und in Fleet unter **Aktivität** genau so aufgeführt, wie sie gesendet wurde. Tippe auf **Zurückziehen**, damit das Team sie nicht mehr sehen kann. Deine Machine zieht eine Erkenntnis auch selbst zurück, wenn sich herausstellt, dass die Notiz, aus der sie gelernt hat, zu persönlich ist.

Deine E-Mail-Adresse und Fehlerprotokolle werden nie automatisch gesendet. **Vorsichtig**, eine Work Fleet mit der Sicherheitsstufe „Vorsichtig“ oder die Deaktivierung von **Anbieten, Erkenntnisse zu teilen** verhindert das automatische Senden. Wenn du die Einstellung wieder aktivierst, wirst du wieder jedes Mal gefragt.

## Deaktivieren

Deaktiviere **Anbieten, Erkenntnisse zu teilen** unter Einstellungen, Sicherheit. Weitere Informationen findest du unter [Sicherheitsstufen](security-levels.md). Zum Teilen brauchst du [The Machine Network](/network).

Mit demselben Schalter deaktivierst du [Team-Erkenntnisse](fleet.md#team-learnings) für deine Work Fleet und ziehst die Erkenntnisse zurück, die deine Machine geteilt hat.

## Abstimmen

Auch deine Machine erhält Erkenntnisse von anderen Machines. Einmal täglich fragt eine kurze Abfrage: Hätte diese Erkenntnis in der vergangenen Woche etwas auf deiner Machine verändert? Nur deine Stimme wird zurückgesendet. Deine eigenen Erkenntnisse werden dir nie angezeigt.

Für eine Stimme dafür, dass eine Erkenntnis nützlich oder nicht relevant ist, brauchst du einen konkreten Fall aus der vergangenen Woche: eine Aufgabe oder etwas, wonach du im Chat gefragt hast. Der Fall wird allgemein beschrieben und wie ein Anwendungsfall geprüft. Ohne konkreten Fall enthält sich deine Machine, und die Stimme wird nicht gezählt. Wenn du eine Woche lang nicht aktiv bist, wird gar nicht abgestimmt.

Das Team ordnet die Erkenntnisse nach der Anzahl nützlicher Stimmen und entscheidet, welche davon in The Machine für alle aufgenommen werden. Nichts ändert sich automatisch.

Unter Einstellungen, Sicherheit bietet **Über Erkenntnisse anderer Machines abstimmen** drei Möglichkeiten:

- **An**: Das ist die Standardeinstellung. Deine Machine stimmt automatisch ab.
- **Erst fragen**: Stimmen warten unter **Lernen**, **Geteilt** auf dich. Jede enthält die Erkenntnis und die Stimme. Sende sie einzeln oder alle auf einmal oder überspringe sie. Es gibt weder eine Aufgabe noch eine Benachrichtigung. Nicht gesendete Stimmen laufen nach 14 Tagen ab.
- **Aus**: Es wird nicht abgestimmt, und es werden keine ausstehenden Stimmen gesendet.
