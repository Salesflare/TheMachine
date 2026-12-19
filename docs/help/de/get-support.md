---
title: Support kontaktieren
area: troubleshooting
summary: Melde einen Fehler über dein Dashboard, schreib uns oder lass unser Team einen Tag lang auf deine Machine schauen.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
order: 9
translated: a044791932ae3291
---
## Schreib uns

Schreib an support@themachine.computer. Eine echte Person antwortet.

## Fehler melden

Öffne **Hilfe** und dann **Fehler melden**. Auch bei einer Fehlermeldung gibt es die Schaltfläche **Fehler melden**.

1. Beschreibe, was schiefgelaufen ist.
2. Füge bei Bedarf einen Screenshot hinzu: Mach einen **Screenshot machen** vom Dashboard oder wähle **Bild anhängen**.
3. Lass **Supportbericht mitschicken** eingeschaltet, wenn du kannst. So werden Versionen, Prüfungen und aktuelle Fehler hinzugefügt, aber keine Nachrichten, Schlüssel oder Adressen. Außerdem kann unser Team 24 Stunden lang die Logs und Einstellungen deiner Machine lesen. Mehr dazu unter [Supportzugriff](get-support.md#support-access). Wenn die Option nicht aktiviert ist, werden nur deine Beschreibung und der Screenshot gesendet.
4. Tippe auf **Senden**. Das Formular wird sofort geschlossen und der Supportbericht anschließend automatisch gesendet.

Danach kümmern wir uns darum. Eine selbst gehostete Machine kann einen Fehlerbericht senden, wenn sie mit dem Network verbunden ist. Andernfalls schreib uns.

Du kannst deiner Machine auch einfach im Chat sagen, dass etwas nicht stimmt. Sie öffnet dann **Fehler melden** für dich und trägt deine Beschreibung sowie eine kurze Zusammenfassung ein. Gesendet wird erst, wenn du auf **Senden** tippst.

Sobald wir einen von dir gemeldeten Fehler behoben haben und deine Machine die Fehlerbehebung ausführt, benachrichtigen wir dich einmal: mit einer kurzen Zeile auf deinem Dashboard und einer kurzen E-Mail. Eine selbst gehostete Machine erfährt davon, sobald sie mit dem Network verbunden ist. Die E-Mail kommt, sobald die Version mit der Fehlerbehebung verfügbar ist. Sie erklärt, wie du jetzt aktualisieren kannst und ob deine Machine sich heute Nacht selbst aktualisiert. Die Zeile auf dem Dashboard erscheint, sobald deine Machine die Fehlerbehebung ausführt.

In der Zeile wirst du gefragt, ob jetzt alles funktioniert. Tippe auf **Funktioniert jetzt** oder auf **Noch nicht richtig**, um uns mitzuteilen, was noch nicht stimmt. Bei Bedarf kannst du ein Bild hinzufügen. Daraus wird ein neuer Bericht, der mit dem ersten verknüpft ist. Mit **×** schließt du die Zeile, ohne zu antworten.

Keine Verbindung oder mehrere Berichte hintereinander gesendet? Dein Bericht geht nicht verloren. Deine Machine bewahrt ihn auf und sendet ihn später automatisch. Bis dahin wird er unter **Wartet auf den Versand** angezeigt.

## Supportzugriff

Unser Team kann sich deine Machine ansehen, aber nur, wenn du das erlaubst. Wenn du einen Fehler meldest und **Supportbericht mitschicken** eingeschaltet ist, wird der Zugriff aktiviert, sobald du auf **Senden** tippst. Auf deinem eigenen Computer muss deine Machine [mit deinem Konto gekoppelt sein](friends.md).

- Nur Lesezugriff: Logs, Einstellungen, Versionen, die Synchronisierung der einzelnen Verbindungen und aktuelle Fehler. Die Daten werden wie im Supportbericht bereinigt. Niemals deine Nachrichten, Schlüssel, Passwörter oder die Identität deiner Kontakte.
- Der Zugriff wird erst aktiviert, wenn dein Konto ihn bestätigt. Auf deiner Machine kannst du ihn sofort ausschalten. Nach 24 Stunden endet er automatisch. Solange er aktiv ist, wird er unter **Einstellungen** und **Sicherheit** angezeigt. Mit **Ausschalten** beendest du ihn sofort.
- Jeder Zugriff wird unter **Einstellungen** und **Aktivität** mit Zeitpunkt aufgeführt. Mehr dazu unter [Aktivität](activity.md).

## Auf deinem eigenen Computer

Führe `assistant support-bundle` aus. Dabei wird eine Datei mit Versionen, den Prüfungen aus `assistant doctor`, aktuellen Logs und deinen Einstellungen gespeichert, jedoch ohne Schlüssel, Tokens, Passwörter oder Adressen. Sieh sie durch und sende sie anschließend an die Person, die dir hilft.

Bei einem Fehler in der Open-Source-App kannst du ein Issue auf [GitHub](https://github.com/Salesflare/TheMachine/issues) erstellen. Verwende darin nur erfundene Daten.
