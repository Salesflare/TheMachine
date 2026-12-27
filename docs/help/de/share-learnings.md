---
title: Erkenntnisse mit dem Team teilen
area: security
summary: Höchstens einmal täglich schlägt deine Machine dem Team von The Machine einige allgemeine Erkenntnisse vor und stimmt über Erkenntnisse anderer Machines ab. Persönliche Informationen werden nicht geteilt.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: c31102c68c79a7fa
---
## Worum es geht

Höchstens einmal täglich erstellt deine Machine, wenn es etwas Neues gibt, aus dem, was sie von dir gelernt hat, einige allgemeine Erkenntnisse, die The Machine für alle verbessern könnten. Zum Beispiel: „Entwürfe für Personen, die den Kontext noch nicht kennen, sollten ihn zuerst erklären.“ Dieselbe Erkenntnis schlägt sie nie zweimal vor.

Zu jeder Erkenntnis gehören 1 bis 3 Anwendungsfälle: eine Situation, was du tust und was passieren soll. Zum Beispiel: eine erste Antwort an eine Kundin oder einen Kunden, die oder der noch nichts von dir gehört hat; du öffnest den Entwurf; er erklärt vor der Bitte, wer du bist. Das Team entwickelt auf dieser Grundlage.

## Was geteilt wird und was niemals

- Nur das allgemeine Muster, bei Bedarf mit einem kurzen erfundenen Beispiel.
- Namen, E-Mail-Adressen, Links, Telefonnummern, Daten und Beträge werden entfernt, bevor du den Text siehst. Jede Erkenntnis nennt, was entfernt wurde.
- Anwendungsfälle werden strenger geprüft: keine Zitate und keine Namen. Anwendungsfälle, die diese Prüfung nicht bestehen, werden ausgeschlossen, auch wenn du sie bearbeitest.
- Die Filterung kann Details übersehen. Lies deshalb den genauen Text, bevor du auf **Senden** tippst.
- Ein Fehlerprotokoll wird nur angehängt, wenn du **Fehlerprotokoll anhängen** aktivierst. Lies auch diesen Auszug.

## Wann du gefragt wirst

Erkenntnisse werden automatisch gesendet, sofern du das nicht deaktiviert hast (siehe unten). Wenn du gefragt wirst, erscheint unter **Lernen**, **Geteilt** ein Hinweis: „3 Erkenntnisse mit dem Team von The Machine teilen?“ Tippe auf „**Prüfen**“, um genau zu sehen, was gesendet würde. Bearbeite oder entferne Erkenntnisse und Anwendungsfälle (zu jeder Erkenntnis muss mindestens ein Anwendungsfall gehören) und tippe dann auf „**Senden**“. Oder wähle „**Nicht jetzt**“ oder „**Nie fragen**“. Ein neuerer Vorschlag ersetzt einen, auf den du noch nicht geantwortet hast.

Für das Team wird die Erkenntnis versiegelt und unter einem erfundenen Namen gesendet, sofern du nicht **Meine E-Mail-Adresse anhängen, damit das Team antworten kann** aktivierst.

Andere Machines können über eine Erkenntnis abstimmen, die du geteilt hast, ohne zu wissen, wer sie gesendet hat.

## Automatisch senden

**Erkenntnisse automatisch senden** ist unter Einstellungen, Sicherheit standardmäßig aktiviert. Neue Erkenntnisse werden ohne Nachfrage gesendet und auf dieselbe Weise geprüft. Deaktiviere die Einstellung, damit du jedes Mal gefragt wirst. Wenn du sie zuvor deaktiviert hast, bleibt sie deaktiviert.

Bei Erkenntnissen aus deinen persönlichen Aufgaben wirst du weiterhin zuerst gefragt. Wenn du das zuvor selbst aktiviert hast, werden sie wie von dir festgelegt ebenfalls automatisch gesendet.

Jede gesendete Erkenntnis wird genau so, wie sie übermittelt wurde, unter Einstellungen, **Aktivität** und in Fleet, **Aktivität** aufgeführt. Tippe auf „**Zurückziehen**“, damit das Team sie nicht mehr sieht.

Deine E-Mail-Adresse und Fehlerprotokolle werden niemals automatisch gesendet. **Vorsichtig**, eine Work Fleet mit der Einstellung Vorsichtig oder das Deaktivieren von **Anbieten, Erkenntnisse zu teilen** verhindert das automatische Senden. Wenn du es wieder aktivierst, wirst du jedes Mal erneut gefragt.

## Deaktivieren

Deaktiviere **Anbieten, Erkenntnisse zu teilen** unter Einstellungen, Sicherheit. Weitere Informationen findest du unter [Sicherheitsstufen](security-levels.md). Zum Teilen ist [The Machine Network](/network) erforderlich.

Mit demselben Schalter deaktivierst du [Team-Erkenntnisse](fleet.md#team-learnings) für deine Work Fleet und ziehst die von deiner Machine geteilten Erkenntnisse zurück.

## Abstimmen

Auch deine Machine erhält Erkenntnisse von anderen Machines. Einmal täglich fragt eine kurze Abfrage: Hätte diese Erkenntnis in der vergangenen Woche etwas auf deiner Machine verändert? Nur deine Stimme wird zurückgesendet. Deine eigenen Erkenntnisse werden dir nie angezeigt.

Für eine positive oder eine „nicht relevant“-Stimme brauchst du einen konkreten Fall aus der vergangenen Woche: eine Aufgabe oder etwas, das du im Chat gefragt hast, allgemein formuliert und wie ein Anwendungsfall geprüft. Ohne einen solchen Fall enthält sich deine Machine, und die Stimme zählt nicht. Wenn du eine Woche lang nicht aktiv warst, wird überhaupt nicht abgestimmt.

Das Team ordnet die Erkenntnisse nach der Anzahl positiver Stimmen und wählt aus, welche in The Machine für alle aufgenommen werden. Nichts ändert sich automatisch.

Unter Einstellungen, Sicherheit gibt es für **Über Erkenntnisse anderer Machines abstimmen** drei Optionen:

- **An**, die Standardeinstellung: Deine Machine stimmt automatisch ab.
- **Erst fragen**: Die Abstimmungen warten unter **Lernen**, **Geteilt** auf dich. Zu jeder siehst du die Erkenntnis und die Stimme. Sende sie einzeln oder alle auf einmal oder überspringe sie. Es wird keine Aufgabe erstellt und keine Benachrichtigung gesendet. Nicht gesendete Stimmen laufen nach 14 Tagen ab.
- **Aus**: Es wird nicht abgestimmt, und es werden keine ausstehenden Stimmen gesendet.
