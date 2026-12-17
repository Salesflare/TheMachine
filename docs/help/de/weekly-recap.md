---
title: Wochenrückblick
area: weekly
summary: Einmal pro Woche erfährst du, wie deine Machine abgeschnitten hat: bei Aufgaben, Versprechen, Personen und Projekten und was ihr aufgefallen ist. Standardmäßig aktiviert.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: fc1426c5d6d0ef50
---
## Das steckt drin

- Braucht dich: überfällige Versprechen, die andere dir gegeben haben, und deine eigenen Versprechen, die überfällig sind oder in den nächsten zwei Wochen fällig werden. Wenn Ziele aktiviert sind, auch ein besonders wichtiges Ziel ohne Aufgaben in den letzten 3 Wochen, höchstens alle zwei Wochen und dasselbe Ziel höchstens alle sechs Wochen.
- Nächste Woche: deine Besprechungen (mit einem Link, sobald die Vorbereitung fertig ist), fällige Aufgaben und Versprechen, die andere für nächste Woche gemacht haben.
- Was sich geändert hat: wie viele Aufgaben sich gelohnt haben, verglichen mit der Woche davor, wie oft **Ausführen** gleich beim ersten Mal richtig war, was sie an deinem Schreibstil und ihren Filtern angepasst hat und wie viele Entwürfe unverändert verschickt wurden.
- Für das Team von The Machine: Erkenntnisse zum Teilen, falls welche auf dich warten. Siehe [Erkenntnisse mit dem Team teilen](share-learnings.md).
- Personen und Projekte: Projekte, die an Fahrt aufnehmen oder nachlassen, wer neu ist und wer sich nicht mehr meldet.
- Hinter den Kulissen: wie viele Signale sie diese Woche geprüft hat und wie viele noch warten.
- Auf [Telegram](telegram.md) folgen Auswahlmöglichkeiten, jeweils in einer eigenen Nachricht: eine viel genutzte Quelle ohne Ergebnisse (**Nicht mehr prüfen** oder **Weiter prüfen**) und eine Aufgabe, die mehr als einmal zurückgestellt wurde (**Nicht nötig**, **Ausführen** oder **Behalten**). Es ändert sich nichts, bis du tippst.

Wenn du einen Absender eines Mail-Systems nicht mehr prüfst, landen dessen Zustellberichte weder in deinem Posteingang noch bei deinen Aufgaben. Deine Machine erkennt [unzustellbare Adressen](people.md#bounced) weiterhin, damit Nachfassnachrichten eine gültige Adresse verwenden können.

## Wann und wo

Standardmäßig einmal pro Woche, freitags nach 16:00 Uhr in deiner Zeitzone. Der Rückblick kommt über [Telegram](telegram.md) oder als Benachrichtigung mit dem Titel „Deine Woche“ über die [Handy-App](phone-app.md) und die Dashboard-App. Er kommt auch per E-Mail, wenn E-Mail für **Morgendliche Zusammenfassung** unter Einstellungen › Benachrichtigungen aktiviert ist. Mit [Sorgfältig](security-levels.md) oder wenn **Text in Benachrichtigungen** deaktiviert ist, kommt er nicht per E-Mail.

## Deaktivieren

Der Rückblick ist standardmäßig aktiviert. Du kannst ihn unter Einstellungen › Benachrichtigungen mit dem Schalter **Wochenrückblick** deaktivieren. Wenn du ihn deaktiviert hast, bleibt er deaktiviert. Auf deinem eigenen Computer kannst du auch `weekly_recap` in config.json festlegen: `enabled` false mit `chosen` true sowie optional `weekday` (1 bis 7, Freitag ist 5) und `at` ("16:00"). Siehe die [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
