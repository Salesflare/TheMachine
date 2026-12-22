---
title: Fehlerberichte
area: security
summary: Wenn etwas schiefläuft, meldet deine Machine dem Team von The Machine, was ausgefallen ist und wo im Code. Deine Nachrichten, Namen und Adressen werden nie übermittelt.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: e0deabf5ef852e6f
---
## Was übermittelt wird

Wenn etwas in The Machine schiefläuft, sendet deine Machine unserem Team eine kurze, anonyme Fehlermeldung. So können wir den Fehler beheben, bevor ihn jemand meldet. Die Funktion ist standardmäßig aktiviert und setzt [The Machine Network](/network) voraus.

## Welche Daten übermittelt werden

Nur diese Angaben, je nach Fehlerart:

- die Fehlerart, zum Beispiel `KeyError`, und bei einem Fehler im eigenen Dienst von The Machine der Schritt, bei dem er aufgetreten ist;
- bei einer Synchronisierung oder der App-Seite die Fehlermeldung, bereinigt um alle spezifischen Angaben: Zahlen, IDs, zitierter Text, E-Mail-Adressen, Links, Dateipfade, Schlüssel und alle Wörter, die Namen sein könnten. Bei einem Fehler im Dienst selbst wird keine Fehlermeldung übermittelt;
- die Stelle im eigenen Code von The Machine, an der der Fehler aufgetreten ist, niemals ein Ordner auf deinem Computer;
- die App-Version, wie oft der Fehler aufgetreten ist und wann zum ersten und letzten Mal.

Zum Beispiel: `IndexError.fault_event`, bei `machine/faults.py:fault_event:246`, Version `05b17ee6ac79`, 1 Mal.

## Welche Daten niemals übermittelt werden

Der Inhalt deiner Nachrichten, Aufgaben, Entwürfe oder Chats. Namen, E-Mail-Adressen, Telefonnummern, Links oder Passwörter. Um welches Konto oder welche Person es ging.

## Woher Fehler kommen

- Hintergrundprozesse: neue Nachrichten prüfen, Aufgaben vorbereiten, Chats, Verbindungen und Synchronisierungen;
- das Dashboard im Browser oder in der App, einschließlich angezeigter Fehler;
- fehlgeschlagene oder abgelaufene Anfragen des Dashboards: welche Anfrage es war, niemals deren Inhalt;
- fehlgeschlagene Aufträge von Coding-Agenten: nur das Tool und die Art des Fehlers, zum Beispiel abgemeldet oder Nutzungslimit erreicht, in unseren eigenen Worten;
- der kurze Test deiner KI, wenn er fehlschlägt: der Fehler der KI, bereinigt um alle spezifischen Angaben;
- das nächtliche Update auf deinem eigenen Computer, wenn es fehlschlägt oder nicht mehr aktuell ist: nur der betreffende Schritt oder Grund.

Eine Prüfung, die wegen des Nutzungslimits deines KI-Tarifs angehalten wurde, ist kein Fehler und wird nicht übermittelt. Sie wartet, bis das Limit zurückgesetzt wird. Auch eine Prüfung, die fehlschlägt, weil deine KI abgemeldet ist, zählt nicht dazu: **Braucht dich** fordert dich auf, dich wieder anzumelden. Dasselbe gilt, wenn dein Anbieter deinen eigenen API-Schlüssel ablehnt oder das Guthaben deines Kontos aufgebraucht ist: **Braucht dich** sagt dir, was du beheben musst.

Wenn Signal, WhatsApp oder Telegram pausiert, bis du den Dienst erneut verknüpfst, wird das einmal beim Pausieren gezählt, nicht bei jeder Synchronisierung. Die Karte des Dienstes unter „**Verbindungen**“ fordert dich auf, ihn erneut zu verknüpfen.

Ein Connector, den du selbst hinzugefügt hast (deine eigene Datei in `connectors/`), übermittelt nur den Namen des Dienstes und die Fehlerbezeichnung, zum Beispiel `notes` und `notes_http: HTTP unauthorized`, damit wir bei der Fehlerbehebung helfen können. Aus dem Code wird nichts Weiteres übermittelt. Auf der Verbindungskarte wird der vollständige Fehler angezeigt.

Wiederholungen desselben Fehlers werden gezählt, aber nicht erneut übermittelt. Es wird höchstens alle 10 Minuten ein Datenpaket gesendet. Wir speichern die Daten 30 Tage lang.

## Drosselung

Wenn die Limits deines KI-Tarifs knapp werden, warten Hintergrundprozesse, damit deine eigenen Chats genügend Spielraum haben (siehe [Dein KI-Modell](model.md)).

Wenn Fehlerberichte aktiviert sind, teilt uns deine Machine außerdem einmal täglich mit, wie oft das passiert ist: pro Pause die Stunde, das betreffende Limit, die Dauer und wie viele Aufträge gewartet haben. Nicht, worum es bei den Aufträgen ging.

## Funktion deaktivieren

Deaktiviere unter **Einstellungen** > **Sicherheit** die Option **Fehlerberichte senden**. Es werden keine weiteren Daten erfasst oder übermittelt, und wartende Daten werden gelöscht. Fehler werden weiterhin auf deiner Machine angezeigt, die dir möglicherweise eine Lösung vorschlägt.

Weitere Informationen findest du unter [Sicherheit und Datenschutz](security-and-privacy.md).
