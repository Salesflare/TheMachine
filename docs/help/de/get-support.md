---
title: Support kontaktieren
area: troubleshooting
summary: Melde einen Fehler über dein Dashboard, schreib uns oder lass unser Team einen Tag lang auf deine Machine schauen.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: 7b7407ccd97daf31
---
## Schreib uns

Schreib an support@themachine.computer. Dir antwortet ein Mensch.

Bei einer gehosteten Machine findest du unten im Dashboard „Stimmt etwas nicht?“. Darüber öffnest du das Formular „**Ein Problem melden**“ für dein Konto.

## Einen Fehler melden

Öffne **Hilfe** und dann **Fehler melden**. Auch eine Fehlermeldung enthält die Schaltfläche **Fehler melden**.

1. Beschreib, was schiefgelaufen ist.
2. Füge bei Bedarf einen Screenshot hinzu: Mach einen **Screenshot machen** des Dashboards oder **Bild anhängen**.
3. Lass **Supportbericht mitschicken** aktiviert, wenn möglich. So werden Versionen, Prüfergebnisse und aktuelle Fehler hinzugefügt, aber keine Nachrichten, Schlüssel oder Adressen. Außerdem kann unser Team 24 Stunden lang die Protokolle und Einstellungen deiner Machine einsehen. Mehr dazu unter [Supportzugriff](get-support.md#support-access). Wenn du das Häkchen entfernst, werden nur deine Angaben und dein Screenshot gesendet.
4. Tippe auf **Senden**. Das Formular wird sofort geschlossen und der Supportbericht anschließend automatisch gesendet.

Wir kümmern uns dann darum. Eine selbst gehostete Machine kann einen Fehlerbericht senden, sobald sie im Network ist. Andernfalls schreib uns.

Du kannst deiner Machine auch einfach im Chat sagen, dass etwas nicht stimmt. Sie öffnet dann **Fehler melden** für dich und trägt deine Worte sowie eine kurze Zusammenfassung ein. Es wird nichts gesendet, bis du auf **Senden** tippst.

Sobald wir einen gemeldeten Fehler behoben haben und deine Machine die Korrektur ausführt, informieren wir dich einmal: mit einer kurzen Meldung auf deinem Dashboard und einer kurzen E-Mail. Eine selbst gehostete Machine erfährt davon, sobald sie im Network ist.

In der Meldung fragen wir, ob jetzt wirklich alles funktioniert. Tippe auf **Funktioniert jetzt** oder auf **Noch nicht richtig**, um uns mitzuteilen, was noch nicht stimmt. Bei Bedarf kannst du ein Bild hinzufügen. Deine Rückmeldung wird als neuer, mit dem ursprünglichen verknüpfter Bericht an uns gesendet. Mit **×** schließt du die Meldung, ohne zu antworten.

Wenn deine Machine offline ist oder du mehrere Berichte kurz hintereinander sendest, geht nichts verloren. Deine Machine speichert den Bericht und sendet ihn später automatisch. Bis dahin wird er unter **Wartet auf den Versand** angezeigt.

## Supportzugriff

Unser Team kann sich deine Machine für dich ansehen, aber nur, wenn du den Zugriff erlaubst. Wenn du einen Fehler meldest und **Supportbericht mitschicken** aktiviert ist, wird der Zugriff eingeschaltet, sobald du auf **Senden** tippst. Auf deinem eigenen Rechner muss deine Machine dafür [mit deinem Konto verknüpft sein](friends.md).

- Nur Lesezugriff: Protokolle, Einstellungen, Versionen, Synchronisierung jeder Verbindung und aktuelle Fehler, bereinigt wie im Supportbericht. Niemals deine Nachrichten, Schlüssel, Passwörter oder die Namen deiner Kontakte.
- Der Zugriff wird erst aktiviert, wenn dein Konto ihn bestätigt, und auf deiner Machine sofort wieder ausgeschaltet. Nach 24 Stunden endet er automatisch. Solange er aktiv ist, siehst du ihn unter **Einstellungen** und **Sicherheit**. Mit **Ausschalten** beendest du ihn sofort.
- Jeder Zugriff wird mit Zeitpunkt unter **Einstellungen** und **Aktivität** aufgeführt. Mehr dazu unter [Aktivität](activity.md).

## Auf deinem eigenen Rechner

Führe `assistant support-bundle` aus. Dadurch wird eine Datei mit Versionen, den Prüfungen aus `assistant doctor`, aktuellen Protokollen und deinen Einstellungen erstellt, jedoch ohne Schlüssel, Tokens, Passwörter oder Adressen. Sieh sie dir an und sende sie dann an die Person, die dir hilft.

Wenn du einen Fehler in der Open-Source-App melden möchtest, erstelle ein Issue auf [GitHub](https://github.com/Salesflare/TheMachine/issues). Verwende dabei ausschließlich erfundene Daten.
