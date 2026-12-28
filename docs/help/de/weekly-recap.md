---
title: Wochenrückblick
area: weekly
summary: Einmal pro Woche erhältst du in einer kurzen Nachricht einen Überblick darüber, wie deine Woche lief, was deine Aufmerksamkeit braucht und was als Nächstes ansteht. Standardmäßig aktiviert.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: ef5cc184e6ef7bd7
---
## Das steckt drin

Eine kurze Nachricht, in 20 Sekunden gelesen:

- Ein Satz dazu, wie die Woche lief: wie viele Aufgaben erledigt wurden oder ob es ruhig, geschäftig oder deine erste Woche war. Nach einer Woche Abwesenheit steht darin, wie viele Aufgaben warten können und wie viele nicht. Wenn eine Quelle nicht mehr aktiv ist, steht darin, seit wann nichts Neues mehr eingegangen ist.
- **Braucht dich**: höchstens drei Dinge. Zuerst eine Quelle, bei der du dich wieder anmelden musst, dann deine Versprechen und was fällig ist, danach, was andere dir schulden und was auf dein OK wartet. Wenn Ziele aktiviert sind, manchmal auch ein besonders wichtiges Ziel, für das es seit 3 Wochen keine Aufgaben gab.
- **Nächste Woche**: höchstens drei Dinge. Zuerst, was eine Aufgabe oder einen Termin hat, dann deine Besprechungen mit anderen.

Eine ruhige Woche besteht aus zwei Zeilen.

## Die ganze Woche

Tippe auf **Ganze Woche ansehen** oder auf die Benachrichtigung, um „Deine Woche“ im Dashboard zu öffnen. Zusätzlich zu den Inhalten der Nachricht siehst du dort:

- Was dich sonst noch braucht und was für nächste Woche ansteht.
- Projekte, bei denen mehr los war, und neue Personen, deren Namen du kennst.
- **Noch hilfreich?**: eine aktive Quelle, aus der keine Aufgaben entstanden sind (**Nicht mehr prüfen** oder **Weiter prüfen**), und eine Aufgabe, die du mehr als einmal zurückgestellt hast (**Nicht nötig**, **Ausführen** oder **Behalten**). Erst wenn du etwas auswählst, ändert sich etwas. Mit **Rückgängig** wird eine Quelle wieder geprüft.
- Für das Team von The Machine: Erkenntnisse zum Teilen, falls welche auf dich warten. Siehe [Erkenntnisse mit dem Team teilen](share-learnings.md).

Wenn du den Absender eines Mail-Systems nicht mehr prüfst, bleiben dessen Zustellberichte aus deinem Posteingang und deinen Aufgaben heraus. Deine Machine erkennt weiterhin [unzustellbare Adressen](people.md#bounced), damit Nachfassnachrichten eine funktionierende Adresse verwenden können.

## Wann und wo

Einmal pro Woche, standardmäßig Freitag nach 16:00 in deiner Zeitzone und nicht am Tag, an dem du The Machine eingerichtet hast. Du bekommst ihn über [Telegram](telegram.md) oder als Benachrichtigung mit dem Titel „Deine Woche“ von der [Handy-App](phone-app.md) und der Dashboard-App. Wenn Benachrichtigungstexte ausgeschaltet sind, sagt die Benachrichtigung nur, dass dein Wochenrückblick da ist.

Deine Machine zählt vier Wochen lang, welche Arten von Zeilen du öffnest, damit nützliche Zeilen zuerst erscheinen. Die Zählwerte bleiben auf deiner Machine und verraten nicht, um welche Zeile es ging.

## Ausschalten

Der Rückblick ist standardmäßig aktiviert. Schalte ihn unter **Einstellungen** › **Benachrichtigungen** mit dem Schalter **Wochenrückblick** aus. Wenn du ihn ausgeschaltet hast, bleibt er ausgeschaltet. Auf deinem eigenen Computer kannst du in config.json auch `weekly_recap` festlegen: `enabled` auf false und `chosen` auf true setzen, optional auch `weekday` (1 bis 7, Freitag ist 5) und `at` ("16:00"). Siehe den [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
