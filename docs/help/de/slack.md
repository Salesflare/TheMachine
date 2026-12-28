---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen mit, an denen du beteiligt bist, und sende Nachrichten über den Posteingang in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 8953d0e8d7467a75
---
## Was gelesen wird

Unterhaltungen, an denen du beteiligt bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage eingelesen, danach alle neuen Nachrichten. Die Machine tritt nie selbst einem Channel bei und öffnet auch keine Unterhaltung. In einem ruhigen Channel liest sie etwa einmal täglich mit. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Etwa ein Jahr älterer Nachrichten wird später nach und nach als [Verlauf](history.md) eingelesen.

Bei einer weitergeleiteten Nachricht werden der Name der Person angezeigt, die sie geschrieben hat, bei einem Beitrag einer App der Text und bei einer geteilten Datei ihr Name. Die Datei selbst wird nicht gelesen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, niemals mit einer Slack-ID. Wer kein Slack-Konto mehr hat, wird als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle „**Im Thread antworten**“. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Nichts wird gesendet, bis du auf „**Senden**“ drückst. Mit Enter fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird niemand benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du nicht mehr Mitglied bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird in deren Thread eingefügt. Im Entwurf steht **Im Thread**, und er wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Wenn du dich über „**Mit Slack anmelden**“ anmeldest, kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf drückst. Bei einer Anmeldung, die vor dem Hinzufügen von Reaktionen erfolgt ist, gibt es keine Reaktionsschaltfläche. Auf der Slack-Karte steht dann **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde dich erneut, wenn du Reaktionen hinzufügen möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## The Machine in Slack

Wenn The Machine für dein Team verfügbar ist, erwähne The Machine in Slack oder schreibe ihr, und deine eigene Machine antwortet. Unter **Verbindungen**, **Chat**, **The Machine in Slack** siehst du, in welchen Workspaces sie ist. Der Inhaber oder ein Admin einer Work Fleet kann dort auf „**Zu Slack hinzufügen**“ drücken. Deine Kontoseite öffnet sich im Browser. Erlaube The Machine anschließend in Slack. Die Funktion ist für einige Teams verfügbar, solange sie getestet wird.

Frag sie, was du The Machine mit Claude oder ChatGPT fragen würdest: welche Aufgaben du hast, was heute ansteht, was jemand geschrieben hat oder ob sie eine Aufgabe zurückstellen, umbenennen oder abschließen soll. Sie verwendet auf deiner Machine dieselben Tools wie diese. Aufgaben, bei denen etwas geschrieben oder gesendet wird, werden als Aufgabe angelegt. Ohne deine Zustimmung wird nichts gesendet. Auf ein Hallo, Danke oder **help** antwortet sie sofort.

Beispiele und Infos dazu, wie sie in einem Channel antwortet: [The Machine in Slack und Telegram fragen](ask-in-chat.md).

## Was gespeichert wird

Alles, was The Machine liest, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hostingdienst speichert keine Kopie deiner Nachrichten und keine Slack-Anmeldedaten. Außerdem wird kein KI-Modell mit deinen Slack-Nachrichten trainiert. The Machine verwendet KI, die Fehler machen kann. Deshalb wird nichts ohne deine Zustimmung gesendet.

Wenn eine Nachricht eintrifft, teilt Slack dem Hostingdienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Öffne **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du deine Machine zuerst unter themachine.computer mit deinem Konto koppeln.
2. Neue Nachrichten und Direktnachrichten werden zuerst eingelesen: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb im Laufe einiger Stunden eingelesen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen** und dann **Chat**, und drücke auf **Mit Slack anmelden**. Melde dich im selben Workspace als derselbe Slack-Nutzer an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Slack, dann **Details** und anschließend **Trennen**. Bereits eingelesene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Slack deinstallieren

Wenn du dich über Slack angemeldet hast, öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Sie liest sofort nichts mehr und fordert dich auf, dich erneut anzumelden. Bereits eingelesene Inhalte bleiben erhalten. Bei einer Verbindung über Maton entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann unter „Apps verwalten“ auch eine der beiden Apps aus dem Workspace entfernen.
