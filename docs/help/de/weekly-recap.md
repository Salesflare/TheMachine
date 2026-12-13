---
title: Wochenrückblick
area: weekly
summary: Ein wöchentlicher Überblick über Aufgaben, Versprechen, Personen und Projekte sowie die Erkenntnisse deiner Machine. Standardmäßig aktiviert.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: f8f5e9c29dbbae14
---
## Das steckt drin

- Für dich wichtig: überfällige Versprechen an dich sowie deine eigenen überfälligen Versprechen oder solche, die in den nächsten zwei Wochen fällig sind. Wenn Goals aktiviert ist, außerdem ein sehr wichtiges Ziel ohne Aufgaben in den letzten 3 Wochen, höchstens alle zwei Wochen und dasselbe Ziel höchstens alle sechs Wochen.
- Nächste Woche: deine Besprechungen (mit einem Link, sobald die Vorbereitung bereitsteht), fällige Aufgaben und Versprechen, die andere für nächste Woche gemacht haben.
- Was sich geändert hat: wie viele Aufgaben sich gelohnt haben, verglichen mit der Woche davor, wie oft **Ausführen** gleich beim ersten Mal richtig war, was deine Machine daran angepasst hat, wie du schreibst, und an ihren Filtern sowie wie viele Entwürfe unverändert verschickt wurden.
- Für das Team von The Machine: Erkenntnisse zum Teilen, falls welche auf dich warten. Siehe [Erkenntnisse mit dem Team teilen](share-learnings.md).
- Personen und Projekte: welche Projekte an Fahrt gewinnen oder nachlassen, wer neu ist und wer sich nicht mehr meldet.
- Hinter den Kulissen: wie viele Signale deine Machine diese Woche geprüft hat und wie viele noch ausstehen.
- Auf [Telegram](telegram.md) folgen Auswahlmöglichkeiten, jeweils in einer eigenen Nachricht: eine stark ausgelastete Quelle ohne Ergebnisse („**Nicht mehr prüfen**“ oder „**Weiter prüfen**“) und eine Aufgabe, die mehr als einmal zurückgestellt wurde („**Nicht nötig**“, „**Ausführen**“ oder „**Behalten**“). Erst wenn du darauf tippst, ändert sich etwas.

## Wann und wo

Standardmäßig einmal pro Woche, freitags nach 16:00 Uhr in deiner Zeitzone. Du bekommst den Rückblick auf [Telegram](telegram.md) oder als Benachrichtigung mit dem Titel „Deine Woche“ über die [Handy-App](phone-app.md) und die Dashboard-App. Du bekommst ihn auch per E-Mail, wenn E-Mail für „**Morgendliche Zusammenfassung**“ unter Einstellungen › Benachrichtigungen aktiviert ist. Bei [Vorsichtig](security-levels.md) oder wenn „**Text in Benachrichtigungen**“ deaktiviert ist, wird er nicht per E-Mail verschickt.

## Deaktivieren

Der Rückblick ist standardmäßig aktiviert. Deaktiviere ihn unter Einstellungen › Benachrichtigungen mit dem Schalter „**Wochenrückblick**“. Wenn du ihn deaktiviert hast, bleibt er deaktiviert. Auf deinem eigenen Rechner kannst du in config.json auch `weekly_recap` festlegen: `enabled` auf false setzen, wenn `chosen` auf true steht, und optional `weekday` (1 bis 7, Freitag ist 5) sowie `at` ("16:00"). Siehe die [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
