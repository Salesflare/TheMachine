---
title: Aktivität
area: settings
summary: Eine Liste mit allem, was The Machine für dich getan hat, neueste Einträge zuerst: Nachrichten, Dokumente, Fleet-Antworten, Erkenntnisse, Verbindungen und mehr.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: a1d2f4138bada157
---
## Was angezeigt wird

Öffne **Einstellungen** und **Aktivität**. Jede Zeile zeigt eine Aktion von The Machine, nach Tag sortiert, neueste zuerst:

- was The Machine getan hat und wie es endete: gesendet, abgelehnt, fehlgeschlagen oder rückgängig gemacht; bei einer Nachricht, die [später gesendet wird](send-later.md), auch, wann sie geplant, geändert oder abgebrochen wurde
- wann es passiert ist, welches Konto oder welche App The Machine verwendet hat und [was es erlaubt hat](activity.md#what-allowed-it)
- einen Link zur zugehörigen Aufgabe, falls vorhanden
- bei einer verbundenen KI wie ChatGPT oder Claude: ihren Namen mit **(verbundene KI)**, damit du sie von The Machine selbst unterscheiden kannst

Hier findest du Nachrichten und Antworten, Änderungen an Dokumenten und Kalendern, Aktionen im Web, zusammengeführte Fixes, Coding-Agenten, Fragen und Antworten zu Fleets, Erkenntnisse, die an das Team von The Machine gesendet wurden, Skills, Graph-Importe, Fakten, die du deinen Chat vergessen lassen wolltest (mit **Rückgängig**), hinzugefügte oder entfernte Verbindungen sowie jeden Zugriff unseres Teams unter [Supportzugriff](get-support.md#support-access), auch abgelehnte Zugriffe.

## Was es erlaubt hat

Bei jeder Nachricht, Dokument- oder Kalenderänderung, Aktion im Web und jedem zusammengeführten Fix steht, was die Aktion im jeweiligen Moment erlaubt hat:

- **In der Aufgabe freigegeben** oder **In Telegram freigegeben**: dein Tippen auf „Senden“, „Bestätigen“ oder „Zusammenführen“
- **Per Sprache freigegeben**: dein Ja in Talk
- **Mit Siri genehmigt**: dein Ja zu Siris eigener Bestätigung in der iPhone-App
- **„Ausführen“ getippt**: dein Tippen auf „Ausführen“ bei der Aufgabe
- **Im Chat gebeten**: du hast die Aktion in Worten angefordert. Der Anfang deiner Nachricht steht in Anführungszeichen. Das Zitat wird nur angezeigt, solange diese Worte noch in deiner Nachricht stehen.
- **Nachfassen, von selbst gesendet**, **Kleiner Fix, von selbst gemergt**, **Neues privates Dokument, von selbst erstellt** oder **Vorbereitet, von selbst**: eine deiner Einstellungen oder eine eigene Regel von The Machine
- **Keine Freigabe erfasst**: Für die Aktion wurde nichts erfasst. Sie erscheint auch in unseren [Fehlerberichten](error-reports.md), damit wir herausfinden können, welcher Pfad sie übersehen hat.

Unter Webaktionen findest du auch den Lauf einer Aufgabe, bei dem auf einer Seite geklickt oder getippt wurde, samt der Angabe, was diesen Lauf erlaubt hat. Arbeit, die nach einer Zurückstellung fortgesetzt wird, behält die vorherige Angabe dazu, was sie erlaubt hat.

Ältere Einträge aus der Zeit, bevor diese Angaben erfasst wurden, behalten ihre bisherigen Formulierungen, zum Beispiel **Nach deinem OK**.

## Filtern

Wähle oben in der Liste eine Art aus, zum Beispiel **Nachrichten** oder **Fleet**. **Abgelehnt oder blockiert** zeigt nur Aktionen, die nicht ausgeführt wurden, und den Grund dafür. Über **Mehr anzeigen** lädst du ältere Einträge.

## Weitere Orte

Im Chat einer Aufgabe siehst du weiterhin den gesamten Verlauf. Von **Aktivität** aus kannst du ihn öffnen. In Fleet zeigt **Aktivität** dieselben Einträge für deine Fleets und Erkenntnisse. Bei einer Erkenntnis kannst du sie über **Zurückziehen** zurückziehen. Unter **Einstellungen** und **Sicherheit** öffnet **Jeden Zugriff unter „Aktivität“ ansehen** die Zugriffe unseres Teams.

Aktivität zeigt nur, was passiert ist. Sie ändert nie, was The Machine tun darf.
