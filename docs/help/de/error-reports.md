---
title: Fehlerberichte
area: security
summary: Wenn etwas nicht funktioniert, teilt deine Machine dem Team von The Machine mit, was fehlgeschlagen ist und wo im Code. Niemals deine Nachrichten, Namen oder Adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 14aa05877f25473b
---
## Was das ist

Wenn etwas in The Machine nicht funktioniert, sendet deine Machine unserem Team eine kurze, anonyme Fehlernotiz. So können wir den Fehler beheben, bevor ihn jemand meldet. Die Funktion ist standardmäßig aktiviert und benötigt [The Machine Network](/network).

## Was gesendet wird

Nur diese Angaben, je nach Fehlerart:

- die Fehlerart, etwa `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine der Schritt, bei dem er auftrat;
- bei einer Synchronisierung oder einer Seite der App die Fehlermeldung, bereinigt um konkrete Angaben: Zahlen, IDs, zitierte Texte, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die Namen sein könnten. Bei einem Fehler im Dienst selbst wird keine Fehlermeldung gesendet;
- die Stelle im eigenen Code von The Machine, an der der Fehler auftrat, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler auftrat und wann er zum ersten und letzten Mal auftrat.

Zum Beispiel: `IndexError.fault_event`, bei `machine/faults.py:fault_event:246`, Version `05b17ee6ac79`, 1-mal.

## Was niemals gesendet wird

Der Inhalt deiner Nachrichten, Aufgaben, Entwürfe oder Chats. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher Fehler kommen

- Hintergrundaufgaben: neue Nachrichten prüfen, Aufgaben vorbereiten, Chats, Verbindungen und Synchronisierungen;
- das Dashboard in deinem Browser oder in der App, einschließlich der dort angezeigten Fehler;
- fehlgeschlagene oder abgelaufene Anfragen des Dashboards: welche Anfrage es war, niemals was sie gesendet hat;
- fehlgeschlagene Jobs des Coding-Agenten: nur das Tool und die Fehlerart;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler der KI, bereinigt um konkrete Angaben.

Eine Prüfung, die wegen des Nutzungslimits deines KI-Plans angehalten wurde, ist kein Fehler und wird nicht gesendet. Sie wartet, bis das Limit zurückgesetzt wird. Dasselbe gilt, wenn ein Fehler auftritt, weil du von deiner KI abgemeldet bist: **Braucht dich** fordert dich auf, dich erneut anzumelden.

Wenn Signal, WhatsApp oder Telegram angehalten wird, bis du die Verbindung wiederherstellst, wird das beim Anhalten einmal gezählt, nicht bei jeder Synchronisierung. Auf der Karte unter **Verbindungen** wirst du aufgefordert, die Verbindung wiederherzustellen.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei in `connectors/`), sendet nur den Namen seines Dienstes und die Bezeichnung des Fehlers, etwa `notes` und `notes_http: HTTP unauthorized`, damit wir bei der Fehlerbehebung helfen können. Aus seinem Code wird nichts anderes gesendet. Auf der Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt, aber nicht noch einmal gesendet. Es wird höchstens alle 10 Minuten ein Paket gesendet. Wir speichern die Daten 30 Tage lang.

## Drosselung

Hintergrundaufgaben werden pausiert, wenn sich die Limits deines KI-Plans dem Ende nähern. So bleibt Kapazität für deine eigenen Chats (siehe [Dein KI-Modell](model.md)).

Wenn Fehlerberichte aktiviert sind, teilt deine Machine uns außerdem einmal täglich mit, wie oft das passiert ist: für jede Pause die Stunde, das betroffene Limit, die Dauer und die Anzahl der wartenden Jobs. Es wird nichts darüber mitgeteilt, worum es bei den Jobs ging.

## Deaktivieren

Deaktiviere unter **Einstellungen** > **Sicherheit** die Option **Fehlerberichte senden**. Danach werden keine weiteren Daten aufgezeichnet oder gesendet, und wartende Daten werden gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt, wo dir möglicherweise eine Lösung angeboten wird.

Weitere Informationen findest du unter [Sicherheit und Datenschutz](security-and-privacy.md).
