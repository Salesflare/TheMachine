---
title: Fehlerberichte
area: security
summary: Wenn etwas schiefläuft, meldet deine Machine dem Team von The Machine, was fehlgeschlagen ist und wo im Code. Nie deine Nachrichten, Namen oder Adressen.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 8b0d806689c08c28
---
## Was gesendet wird

Wenn auf deiner Machine etwas schiefläuft, sendet sie unserem Team eine kurze, anonyme Fehlermeldung. So können wir den Fehler beheben, bevor ihn jemand meldet. Die Funktion ist standardmäßig aktiviert und benötigt [The Machine Network](/network).

## Welche Daten gesendet werden

Nur diese, je nach Fehlerart:

- die Art des Fehlers, zum Beispiel `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine der Schritt, bei dem er aufgetreten ist;
- bei einer Synchronisierung oder einer Seite der App die Fehlermeldung, aus der alle konkreten Angaben entfernt wurden: Zahlen, IDs, zitierter Text, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die ein Name sein könnten. Bei einem Fehler im Dienst selbst wird gar keine Fehlermeldung gesendet;
- die Stelle im eigenen Code von The Machine, an der der Fehler aufgetreten ist, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler aufgetreten ist und wann er zum ersten und letzten Mal aufgetreten ist.

Zum Beispiel: `IndexError.fault_event`, bei `machine/faults.py:fault_event:246`, Version `05b17ee6ac79`, 1 Mal.

## Was niemals gesendet wird

Der Inhalt deiner Nachrichten, Aufgaben, Entwürfe oder Chats. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher Fehler kommen

- Hintergrundaufgaben: das Prüfen neuer Nachrichten, das Vorbereiten von Aufgaben, Chats, Verbindungen und Synchronisierungen;
- das Dashboard, im Browser oder in der App, einschließlich der dort angezeigten Fehler;
- fehlgeschlagene oder abgelaufene Anfragen des Dashboards: welche Anfrage es war, niemals, was sie gesendet hat;
- fehlgeschlagene Jobs von Coding-Agenten: nur das Tool und die Art des Fehlers, zum Beispiel abgemeldet oder Nutzungslimit, mit unseren eigenen Worten;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler deiner KI, aus dem alle konkreten Angaben entfernt wurden;
- das nächtliche Update auf deinem eigenen Computer, wenn es fehlschlägt oder nicht mehr aktuell ist: nur der Schritt oder der Grund.

Eine Prüfung, die wegen des Nutzungslimits deines KI-Tarifs angehalten wurde, ist kein Fehler und wird nicht gesendet. Sie wartet, bis das Limit zurückgesetzt wird. Dasselbe gilt, wenn eine Prüfung fehlschlägt, weil deine KI abgemeldet ist: **Braucht dich** fordert dich auf, dich erneut anzumelden. Auch Fehler, die auftreten, weil dein Anbieter deinen eigenen API-Schlüssel ablehnt oder das Guthaben deines Kontos aufgebraucht ist, werden nicht gesendet: **Braucht dich** sagt dir, was du ändern musst.

Wenn Signal, WhatsApp oder Telegram nicht mehr funktioniert, bis du den Dienst erneut verknüpfst, wird das einmal beim Ausfall gezählt, nicht bei jeder Synchronisierung. Die Karte des Dienstes unter **Verbindungen** fordert dich auf, ihn erneut zu verknüpfen.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei in `connectors/`), sendet nur den Namen des Dienstes und die Fehlerbezeichnung, zum Beispiel `notes` und `notes_http: HTTP unauthorized`, damit wir dir helfen können, den Fehler zu beheben. Nichts anderes aus dem Code. Auf der Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt, aber nicht erneut gesendet. Es wird höchstens alle 10 Minuten ein Datenpaket gesendet. Wir bewahren die Daten 30 Tage lang auf.

## Taktung

Hintergrundaufgaben werden angehalten, wenn die Limits deines KI-Tarifs knapp werden, damit genug Kapazität für deine Chats bleibt (siehe [Dein KI-Modell](model.md)).

Während Fehlermeldungen gesendet werden, teilt uns deine Machine außerdem einmal täglich mit, wie oft das vorkam. Für jede Pause werden die Stunde, das betroffene Limit, die Dauer und die Anzahl der wartenden Jobs erfasst. Nicht, worum es bei den Jobs ging.

## Funktion deaktivieren

Deaktiviere unter **Einstellungen**, **Sicherheit** die Option **The Machine verbessern helfen**. Dadurch werden auch keine [Erkenntnisse und Stimmen](share-learnings.md) oder Hilfe-Themen mehr erfasst. Nichts Weiteres wird gespeichert oder gesendet, und bereits wartende Daten werden gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt. Sie kann dir eine Lösung vorschlagen.

Weitere Informationen findest du unter [Sicherheit und Datenschutz](security-and-privacy.md).
