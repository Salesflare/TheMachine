---
title: Slack
area: connections
summary: Lies Slack-Unterhaltungen, an denen du teilnimmst, und sende Nachrichten als du selbst aus dem Posteingang.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 2692138da5604a7c
---
## Was gelesen wird

Unterhaltungen, an denen du teilnimmst: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage gelesen, danach alle neuen Nachrichten. The Machine tritt nie selbst einem Channel bei und öffnet keine Unterhaltung. Ein ruhiger Channel wird etwa einmal am Tag gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Ältere Nachrichten aus etwa einem Jahr kommen später nach und nach als [Verlauf](history.md) dazu.

Eine weitergeleitete Nachricht enthält den Namen der Person, die sie geschrieben hat. Bei einem Beitrag aus einer App steht dabei, was darin steht, und bei einer geteilten Datei ihr Name. Die Datei selbst wird nicht gelesen.

Personen werden mit ihrem Namen und Apps mit ihrem Namen angezeigt, nie mit einer Slack-ID. Bei Personen, deren Slack-Konto nicht mehr existiert, wird „Ehemaliger Slack-Nutzer“ angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Nachrichten werden erst gesendet, wenn du **Senden** drückst. Mit der Eingabetaste fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Beiträge senden kann oder du nicht mehr Mitglied bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Direktnachrichten-Entwurf an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird im Thread dieser Nachricht gesendet. Der Entwurf ist mit **Im Thread** gekennzeichnet und wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Mit **Mit Slack anmelden** kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du sie anklickst. Bei einer Anmeldung, die vor der Einführung von Reaktionen erfolgte, gibt es keine Schaltfläche zum Reagieren. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde Slack erneut, wenn du Reaktionen nutzen möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## The Machine in Slack

Wenn The Machine für dein Team verfügbar ist, erwähne The Machine in Slack oder schreibe ihr. Deine eigene Machine antwortet. Unter **Verbindungen**, **Chat**, **The Machine in Slack** siehst du, in welchen Workspaces sie ist. Der Inhaber oder ein Admin einer Work Fleet kann dort **Zu Slack hinzufügen** drücken. Deine Kontoseite öffnet sich im Browser. Erlaube The Machine anschließend in Slack. Die Funktion wird derzeit für einige Teams getestet.

Frag sie, was du The Machine mit Claude oder ChatGPT fragen würdest: welche Aufgaben auf deiner Liste stehen, was heute ansteht, was jemand geschrieben hat oder ob sie eine Aufgabe zurückstellen, umbenennen oder erledigen soll. Sie verwendet dieselben Tools wie Claude und ChatGPT, auf deiner Machine. Arbeiten, bei denen etwas geschrieben oder gesendet wird, werden zu einer Aufgabe. Ohne deine Zustimmung wird nichts gesendet. Auf ein Hallo, Danke oder **help** antwortet sie sofort.

## Was gespeichert wird

Alles, was sie liest, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch eine Slack-Anmeldung. Kein KI-Modell wird mit deinen Slack-Daten trainiert. The Machine verwendet KI, die Fehler machen kann. Deshalb wird ohne deine Freigabe nichts gesendet.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden** wählen und den Zugriff in Slack erlauben. Auf deinem eigenen Computer verbinde sie zuerst unter themachine.computer mit deinem Konto.
2. Neue Nachrichten und Direktnachrichten kommen zuerst an: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb im Lauf einiger Stunden nachgeladen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen** und dann **Chat** und drücke **Mit Slack anmelden**. Melde dich im selben Workspace als derselbe Slack-Nutzer an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Slack auswählen, **Details** und dann **Trennen**. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben **Entfernen** drücken.

## Slack deinstallieren

Wenn du dich mit Slack angemeldet hast, öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Sie hört sofort auf zu lesen und fordert dich auf, dich erneut anzumelden. Bereits übertragene Inhalte bleiben erhalten. Bei einer Verbindung über Maton entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann unter „Apps verwalten“ auch eine der beiden Apps aus dem Workspace entfernen.
