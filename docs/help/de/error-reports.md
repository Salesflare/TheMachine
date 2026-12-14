---
title: Fehlerberichte
area: security
summary: Wenn etwas schiefläuft, teilt deine Machine dem Team von The Machine mit, was fehlgeschlagen ist und wo im Code. Niemals deine Nachrichten, Namen oder Adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: da0ef0291f378c40
---
## Was es ist

Wenn etwas in The Machine schiefläuft, sendet deine Machine unserem Team eine kurze, anonyme Fehlermeldung, damit wir das Problem beheben können, bevor es jemand meldet. Sie ist standardmäßig aktiviert und benötigt [The Machine Network](/network).

## Was gesendet wird

Nur diese Angaben je Fehlerart:

- die Art des Fehlers, z. B. `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine den Schritt, bei dem er auftrat;
- bei einer Synchronisierung oder auf einer Seite der App die Fehlermeldung, nachdem konkrete Angaben entfernt wurden: Zahlen, IDs, zitierter Text, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die Namen sein könnten. Bei einem Fehler im Dienst selbst wird keine Fehlermeldung gesendet;
- die Stelle im Code von The Machine, an der der Fehler auftrat, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler auftrat sowie wann er zum ersten und letzten Mal auftrat.

Zum Beispiel: `IndexError.fault_event`, bei `machine/faults.py:fault_event:246`, Version `05b17ee6ac79`, 1-mal.

## Was niemals gesendet wird

Was in deinen Nachrichten, Aufgaben, Entwürfen oder Chats steht. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher Fehler kommen

- Hintergrundaufgaben: neue Nachrichten prüfen, Aufgaben vorbereiten, Chats, Verbindungen und Synchronisierungen;
- das Dashboard in deinem Browser oder in der App, einschließlich der Fehler, die es dir angezeigt hat;
- fehlgeschlagene oder abgelaufene Anfragen vom Dashboard: welche Anfrage, niemals was sie gesendet hat;
- fehlgeschlagene Jobs von Programmieragenten: nur das Tool und die Art des Fehlers, etwa abgemeldet oder Nutzungslimit, in unseren eigenen Worten;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler der KI, nachdem konkrete Angaben entfernt wurden;
- die nächtliche Aktualisierung auf deinem Computer, wenn sie fehlschlägt oder hinterherhinkt: nur der Schritt oder der Grund.

Eine Prüfung, die wegen des Nutzungslimits deines KI-Plans angehalten wurde, gilt nicht als Fehler und wird nicht gesendet: Sie wartet, bis das Limit zurückgesetzt wird. Auch ein Fehler, weil deine KI abgemeldet ist, wird nicht gesendet: **Braucht dich** fordert dich auf, dich erneut anzumelden.

Wenn Signal, WhatsApp oder Telegram nicht mehr funktioniert, bis du den Dienst erneut verknüpfst, wird das nur einmal beim Ausfall gezählt, nicht bei jeder Synchronisierung. Die Karte unter **Verbindungen** fordert dich auf, den Dienst erneut zu verknüpfen.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei unter `connectors/`), sendet nur den Namen seines Dienstes und die Bezeichnung des Fehlers, z. B. `notes` und `notes_http: HTTP unauthorized`, damit wir dir beim Beheben helfen können. Sonst nichts aus dem Code. Auf der Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt und nicht erneut gesendet. Höchstens alle 10 Minuten wird ein Stapel gesendet. Wir speichern sie 30 Tage lang.

## Pausen

Wenn die Limits deines KI-Plans knapp werden, pausieren Hintergrundaufgaben, damit für deine eigenen Chats noch Kapazität bleibt (siehe [Dein KI-Modell](model.md)).

Wenn Fehlerberichte aktiviert sind, teilt uns deine Machine außerdem einmal täglich mit, wie oft das passiert ist: für jede Pause die Stunde, das betroffene Limit, die Dauer und die Anzahl der wartenden Jobs. Nichts darüber, um welche Jobs es ging.

## Deaktivieren

Deaktiviere unter **Einstellungen** in **Sicherheit** die Option **Fehlerberichte senden**. Es werden keine weiteren Daten erfasst oder gesendet, und bereits wartende Fehlerberichte werden gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt. Sie kann dir eine Lösung vorschlagen.

Siehe [Sicherheit und Datenschutz](security-and-privacy.md).
