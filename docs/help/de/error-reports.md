---
title: Fehlerberichte
area: security
summary: Wenn etwas schiefläuft, meldet deine Machine dem Team von The Machine, was passiert ist und wo im Code. Niemals deine Nachrichten, Namen oder Adressen.
covers: error-reports
code: error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 7a625ebd267ef0ac
---
## Was das ist

Wenn etwas in The Machine schiefläuft, sendet deine Machine unserem Team eine kurze, anonyme Meldung zum Fehler. So können wir ihn beheben, bevor ihn jemand meldet. Die Funktion ist standardmäßig aktiviert und benötigt [The Machine Network](/network).

## Was gesendet wird

Nur Folgendes, je nach Fehlerart:

- die Art des Fehlers, zum Beispiel `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine der Schritt, bei dem er auftrat;
- bei einer Synchronisierung oder einer Seite der App die Fehlermeldung, nachdem alles Spezifische entfernt wurde: Zahlen, IDs, zitierter Text, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die Namen sein könnten. Bei einem Fehler im Dienst selbst wird keine Meldung gesendet;
- wo im eigenen Code von The Machine der Fehler auftrat, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler auftrat und wann er zum ersten und letzten Mal auftrat.

Zum Beispiel: `IndexError.fault_event`, bei `machine/faults.py:fault_event:246`, Version `05b17ee6ac79`, 1 Mal.

## Was niemals gesendet wird

Was in deinen Nachrichten, Aufgaben, Entwürfen oder Chats steht. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher Fehler kommen

- Hintergrundprozesse: Prüfungen auf neue Nachrichten, das Vorbereiten von Aufgaben, Chats, Verbindungen und Synchronisierungen;
- das Dashboard in deinem Browser oder in der App, einschließlich der dort angezeigten Fehler;
- fehlgeschlagene oder abgelaufene Anfragen vom Dashboard: welche Anfrage es war, niemals was sie gesendet hat;
- fehlgeschlagene Jobs von Coding-Agenten: nur das Tool und die Art des Fehlers, etwa abgemeldet oder Nutzungslimit erreicht, in unseren eigenen Worten;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler der KI, nachdem alles Spezifische entfernt wurde;
- das nächtliche Update auf deinem eigenen Computer, wenn es fehlschlägt oder nicht mehr aktuell ist: nur der Schritt oder Grund.

Eine Prüfung, die am Nutzungslimit deines KI-Tarifs angehalten wurde, ist kein Fehler und wird nicht gesendet. Sie wartet, bis das Limit zurückgesetzt wird. Auch eine Prüfung, die fehlschlägt, weil du bei deiner KI abgemeldet bist, ist kein Fehler: **Braucht dich** fordert dich auf, dich wieder anzumelden. Ebenso wenig gilt das für einen Fehler, weil dein Anbieter deinen eigenen API-Schlüssel abgelehnt hat oder das Guthaben deines Kontos aufgebraucht ist: **Braucht dich** sagt dir, was du beheben musst.

Wenn Signal, WhatsApp oder Telegram die Verbindung unterbricht, bis du sie wieder verknüpfst, wird das einmal beim Abbruch gezählt, nicht bei jeder Synchronisierung. Die Karte der Verbindung unter **Verbindungen** fordert dich auf, sie wieder zu verknüpfen.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei in `connectors/`), sendet nur den Namen seines Dienstes und die Fehlerbezeichnung, zum Beispiel `notes` und `notes_http: HTTP unauthorized`, damit wir dir bei der Behebung helfen können. Nichts anderes aus seinem Code. Auf der Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt, aber nicht erneut gesendet. Höchstens alle 10 Minuten wird ein Paket gesendet. Wir speichern die Daten 30 Tage lang.

## Drosselung

Hintergrundprozesse werden angehalten, wenn die Limits deines KI-Tarifs knapp werden. So bleibt Kapazität für deine eigenen Chats (siehe [Dein KI-Modell](model.md)).

Wenn Fehlerberichte aktiviert sind, meldet deine Machine uns außerdem einmal am Tag, wie oft das passiert ist: pro Pause die Stunde, das Limit, die Dauer und wie viele Jobs gewartet haben. Es wird nichts darüber mitgeteilt, worum es bei den Jobs ging.

## Deaktivieren

Deaktiviere unter **Einstellungen** und **Sicherheit** die Option **Fehlerberichte senden**. Es werden keine weiteren Daten erfasst oder gesendet, und alles, was noch ausstand, wird gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt, die dir eine Lösung anbieten kann.

Weitere Informationen findest du unter [Sicherheit und Datenschutz](security-and-privacy.md).
