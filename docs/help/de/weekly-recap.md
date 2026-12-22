---
title: Wochenrückblick
area: weekly
summary: Einmal pro Woche erfährst du, wie sich deine Machine geschlagen hat: Aufgaben, Versprechen, Personen und Projekte sowie ihre Erkenntnisse. Standardmäßig aktiviert.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: 557e58fdf70c3a2e
---
## Das steckt drin

- Braucht deine Aufmerksamkeit: überfällige Versprechen an dich und deine eigenen Versprechen, die überfällig sind oder in den nächsten zwei Wochen fällig werden. Wenn Ziele aktiviert sind, außerdem ein besonders wichtiges Ziel ohne Aufgaben in drei Wochen, höchstens alle zwei Wochen und dasselbe Ziel höchstens alle sechs Wochen.
- Nächste Woche: deine Termine (mit Link, sobald die Vorbereitung bereit ist), fällige Aufgaben und Versprechen, die andere für diesen Zeitraum abgegeben haben.
- Was sich geändert hat: wie viele Aufgaben sich im Vergleich zur Vorwoche gelohnt haben, wie oft **Ausführen** gleich beim ersten Mal richtig war, was sie an deinem Schreibstil und ihren Filtern angepasst hat und wie viele Entwürfe unverändert versendet wurden.
- Für das Team von The Machine: Erkenntnisse zum Teilen, falls welche auf dich warten. Siehe [Erkenntnisse mit dem Team teilen](share-learnings.md).
- Personen und Projekte: Projekte, die gerade an Fahrt gewinnen oder verlieren, wer neu ist und wer sich nicht mehr meldet.
- Hinter den Kulissen: wie viele Signale sie diese Woche geprüft hat und wie viele noch ausstehen.
- Auf [Telegram](telegram.md) folgen Auswahlmöglichkeiten, jeweils in einer eigenen Nachricht: eine stark frequentierte Quelle ohne Ergebnisse (**Nicht mehr prüfen** oder **Weiter prüfen**) und eine Aufgabe, die mehr als einmal zurückgestellt wurde (**Nicht nötig**, **Ausführen** oder **Behalten**). Es ändert sich nichts, bis du tippst.

Wenn du den Absender eines Mail-Systems nicht mehr prüfst, bleiben dessen Zustellberichte aus deinem Posteingang und deinen Aufgaben heraus. Deine Machine erkennt weiterhin [unzustellbare Adressen](people.md#bounced), damit Nachfassnachrichten eine funktionierende Adresse verwenden können.

## Wann und wo

Standardmäßig einmal pro Woche, freitags nach 16:00 Uhr in deiner Zeitzone. Du bekommst den Rückblick auf [Telegram](telegram.md) oder als Benachrichtigung mit dem Titel „Deine Woche“ von der [Handy-App](phone-app.md) und der Dashboard-App.

## Ausschalten

Der Rückblick ist standardmäßig aktiviert. Schalte ihn unter **Einstellungen** › **Benachrichtigungen** mit dem Schalter **Wochenrückblick** aus. Wenn du ihn ausgeschaltet hast, bleibt er ausgeschaltet. Auf deinem eigenen Computer kannst du in config.json auch `weekly_recap` festlegen: `enabled` auf false und `chosen` auf true setzen, optional auch `weekday` (1 bis 7, Freitag ist 5) und `at` ("16:00"). Siehe den [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
