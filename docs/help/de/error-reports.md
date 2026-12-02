---
title: Fehlerberichte
area: security
summary: Wenn etwas nicht funktioniert, meldet deine Machine dem Team von The Machine, was schiefgelaufen ist und an welcher Stelle im Code. Niemals deine Nachrichten, Namen oder Adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 43c733744b51931a
---
## Was passiert

Wenn etwas in The Machine nicht funktioniert, sendet deine Machine unserem Team eine kurze, anonyme Fehlermeldung. So können wir den Fehler beheben, bevor ihn jemand meldet. Die Funktion ist standardmäßig aktiviert und benötigt [The Machine Network](/network).

## Was gesendet wird

Nur Folgendes, je nach Fehlerart:

- die Fehlerart, zum Beispiel `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine der Schritt, bei dem der Fehler auftrat;
- bei einer Synchronisierung oder einer Seite der App die Fehlermeldung, nachdem alle spezifischen Angaben entfernt wurden: Zahlen, IDs, zitierter Text, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die Namen sein könnten. Bei einem Fehler im Dienst selbst wird keine Fehlermeldung gesendet;
- die Stelle im eigenen Code von The Machine, an der der Fehler auftrat, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler auftrat sowie wann er zum ersten und letzten Mal auftrat.

Zum Beispiel: `IndexError.fault_event`, bei `machine/faults.py:fault_event:246`, Version `05b17ee6ac79`, 1 Mal.

## Was niemals gesendet wird

Der Inhalt deiner Nachrichten, Aufgaben, Entwürfe oder Chats. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher die Fehler kommen

- Hintergrundprozesse: neue Nachrichten prüfen, Aufgaben vorbereiten, Chats, Verbindungen und Synchronisierungen;
- das Dashboard in deinem Browser oder in der App, einschließlich der dort angezeigten Fehler;
- fehlgeschlagene oder abgelaufene Anfragen vom Dashboard: welche Anfrage es war, niemals, was sie gesendet hat;
- fehlgeschlagene Aufträge des Coding-Agenten: nur das Tool und die Fehlerart;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler der KI, nachdem alle spezifischen Angaben entfernt wurden.

Eine Prüfung, die wegen des Nutzungslimits deines KI-Tarifs angehalten wurde, ist kein Fehler und wird nicht gesendet. Sie wartet, bis das Limit zurückgesetzt wird. Auch ein Fehler, weil deine KI abgemeldet ist, wird nicht gesendet: **Braucht dich** fordert dich auf, dich wieder anzumelden.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei in `connectors/`), sendet nur den Namen seines Dienstes und die Fehlerbezeichnung, zum Beispiel `notes` und `notes_http: HTTP unauthorized`, damit wir bei der Behebung helfen können. Sonst nichts aus dem Code. Auf der Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt, aber nicht erneut gesendet. Es wird höchstens alle 10 Minuten ein Paket gesendet. Wir bewahren die Daten 30 Tage lang auf.

## Drosselung

Hintergrundprozesse werden angehalten, wenn die Limits deines KI-Tarifs knapp werden. So bleibt Kapazität für deine eigenen Chats (siehe [Dein KI-Modell](model.md)).

Wenn Fehlerberichte aktiviert sind, teilt deine Machine uns außerdem einmal täglich mit, wie oft das passiert ist: pro Unterbrechung die Stunde, das betroffene Limit, die Dauer und die Anzahl der wartenden Aufträge. Nicht, worum es bei den Aufträgen ging.

## Ausschalten

Deaktiviere unter **Einstellungen** > **Sicherheit** die Option **Fehlerberichte senden**. Es werden keine weiteren Daten erfasst oder gesendet, und wartende Daten werden gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt. Sie kann dir eine Lösung vorschlagen.

Weitere Informationen findest du unter [Sicherheit und Datenschutz](security-and-privacy.md).
