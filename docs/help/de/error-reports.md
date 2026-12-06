---
title: Fehlerberichte
area: security
summary: Wenn etwas schiefläuft, teilt deine Machine dem Team von The Machine mit, was fehlgeschlagen ist und wo im Code. Niemals deine Nachrichten, Namen oder Adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: cb79f8a995350fdb
---
## Was das ist

Wenn in The Machine etwas schiefläuft, sendet deine Machine unserem Team eine kurze, anonyme Fehlermeldung. So können wir den Fehler beheben, bevor ihn jemand meldet. Die Funktion ist standardmäßig aktiviert und benötigt [The Machine Network](/network).

## Welche Daten gesendet werden

Nur diese Daten, je nach Fehlerart:

- die Fehlerart, zum Beispiel `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine der Schritt, bei dem der Fehler aufgetreten ist;
- bei einer Synchronisierung oder auf einer App-Seite die Fehlermeldung, nachdem alle spezifischen Angaben entfernt wurden: Zahlen, IDs, zitierter Text, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die Namen sein könnten. Bei einem Fehler im Dienst selbst wird keine Meldung gesendet;
- die Stelle im eigenen Code von The Machine, an der der Fehler aufgetreten ist, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler aufgetreten ist und wann er zum ersten und letzten Mal aufgetreten ist.

Zum Beispiel: `IndexError.fault_event`, at `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 time.

## Welche Daten niemals gesendet werden

Der Inhalt deiner Nachrichten, Aufgaben, Entwürfe oder Chats. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher Fehler stammen

- Hintergrundaufgaben: neue Nachrichten abrufen, Aufgaben vorbereiten, Chats, Verbindungen und Synchronisierungen;
- das Dashboard in deinem Browser oder in der App, einschließlich der dort angezeigten Fehler;
- fehlgeschlagene oder abgelaufene Anfragen des Dashboards: welche Anfrage es war, niemals, was sie gesendet hat;
- fehlgeschlagene Jobs des Coding-Agenten: nur das Tool und die Fehlerart, zum Beispiel abgemeldet oder Nutzungslimit erreicht, in unseren eigenen Worten;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler der KI, nachdem alle spezifischen Angaben entfernt wurden.

Ein Check, der wegen des Nutzungslimits deines KI-Tarifs angehalten wurde, ist kein Fehler und wird nicht gesendet. Er wartet, bis das Limit zurückgesetzt wird. Auch ein Check, der fehlschlägt, weil deine KI abgemeldet ist, zählt nicht als Fehler. **Braucht dich** fordert dich auf, dich wieder anzumelden.

Wenn Signal, WhatsApp oder Telegram angehalten wird, bis du es erneut verknüpfst, wird das einmal beim Anhalten erfasst, nicht bei jeder Synchronisierung. Die zugehörige Karte unter **Verbindungen** fordert dich auf, es erneut zu verknüpfen.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei in `connectors/`), sendet nur den Namen des Dienstes und die Bezeichnung des Fehlers, zum Beispiel `notes` und `notes_http: HTTP unauthorized`, damit wir dir helfen können, den Fehler zu beheben. Aus seinem Code wird nichts anderes gesendet. Auf seiner Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt, aber nicht erneut gesendet. Es wird höchstens alle 10 Minuten ein Paket gesendet. Wir speichern die Daten 30 Tage lang.

## Drosselung

Hintergrundaufgaben werden angehalten, wenn die Limits deines KI-Tarifs knapp werden. So bleibt Kapazität für deine eigenen Chats (siehe [Dein KI-Modell](model.md)).

Wenn Fehlerberichte aktiviert sind, teilt uns deine Machine außerdem einmal täglich mit, wie oft das passiert ist: für jede Pause die Stunde, welches Limit erreicht wurde, wie lange sie dauerte und wie viele Jobs gewartet haben. Es wird nichts darüber mitgeteilt, worum es bei den Jobs ging.

## Deaktivieren

Deaktiviere unter **Einstellungen** unter **Sicherheit** die Option **Fehlerberichte senden**. Danach werden keine weiteren Daten erfasst oder gesendet, und bereits wartende Daten werden gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt. Sie kann dir auch eine Lösung anbieten.

Weitere Informationen findest du unter [Sicherheit und Datenschutz](security-and-privacy.md).
