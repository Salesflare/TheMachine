---
title: Erkenntnisse mit dem Team teilen
area: security
summary: Höchstens einmal täglich sendet deine Machine einige allgemeine Erkenntnisse an das Team von The Machine und stimmt über Erkenntnisse anderer Machines ab.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: e9c729ea48da8198
---
## Worum es geht

Höchstens einmal täglich erstellt deine Machine, wenn es etwas Neues gibt, aus dem, was sie von dir gelernt hat, einige allgemeine Erkenntnisse, die The Machine für alle verbessern könnten. Zum Beispiel: „Entwürfe für Personen, die den Kontext noch nicht kennen, sollten ihn zuerst erklären.“ Dieselbe Erkenntnis wird nie zweimal angeboten.

Zu jeder Erkenntnis gehören 1 bis 3 Anwendungsfälle: eine Situation, was du tust und was passieren sollte. Zum Beispiel: eine erste Antwort an einen Kunden, der noch nichts von dir gehört hat; du öffnest den Entwurf; darin steht zuerst, wer du bist, bevor du um etwas bittest. Das Team entwickelt darauf aufbauend.

## Was geteilt wird und was nie

- Nur das allgemeine Muster, mit einem kurzen erfundenen Beispiel, wenn es hilfreich ist.
- Keine Inhalte aus Unterhaltungen, die du auf **Nur du** gesetzt hast, oder mit Personen, die du privat hältst.
- Namen, E-Mail-Adressen, Links, Telefonnummern, Datumsangaben und Beträge werden vorher so gut wie möglich entfernt. Bei jeder Erkenntnis steht dabei, was entfernt wurde.
- Anwendungsfälle werden strenger geprüft: keine Zitate und keine Namen. Anwendungsfälle, die diese Prüfung nicht bestehen, werden weggelassen, auch nachdem du sie bearbeitet hast.
- Die Filterung kann Details übersehen. Wenn du gefragt wirst, lies den genauen Text, bevor du auf **Senden** tippst.
- Ein Fehlerprotokoll wird nur angehängt, wenn du **Fehlerprotokoll anhängen** aktivierst. Lies auch diesen Auszug.

## Wann du gefragt wirst

Erkenntnisse werden automatisch gesendet, außer du hast festgelegt, dass du vorher gefragt wirst, oder sie stammen aus Aufgaben aus Privat (siehe unten).

Wenn du gefragt wirst, erscheint unter **Lernen**, **Geteilt** eine Notiz mit der Frage: „3 Erkenntnisse mit dem Team von The Machine teilen?“ Tippe auf **Prüfen**, um genau zu sehen, was gesendet würde. Bearbeite oder entferne Erkenntnisse und Anwendungsfälle (jede Erkenntnis behält mindestens einen Anwendungsfall) und tippe dann auf **Senden**. Oder wähle **Nicht jetzt** oder **Nie fragen**. Ein neues Angebot ersetzt ein unbeantwortetes.

Für das Team bleibt alles anonym, und es wird unter einem erfundenen Namen gesendet, sofern du nicht **Meine E-Mail-Adresse anhängen, damit das Team antworten kann** aktivierst.

Andere Machines können über eine geteilte Erkenntnis abstimmen, ohne zu wissen, wer sie gesendet hat.

## Automatisch senden

Neue Erkenntnisse werden ohne Nachfrage gesendet und genauso geprüft. Wenn du vorher festgelegt hast, jedes Mal gefragt zu werden, bleibt das so.

Bei Erkenntnissen aus Aufgaben aus Privat wirst du weiterhin zuerst gefragt. Erkenntnisse darüber, wie du bei einer Aufgabe aus Privat schreibst, bleiben außen vor. Dazu wirst du also nicht gefragt. Wenn du zuvor selbst aktiviert hattest, dass sie automatisch gesendet werden, werden sie weiterhin automatisch gesendet.

Alle gesendeten Erkenntnisse, auch automatisch gesendete, werden genau so, wie sie übermittelt wurden, unter Einstellungen, **Aktivität** und in Fleet unter **Aktivität** aufgeführt. Tippe dort auf **Zurückziehen**, damit das Team sie nicht mehr sieht. Deine Machine zieht sie automatisch zurück, wenn sich herausstellt, dass eine Notiz, aus der sie gelernt hat, zu privat ist.

Deine E-Mail-Adresse und Fehlerprotokolle werden nie automatisch gesendet. In einer Work Fleet mit der Sicherheitsstufe **Vorsichtig** wirst du jedes Mal gefragt. **Vorsichtig** oder das Ausschalten von **The Machine verbessern helfen** verhindert, dass Erkenntnisse gesendet werden.

## Deaktivieren

Schalte **The Machine verbessern helfen** unter Einstellungen, Sicherheit aus. Über diesen Schalter sendet deine Machine allgemeine Tipps, Stimmen zu Tipps, [Hilfe-Themen](help-chat.md#what-the-team-sees) und [Fehlerberichte](error-reports.md). Namen, Adressen, Nummern und Datumsangaben werden vorher so gut wie möglich entfernt. Deine Nachrichten, Aufgaben und Entwürfe werden nie gesendet. Dafür ist [The Machine Network](/network) erforderlich.

Wenn du den Schalter wieder einschaltest, bleiben alle Funktionen ausgeschaltet, die du zuvor einzeln deaktiviert hattest. Die Zeile unter dem Schalter nennt sie. Mit **Alles einschalten** schaltest du dort alles ein. Weitere Informationen findest du unter [Sicherheitsstufen](security-levels.md).

Mit demselben Schalter deaktivierst du [Team-Erkenntnisse](fleet.md#team-learnings) für deine Work Fleet und ziehst die Erkenntnisse zurück, die deine Machine geteilt hat.

## Abstimmen

Auch deine Machine erhält Erkenntnisse von anderen Machines. Einmal täglich prüft sie kurz: Hätte das in der vergangenen Woche etwas auf deiner Machine verändert? Zurückgesendet wird nur die Stimme mit einer kurzen Begründung in allgemeinen Worten. Deine eigenen Erkenntnisse erhältst du nie zurück.

Für eine Stimme dafür, dass eine Erkenntnis nützlich oder nicht relevant ist, brauchst du einen konkreten Fall aus der vergangenen Woche: eine Aufgabe oder etwas, wonach du im Chat gefragt hast. Der Fall wird allgemein beschrieben und wie ein Anwendungsfall geprüft. Ohne konkreten Fall enthält sich deine Machine, und die Stimme wird nicht gezählt. Wenn du eine Woche lang nicht aktiv bist, wird gar nicht abgestimmt.

Das Team ordnet die Erkenntnisse nach der Anzahl nützlicher Stimmen und entscheidet, welche davon in The Machine für alle aufgenommen werden. Nichts ändert sich automatisch.

Deine Machine stimmt automatisch ab. Wenn du vorher eine andere Einstellung gewählt hast, bleibt sie bestehen:

- **Erst fragen**: Stimmen warten unter **Lernen**, **Geteilt** auf dich. Jede enthält die Erkenntnis und die Stimme. Sende sie einzeln oder alle auf einmal oder überspringe sie. Es gibt weder eine Aufgabe noch eine Benachrichtigung. Nicht gesendete Stimmen laufen nach 14 Tagen ab.
- **Aus**: Es wird nicht abgestimmt, und es werden keine ausstehenden Stimmen gesendet.
