---
title: Support kontaktieren
area: troubleshooting
summary: Melde einen Fehler über dein Dashboard, schreib uns oder lass unser Team einen Tag lang auf deine Machine schauen.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 06b58e830789e37b
---
## Schreib uns

Schreib an support@themachine.computer. Eine Person antwortet.

## Fehler melden

Öffne **Hilfe** und dann **Fehler melden**. Auch in einer Fehlermeldung gibt es die Schaltfläche **Fehler melden**.

1. Beschreib, was schiefgelaufen ist.
2. Füge bei Bedarf einen Screenshot hinzu: Tippe auf **Screenshot machen**, um einen Screenshot vom Dashboard zu machen, oder auf **Bild anhängen**.
3. Lass **Supportbericht mitschicken** aktiviert, wenn du kannst. Damit werden Versionen, Prüfergebnisse und aktuelle Fehler übermittelt, aber keine Nachrichten, Schlüssel oder Adressen. Außerdem kann unser Team 24 Stunden lang die Protokolle und Einstellungen deiner Machine einsehen. Mehr dazu unter [Supportzugriff](get-support.md#support-access).
4. Tippe auf **Senden**. Das Formular wird sofort geschlossen und der Supportbericht automatisch nachgesendet.

Wir kümmern uns dann darum. Eine selbst gehostete Machine kann einen Bericht senden, wenn sie mit dem Network verbunden ist. Andernfalls weist das Formular darauf hin und **E-Mail schreiben** öffnet eine E-Mail an uns mit deiner Beschreibung.

Du kannst deiner Machine auch einfach im Chat sagen, dass etwas nicht stimmt. Sie öffnet dann **Fehler melden** für dich und trägt deine Worte sowie eine kurze Zusammenfassung ein. Es wird nichts gesendet, bis du auf **Senden** tippst.

Sobald wir einen von dir gemeldeten Fehler behoben haben und deine Machine das Update ausführt, informieren wir dich einmal: mit einem kurzen Hinweis auf deinem Dashboard und einer kurzen E-Mail. Eine selbst gehostete Machine erfährt davon, sobald sie mit dem Network verbunden ist. Die E-Mail kommt, sobald die Version mit der Fehlerbehebung verfügbar ist. Sie erklärt, wie du jetzt aktualisierst und ob deine Machine sich heute Nacht selbst aktualisiert. Der Hinweis auf dem Dashboard erscheint, sobald sie die Fehlerbehebung ausführt.

Im Hinweis fragen wir, ob jetzt alles funktioniert. Tippe auf **Funktioniert jetzt** oder auf **Noch nicht richtig**, um uns mitzuteilen, was noch nicht stimmt. Bei Bedarf kannst du ein Bild hinzufügen. Deine Rückmeldung wird als neuer Bericht an uns gesendet und mit dem ersten verknüpft. Mit **×** schließt du den Hinweis, ohne zu antworten.

Wenn du offline bist oder mehrere Berichte hintereinander gesendet hast, geht dein Bericht nicht verloren. Deine Machine behält ihn und sendet ihn später automatisch. Bis dahin wird er unter **Wartet auf den Versand** angezeigt.

## Supportzugriff

Unser Team kann sich deine Machine für dich ansehen, aber nur, wenn du das erlaubst. Wenn du einen Fehler meldest und **Supportbericht mitschicken** aktiviert ist, wird der Zugriff eingeschaltet, sobald du auf **Senden** tippst. Auf deinem eigenen Computer muss deine Machine [mit deinem Konto gekoppelt sein](friends.md).

- Nur lesender Zugriff: Protokolle, Einstellungen, Versionen, Informationen zur Synchronisierung jeder Verbindung und aktuelle Fehler. Diese Daten werden wie im Supportbericht bereinigt. Deine Nachrichten, Schlüssel, Passwörter und die Identität deiner Kontakte bleiben immer privat.
- Der Zugriff wird erst aktiviert, wenn dein Konto ihn bestätigt, und auf deiner Machine sofort wieder ausgeschaltet. Nach 24 Stunden endet er automatisch. Solange er aktiv ist, wird er unter **Einstellungen** und **Sicherheit** angezeigt. Tippe auf **Ausschalten**, um ihn sofort zu beenden.
- Jeder Zugriff wird in **Aktivität** mit dem Zeitpunkt aufgeführt. Mehr dazu unter [Aktivität](activity.md).

## Auf deinem eigenen Computer

Führe `assistant support-bundle` aus. Der Befehl speichert eine Datei mit Versionen, den Prüfergebnissen aus `assistant doctor`, aktuellen Protokollen und deinen Einstellungen. Schlüssel, Tokens, Passwörter und Adressen sind nicht enthalten. Sieh dir die Datei an und sende sie dann an die Person, die dir hilft.

Bei einem Fehler in der Open-Source-App kannst du auf [GitHub](https://github.com/Salesflare/TheMachine/issues) ein Issue eröffnen. Verwende darin ausschließlich erfundene Daten.
