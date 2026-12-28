---
title: Aktivität
area: settings
summary: Eine chronologische Liste aller Aktionen von The Machine für dich: Nachrichten, Dokumente, Fleet-Antworten, Erkenntnisse, Verbindungen und mehr.
covers: settings:activity
code: machine/runs/activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 9047874a3edebf75
---
## Was angezeigt wird

Öffne **Einstellungen** und dann **Aktivität**. Jede Zeile zeigt eine Aktion von The Machine, nach Tagen gruppiert und neueste zuerst:

- was sie getan hat und wie es ausgegangen ist: gesendet, abgelehnt, fehlgeschlagen oder rückgängig gemacht; bei einer [später gesendeten Nachricht](send-later.md) auch, wann sie geplant, geändert oder abgebrochen wurde
- wann es passiert ist, welches Konto oder welche App sie verwendet hat und [was es ermöglicht hat](activity.md#what-allowed-it)
- einen Link zur zugehörigen Aufgabe, falls vorhanden
- bei einer verbundenen KI wie ChatGPT oder Claude: ihren Namen mit **(verbundene KI)**, damit du sie von The Machine selbst unterscheiden kannst

Aufgeführt sind Nachrichten und Antworten, Änderungen an Dokumenten und Kalendern, Schritte im Web, zusammengeführte Fixes, Coding-Agenten, Fragen und Antworten in Fleet, Erkenntnisse, die ans Team von The Machine gesendet wurden, Skills, Graph-Importe, Fakten, die du deinen Chat bitten kannst zu vergessen (mit **Rückgängig**), hinzugefügte oder entfernte Verbindungen sowie jeder Zugriff unseres Teams unter [Supportzugriff](get-support.md#support-access), auch abgelehnte Zugriffe.

## Was es ermöglicht hat

Bei jeder Nachricht, Dokument- oder Kalenderänderung, jedem Schritt im Web und jedem zusammengeführten Fix steht, was die Aktion in dem Moment ermöglicht hat:

- **In der Aufgabe freigegeben** oder **In Telegram freigegeben**: Du hast auf **Senden**, **Bestätigen** oder **Zusammenführen** getippt
- **Per Sprache freigegeben**: Du hast in Talk Ja gesagt
- Bei einer [verbundenen KI](ai-connections.md#send-when-i-say-so) nennt Aktivität die KI, die den Versand angefordert hat, und zitiert die von ihr gemeldeten Worte. Du kannst den Versand hier rückgängig machen, bis er beginnt. Die gemeldeten Worte sind nicht im Wissensexport enthalten.
- **Mit Siri genehmigt**: Du hast der eigenen Bestätigung von Siri in der iPhone-App zugestimmt
- **„Ausführen“ getippt**: Du hast bei der Aufgabe auf **Ausführen** getippt
- **Im Chat gebeten**: Du hast in Worten darum gebeten. Der Anfang deiner Nachricht steht in Anführungszeichen. Ein Zitat wird nur angezeigt, solange diese Worte noch in deiner Nachricht stehen.
- **Nachfassnachricht, von selbst gesendet**, **Kleiner Fix, von selbst gemergt**, **Neues privates Dokument, von selbst erstellt** oder **Vorbereitet, von selbst**: eine deiner Einstellungen oder eine eigene Regel von The Machine
- **Keine Freigabe erfasst**: Für die Aktion wurde keine Freigabe erfasst. Sie erscheint auch in unseren [Fehlerberichten](error-reports.md), damit wir den Pfad finden können, auf dem sie durchgerutscht ist.

Unter „Schritte im Web“ wird auch der Durchlauf einer Aufgabe aufgeführt, bei dem auf einer Seite geklickt oder Text eingegeben wurde, einschließlich dessen, was diesen Durchlauf ermöglicht hat. Arbeit, die nach dem Zurückstellen fortgesetzt wird, behält die vorherige Freigabe.

Bei älteren Einträgen, für die das noch nicht erfasst wurde, stehen weiterhin die alten Angaben, zum Beispiel **Nach deinem OK**.

## Filtern

Wähle oben in der Liste eine Kategorie aus, zum Beispiel **Nachrichten** oder **Fleet**. **Abgelehnt oder blockiert** zeigt nur Aktionen, die nicht ausgeführt wurden, und den Grund dafür. Mit **Mehr anzeigen** lädst du ältere Einträge.

## Weitere Orte

Der Chat einer Aufgabe zeigt weiterhin den zugehörigen Verlauf; über Aktivität gelangst du dorthin. In deiner Fleet zeigt **Aktivität** dieselben Einträge für deine Fleets und Erkenntnisse, mit **Zurückziehen** bei einer Erkenntnis. Öffne in den Einstellungen **Sicherheit** und dann **Jeden Zugriff unter „Aktivität“ ansehen**, um die Zugriffe unseres Teams aufzurufen.

Aktivität zeigt nur, was passiert ist. Sie ändert nie, was The Machine tun darf.
