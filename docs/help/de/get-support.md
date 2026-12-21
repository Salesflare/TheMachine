---
title: Support kontaktieren
area: troubleshooting
summary: Melde einen Fehler über dein Dashboard, schreib uns oder lass unser Team einen Tag lang auf deine Machine schauen.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 8cb27bcdaf480788
---
## Schreib uns

Schreib an support@themachine.computer. Eine Person antwortet dir.

## Fehler melden

Öffne **Hilfe** und dann **Fehler melden**. Bei einer Fehlermeldung gibt es auch eine Schaltfläche **Fehler melden**.

1. Beschreib, was schiefgelaufen ist.
2. Füge bei Bedarf einen Screenshot hinzu: Mach einen **Screenshot machen** vom Dashboard oder wähle **Bild anhängen**.
3. Lass **Supportbericht mitschicken** möglichst aktiviert. Dadurch werden Versionen, Prüfungen und aktuelle Fehler hinzugefügt, aber keine Nachrichten, Schlüssel oder Adressen. So kann unser Team 24 Stunden lang die Logs und Einstellungen deiner Machine lesen. Weitere Infos findest du unter [Supportzugriff](get-support.md#support-access). Wenn das Kästchen nicht markiert ist, werden nur dein Text und dein Screenshot gesendet.
4. Tippe auf **Senden**. Das Formular schließt sich sofort, und der Supportbericht wird automatisch nachgeschickt.

Wir kümmern uns darum. Eine selbst gehostete Machine kann einen Fehlerbericht senden, wenn sie mit dem Network verbunden ist. Andernfalls schreib uns.

Du kannst deiner Machine im Chat auch einfach sagen, dass etwas nicht stimmt. Sie öffnet dann **Fehler melden** für dich und trägt deine Worte sowie eine kurze Zusammenfassung ein. Es wird nichts gesendet, bis du auf **Senden** tippst.

Sobald wir einen von dir gemeldeten Fehler behoben haben und deine Machine das Update ausführt, sagen wir dir einmal Bescheid: mit einer kurzen Nachricht auf deinem Dashboard und einer kurzen E-Mail. Eine selbst gehostete Machine erfährt davon, sobald sie mit dem Network verbunden ist. In dem Fall kommt die E-Mail, sobald die Version mit der Fehlerbehebung verfügbar ist. Sie erklärt, wie du jetzt aktualisierst und ob deine Machine sich heute Nacht selbst aktualisiert. Die Nachricht auf dem Dashboard erscheint, sobald sie die Fehlerbehebung ausführt.

In der Nachricht fragen wir, ob jetzt wirklich alles funktioniert. Tippe auf **Funktioniert jetzt** oder auf **Noch nicht richtig**, um uns mitzuteilen, was noch nicht stimmt. Bei Bedarf kannst du ein Bild hinzufügen. Das wird als neuer Bericht an uns gesendet und mit dem ersten verknüpft. Mit **×** schließt du die Nachricht, ohne zu antworten.

Ist deine Machine offline oder hast du mehrere Berichte hintereinander gesendet? Dein Bericht geht nicht verloren. Deine Machine speichert ihn und sendet ihn später automatisch. Bis dahin wird er unter **Wartet auf den Versand** angezeigt.

## Supportzugriff

Unser Team kann sich deine Machine ansehen, aber nur, wenn du es erlaubst. Wenn du einen Fehler meldest und **Supportbericht mitschicken** aktiviert ist, wird der Zugriff eingeschaltet, sobald du auf **Senden** tippst. Auf deinem eigenen Computer muss deine Machine [mit deinem Konto gekoppelt sein](friends.md).

- Nur lesender Zugriff: Logs, Einstellungen, Versionen, wie jede Verbindung synchronisiert wird, und aktuelle Fehler. Diese Daten werden wie im Supportbericht bereinigt. Niemals deine Nachrichten, Schlüssel, Passwörter oder die Namen deiner Kontakte.
- Der Zugriff wird erst aktiviert, wenn dein Konto ihn bestätigt. Du kannst ihn auf deiner Machine jederzeit ausschalten. Nach 24 Stunden endet er automatisch. Solange er aktiv ist, wird er unter **Einstellungen**, **Sicherheit** angezeigt: Mit **Ausschalten** beendest du ihn sofort.
- Jeder Zugriff wird mit Zeitpunkt unter **Einstellungen**, **Aktivität** aufgeführt. Weitere Infos findest du unter [Aktivität](activity.md).

## Auf deinem eigenen Computer

Führe `assistant support-bundle` aus. Dadurch wird eine Datei mit Versionen, den Prüfungen aus `assistant doctor`, aktuellen Logs und deinen Einstellungen gespeichert, aber ohne Schlüssel, Tokens, Passwörter oder Adressen. Sieh sie dir an und sende sie dann an die Person, die dir hilft.

Bei einem Fehler in der Open-Source-App kannst du ein Issue auf [GitHub](https://github.com/Salesflare/TheMachine/issues) erstellen. Verwende dafür ausschließlich ausgedachte Daten.
