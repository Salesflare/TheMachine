---
title: Support kontaktieren
area: troubleshooting
summary: Melde einen Fehler über dein Dashboard, schreib uns oder lass unser Team einen Tag lang auf deine Machine schauen.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: f1bd4eb2de1b8794
---
## Schreib uns

Schreib an support@themachine.computer. Dir antwortet ein Mensch.

Bei einer gehosteten Machine findest du in der Fußzeile des Dashboards „Etwas stimmt nicht?“. Damit öffnest du das Formular **Ein Problem melden** für dein Konto.

## Fehler melden

Öffne **Hilfe** und dann **Fehler melden**. Auch in einer Fehlermeldung gibt es die Schaltfläche **Fehler melden**.

1. Beschreib, was schiefgelaufen ist.
2. Füge einen Screenshot hinzu, wenn es hilft: **Screenshot machen** erstellt einen Screenshot des Dashboards. Oder wähle **Bild anhängen**.
3. Lass **Supportbericht mitschicken** eingeschaltet, wenn du kannst. Der Bericht enthält Versionen, Prüfungen und aktuelle Fehler, aber keine Nachrichten, Schlüssel oder Adressen. Außerdem kann unser Team 24 Stunden lang die Protokolle und Einstellungen deiner Machine einsehen. Weitere Infos findest du unter [Supportzugriff](get-support.md#support-access). Wenn das Kästchen nicht angekreuzt ist, werden nur dein Text und dein Screenshot übermittelt.
4. Tippe auf **Senden**. Das Formular schließt sich sofort, und der Supportbericht wird automatisch nachgesendet.

Wir kümmern uns dann darum. Eine selbst gehostete Machine kann einen Bericht senden, wenn sie im Network ist. Andernfalls schreib uns.

Du kannst deiner Machine auch einfach im Chat sagen, dass etwas nicht stimmt. Sie öffnet dann **Fehler melden** für dich und trägt deine Worte sowie eine kurze Zusammenfassung ein. Es wird nichts gesendet, bis du auf **Senden** tippst.

Sobald wir einen von dir gemeldeten Fehler behoben haben und deine Machine das Update ausführt, informieren wir dich einmal: mit einem kurzen Hinweis auf deinem Dashboard und einer kurzen E-Mail. Von der Behebung erfährt eine selbst gehostete Machine, sobald sie im Network ist. Die E-Mail kommt dann, sobald die Version mit der Fehlerbehebung verfügbar ist. Darin steht, wie du jetzt aktualisieren kannst und ob deine Machine sich heute Nacht selbst aktualisiert. Der Hinweis auf dem Dashboard erscheint, sobald sie die Fehlerbehebung ausführt.

Im Hinweis steht die Frage, ob jetzt alles funktioniert. Tippe auf **Funktioniert jetzt** oder auf **Noch nicht richtig**, um zu beschreiben, was noch nicht stimmt. Bei Bedarf kannst du auch ein Bild anhängen. Deine Rückmeldung wird als neuer, mit dem ursprünglichen verknüpfter Bericht an uns gesendet. Mit **×** schließt du den Hinweis, ohne zu antworten.

Ist deine Machine offline oder hast du viele Berichte hintereinander gesendet? Dein Bericht geht nicht verloren. Deine Machine speichert ihn und sendet ihn später automatisch. Bis dahin wird er unter **Wartet auf den Versand** angezeigt.

## Supportzugriff

Unser Team kann sich deine Machine für dich ansehen, aber nur, wenn du das erlaubst. Wenn du einen Fehler meldest und **Supportbericht mitschicken** eingeschaltet ist, wird der Zugriff aktiviert, sobald du auf **Senden** tippst. Auf deinem eigenen Computer muss deine Machine [mit deinem Konto gekoppelt sein](friends.md).

- Nur lesender Zugriff: Protokolle, Einstellungen, Versionen, Informationen dazu, wie die einzelnen Verbindungen synchronisiert werden, und aktuelle Fehler. Diese Daten werden wie der Supportbericht bereinigt. Deine Nachrichten, Schlüssel, Passwörter und Kontaktpersonen bleiben immer privat.
- Der Zugriff wird erst aktiviert, wenn dein Konto ihn bestätigt. Auf deiner Machine kannst du ihn sofort beenden. Nach 24 Stunden endet er automatisch. Solange er aktiv ist, wird er unter **Einstellungen** und **Sicherheit** angezeigt. Mit **Ausschalten** beendest du ihn sofort.
- Jeder Zugriff wird mit Zeitpunkt unter **Einstellungen** und **Aktivität** aufgeführt. Weitere Infos findest du unter [Aktivität](activity.md).

## Auf deinem eigenen Computer

Führe `assistant support-bundle` aus. Der Befehl speichert eine Datei mit Versionen, den Prüfungen aus `assistant doctor`, aktuellen Protokollen und deinen Einstellungen, aber ohne Schlüssel, Tokens, Passwörter oder Adressen. Sieh dir die Datei an und sende sie dann an die Person, die dir hilft.

Wenn du einen Fehler in der Open-Source-App gefunden hast, melde ihn auf [GitHub](https://github.com/Salesflare/TheMachine/issues). Verwende dabei nur ausgedachte Daten.
