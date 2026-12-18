---
title: Aktivität
area: settings
summary: Eine Liste aller Aktivitäten von The Machine für dich, neueste zuerst: Nachrichten, Dokumente, Fleet-Antworten, Erkenntnisse, Verbindungen und mehr.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 5800e9964ab89419
---
## Was angezeigt wird

Öffne **Einstellungen** und dann **Aktivität**. Jeder Eintrag zeigt eine Aktivität von The Machine, nach Tagen sortiert und mit dem neuesten Eintrag zuerst:

- was sie getan hat und wie es ausgegangen ist: gesendet, abgelehnt, fehlgeschlagen oder rückgängig gemacht; bei einer Nachricht, die [später gesendet wird](send-later.md), auch, wann sie geplant, geändert oder abgebrochen wurde
- wann es passiert ist, welches Konto oder welche App sie verwendet hat und [was es erlaubt hat](activity.md#what-allowed-it)
- einen Link zur zugehörigen Aufgabe, falls vorhanden
- bei einer verbundenen KI wie ChatGPT oder Claude: ihren Namen mit dem Zusatz **(verbundene KI)**, damit du sie von The Machine selbst unterscheiden kannst

Aufgelistet werden Nachrichten und Antworten, Änderungen an Dokumenten und Kalendern, Aktionen im Web, von ihr gemergte Fixes, Programmieragenten, Fragen und Antworten zu Fleet, an das The Machine-Team gesendete Erkenntnisse, Skills, Graph-Importe, Fakten, die du deinen Chat vergessen lassen wolltest (mit **Rückgängig**), hinzugefügte oder entfernte Verbindungen sowie jeder Zugriff unseres Teams unter [Supportzugriff](get-support.md#support-access), auch abgelehnte Zugriffe.

## Was es erlaubt hat

Bei jeder Nachricht, Änderung an einem Dokument oder Kalender, Aktion im Web und jedem gemergten Fix steht, wodurch sie möglich wurde:

- **In der Aufgabe freigegeben** oder **In Telegram freigegeben**: Du hast auf „Senden“, „Bestätigen“ oder „Zusammenführen“ getippt.
- **Per Sprache freigegeben**: Du hast in Talk zugestimmt.
- Bei einer [verbundenen KI](ai-connections.md#send-when-i-say-so) nennt die Aktivität die KI, die den Versand angefordert hat, und zitiert die von ihr gemeldeten Worte. Du kannst den Versand hier rückgängig machen, bis er beginnt. Die gemeldeten Worte sind nicht im Wissensexport enthalten.
- **Mit Siri genehmigt**: Du hast der Bestätigung von Siri in der iPhone-App zugestimmt.
- **„Ausführen“ getippt**: Du hast in der Aufgabe auf **Ausführen** getippt.
- **Im Chat gebeten**: Du hast in einer Nachricht darum gebeten. Der Anfang deiner Nachricht wird zitiert. Das Zitat wird nur angezeigt, solange diese Worte noch in deiner Nachricht stehen.
- **Nachfassen, von selbst gesendet**, **Kleiner Fix, von selbst gemergt**, **Neues privates Dokument, von selbst erstellt** oder **Vorbereitet, von selbst**: Eine deiner Einstellungen oder eine eigene Regel von The Machine hat es ausgelöst.
- **Keine Freigabe erfasst**: Es wurde keine Freigabe dafür erfasst. Der Vorgang erscheint auch in unseren [Fehlerberichten](error-reports.md), damit wir herausfinden können, warum er nicht erfasst wurde.

Unter „Aktionen im Web“ wird auch die Ausführung einer Aufgabe aufgeführt, bei der auf einer Seite geklickt oder Text eingegeben wurde, einschließlich der Freigabe für diese Ausführung. Wird die Arbeit nach dem Zurückstellen fortgesetzt, bleibt die vorherige Freigabe dafür erhalten.

Bei älteren Einträgen, die vor dieser Erfassung entstanden sind, stehen weiterhin die alten Bezeichnungen, zum Beispiel **Nach deinem OK**.

## Filtern

Wähle oben in der Liste eine Kategorie aus, zum Beispiel **Nachrichten** oder **Fleet**. **Abgelehnt oder blockiert** zeigt nur Vorgänge, die nicht ausgeführt wurden, und den Grund dafür. Mit **Mehr anzeigen** lädst du ältere Einträge.

## Weitere Orte

Der Chat einer Aufgabe zeigt weiterhin den zugehörigen Verlauf. Über die Aktivität gelangst du dorthin. Unter **Aktivität** in Fleet siehst du dieselben Einträge für deine Fleet und Erkenntnisse. Bei einer Erkenntnis kannst du **Zurückziehen** auswählen. Unter **Sicherheit** in den Einstellungen öffnet **Jeden Zugriff unter „Aktivität“ ansehen** die Zugriffe unseres Teams.

Die Aktivität zeigt nur, was passiert ist. Sie ändert nie, was The Machine tun darf.
