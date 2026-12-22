---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen, an denen du beteiligt bist, und sende im Posteingang Nachrichten in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 3643ad23d6cc9ee7
---
## Was gelesen wird

Unterhaltungen, an denen du beteiligt bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage eingelesen, danach alle neuen Nachrichten. The Machine tritt nie selbst einem Channel bei und öffnet keine Unterhaltung. Ein ruhiger Channel wird ungefähr einmal am Tag gelesen. Wenn für eine Aufgabe die neuesten Nachrichten gebraucht werden, liest The Machine sie sofort.

Etwa ein Jahr ältere Nachrichten kommen später nach und nach als [Verlauf](history.md) dazu.

Eine weitergeleitete Nachricht enthält den Namen der Person, die sie geschrieben hat. Bei einem Beitrag aus einer App wird der Inhalt übernommen, bei einer geteilten Datei ihr Name. Die Datei selbst wird nicht gelesen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem App-Namen, nie mit einer Slack-ID. Bei Personen, deren Slack-Konto gelöscht wurde, steht, dass sie früher Slack genutzt haben.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, fahre mit dem Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Nichts wird gesendet, bevor du **Senden** drückst. Mit der Eingabetaste fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du kein Mitglied mehr bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe erstellt wurde, wird in deren Thread gesendet. Im Entwurf steht **Im Thread**, und er wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Mit „Mit Slack anmelden“ kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf klickst. Bei einer Anmeldung, die vor der Einführung von Reaktionen erfolgt ist, gibt es keine Schaltfläche zum Reagieren. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde Slack erneut, wenn du Reaktionen hinzufügen möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## The Machine in Slack

Wenn The Machine für dein Team verfügbar ist, erwähne The Machine in Slack oder schreibe ihr, und deine eigene Machine antwortet. Unter **Verbindungen**, **Chat**, **The Machine in Slack** siehst du, in welchen Workspaces sie ist. Der Inhaber oder eine Admin-Person einer Work Fleet kann dort **Zu Slack hinzufügen** auswählen. Deine Kontoseite wird im Browser geöffnet. Erlaube den Zugriff dann in Slack. Die Funktion wird derzeit mit einigen Teams getestet.

Frag sie, was du auch Claude oder ChatGPT mit verbundener The Machine fragen würdest: welche Aufgaben auf deiner Liste stehen, was heute ansteht, was jemand geschrieben hat oder ob sie eine Aufgabe zurückstellen, umbenennen oder abschließen kann. Sie verwendet dieselben Tools wie Claude und ChatGPT, auf deiner Machine. Arbeiten, bei denen etwas geschrieben oder gesendet wird, werden zu einer Aufgabe. Ohne dein OK wird nichts gesendet. Auf ein Hallo, Danke oder **Hilfe** antwortet sie sofort.

## Was gespeichert wird

Was The Machine liest, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch deine Slack-Anmeldedaten. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb wird nichts ohne deine Freigabe gesendet.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du deine Machine zuerst mit deinem Konto auf themachine.computer koppeln.
2. Neue Nachrichten und Direktnachrichten kommen zuerst an. Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, ungefähr eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb erst im Lauf einiger Stunden eingelesen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen**, dann **Chat**, und wähle **Mit Slack anmelden**. Melde dich im selben Workspace mit demselben Slack-Konto an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Slack und wähle **Details**, dann **Trennen**. Bereits eingelesene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch **Entfernen** daneben auswählen.

## Slack deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Sie hört sofort auf zu lesen und fordert dich auf, dich erneut anzumelden. Bereits eingelesene Inhalte bleiben erhalten. Bei einer Verbindung über Maton entfernst du die Slack-Verbindung in Maton und löschst den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann beide Apps auch im Workspace unter „Apps verwalten“ entfernen.
