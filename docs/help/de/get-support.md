---
title: Support kontaktieren
area: troubleshooting
summary: Melde einen Fehler über dein Dashboard, schreib uns oder lass unser Team einen Tag lang auf deine Machine schauen.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 3ecee5046f94d791
---
## Schreib uns

Schreib eine E-Mail an support@themachine.computer. Eine Person antwortet dir.

## Fehler melden

Öffne **Hilfe** und dann **Fehler melden**. Auch bei einer Fehlermeldung gibt es die Schaltfläche **Fehler melden**.

1. Beschreibe, was schiefgelaufen ist.
2. Füge bei Bedarf einen Screenshot hinzu: Mach mit **Screenshot machen** einen Screenshot vom Dashboard oder nutze **Bild anhängen**.
3. Lass **Supportbericht mitschicken** aktiviert, wenn möglich. Der Bericht enthält Versionen, Prüfergebnisse und aktuelle Fehler, aber keine Nachrichten, Schlüssel oder Adressen. Außerdem kann unser Team 24 Stunden lang die Protokolle und Einstellungen deiner Machine ansehen. Mehr dazu unter [Supportzugriff](get-support.md#support-access). Wenn du das Häkchen entfernst, werden nur dein Text und dein Screenshot gesendet.
4. Tippe auf **Senden**. Das Formular wird sofort geschlossen und der Supportbericht wird automatisch nachgeschickt.

Wir kümmern uns darum. Eine selbst gehostete Machine kann einen Bericht senden, wenn sie mit dem Network verbunden ist. Andernfalls schreib uns.

Oder sag deiner Machine einfach im Chat, dass etwas nicht stimmt. Sie öffnet **Fehler melden** für dich und trägt deine Worte sowie eine kurze Zusammenfassung ein. Gesendet wird erst, wenn du auf **Senden** tippst.

Sobald wir einen von dir gemeldeten Fehler behoben haben und deine Machine das Update ausführt, informieren wir dich einmal: mit einer kurzen Meldung auf deinem Dashboard und einer kurzen E-Mail. Eine selbst gehostete Machine erfährt davon, sobald sie mit dem Network verbunden ist. Die E-Mail kommt, sobald die Version mit der Fehlerbehebung verfügbar ist. Darin steht, wie du sofort aktualisierst und ob deine Machine sich heute Nacht selbst aktualisiert. Die Meldung auf dem Dashboard erscheint, sobald sie das Update ausführt.

In der Meldung fragen wir, ob jetzt alles funktioniert. Tippe auf **Funktioniert jetzt** oder auf **Noch nicht richtig**, um zu beschreiben, was noch nicht stimmt. Bei Bedarf kannst du ein Bild hinzufügen. Das wird als neuer Bericht an uns gesendet und mit dem ersten verknüpft. Mit **×** schließt du die Meldung, ohne zu antworten.

Wenn du offline bist oder viele Berichte hintereinander sendest, geht dein Bericht nicht verloren. Deine Machine speichert ihn und sendet ihn später automatisch. Bis dahin wird er unter **Wartet auf den Versand** angezeigt.

## Supportzugriff

Unser Team kann sich deine Machine ansehen, aber nur, wenn du das erlaubst. Wenn du einen Fehler meldest und **Supportbericht mitschicken** aktiviert ist, wird der Zugriff eingeschaltet, sobald du auf **Senden** tippst. Auf deinem eigenen Computer muss deine Machine [mit deinem Konto gekoppelt](friends.md) sein.

- Nur lesend: Protokolle, Einstellungen, Versionen, der Synchronisierungsstatus jeder Verbindung und aktuelle Fehler, bereinigt wie im Supportbericht. Niemals deine Nachrichten, Schlüssel, Passwörter oder die Identität deiner Kontakte.
- Der Zugriff wird erst aktiviert, wenn dein Konto das bestätigt, und lässt sich auf deiner Machine sofort ausschalten. Nach 24 Stunden endet er automatisch. Während er aktiv ist, wird er unter **Einstellungen**, **Sicherheit** angezeigt. Mit **Ausschalten** beendest du ihn sofort.
- Jeder Zugriff wird mit Zeitangabe unter Einstellungen, **Aktivität**, aufgeführt. Mehr dazu unter [Aktivität](activity.md).

## Von deinem eigenen Computer

Führe `assistant support-bundle` aus. Dabei wird eine Datei mit Versionen, den Prüfergebnissen aus `assistant doctor`, aktuellen Protokollen und deinen Einstellungen gespeichert, aber ohne Schlüssel, Tokens, Passwörter oder Adressen. Sieh sie dir an und sende sie dann an die Person, die dir hilft.

Wenn du einen Fehler in der Open-Source-App melden möchtest, erstelle ein Issue auf [GitHub](https://github.com/Salesflare/TheMachine/issues) und verwende dafür nur erfundene Daten.
