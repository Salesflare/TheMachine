---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen mit, an denen du beteiligt bist, und sende im Posteingang Nachrichten in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: f0a2d92c75e5b916
---
## Was gelesen wird

Die Unterhaltungen, in denen du Mitglied bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage gelesen, danach alle neuen Nachrichten. The Machine tritt nie selbst einem Channel bei und öffnet keine Unterhaltung. Ein ruhiger Channel wird etwa einmal am Tag gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Ältere Nachrichten aus etwa einem Jahr kommen später nach und nach als [Verlauf](history.md).

Personen werden mit ihrem Namen angezeigt und Apps mit ihrem App-Namen, nie mit einer Slack-ID. Wer kein Slack-Konto mehr hat, wird als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und gib deine Nachricht in das Feld unten ein. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Erst wenn du **Senden** drückst, wird etwas verschickt. Mit Enter fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du kein Mitglied mehr bist, kannst du die Unterhaltung nur lesen.

Bei einer Aufgabe kann weiterhin ein Entwurf für eine Direktnachricht an eine Person erstellt werden. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird in deren Thread gesendet. Im Entwurf steht **Im Thread**. Er wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Mit **Mit Slack anmelden** kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf drückst. Bei einer Anmeldung, die vor der Einführung von Reaktionen erfolgt ist, gibt es keine Reaktionsschaltfläche. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde Slack erneut, wenn du Reaktionen verwenden möchtest. Über einen Maton-API-Schlüssel kann The Machine keine Slack-Reaktionen senden.

## The Machine in Slack

Wo dein Team The Machine nutzen kann, erwähne sie in Slack oder schreibe ihr. Deine eigene Machine antwortet. Unter **Verbindungen**, **Chat**, **The Machine in Slack** siehst du die Workspaces, in denen sie ist. Der Inhaber oder ein Admin einer Work Fleet kann dort **Zu Slack hinzufügen** drücken. Deine Kontoseite öffnet sich im Browser. Erlaube die Verbindung anschließend in Slack. The Machine ist für einige Teams verfügbar, während sie getestet wird.

Frag sie, was du Claude oder ChatGPT fragen würdest, wenn The Machine verbunden ist: was auf deiner Aufgabenliste steht, was heute ansteht, was jemand geschrieben hat oder ob sie eine Aufgabe zurückstellen, umbenennen oder abschließen soll. Sie verwendet auf deiner Machine dieselben Tools wie Claude oder ChatGPT. Aufgaben, bei denen etwas geschrieben oder gesendet wird, werden zu einer Aufgabe. Ohne deine Zustimmung wird nichts verschickt. Auf ein Hallo, Danke oder **help** kommt sofort eine Antwort.

## Was gespeichert wird

Was The Machine liest, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch deine Slack-Anmeldedaten. Kein KI-Modell wird mit deinen Slack-Daten trainiert. The Machine verwendet KI, die Fehler machen kann. Deshalb wird nichts ohne deine Freigabe verschickt.

Wenn eine Nachricht eintrifft, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Hosting-Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbindung herstellen

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube die Verbindung in Slack. Auf deinem eigenen Computer musst du zuerst dein Konto auf themachine.computer damit verbinden.
2. Neue Nachrichten und Direktnachrichten kommen zuerst an: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Deshalb werden ältere Nachrichten nach und nach über mehrere Stunden geladen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen** und dann **Chat** und drücke **Mit Slack anmelden**. Melde dich im selben Workspace mit demselben Slack-Konto an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Slack, wähle **Details** und dann **Trennen**. Bereits importierte Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du sie auch auf deiner Einrichtungsseite daneben über **Entfernen** löschen.

## Slack-App deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. The Machine hört sofort auf zu lesen und fordert dich auf, dich erneut anzumelden. Bereits importierte Inhalte bleiben erhalten. Bei einer Verbindung über Maton: Entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann unter „Apps verwalten“ auch eine der beiden Apps aus dem Workspace entfernen.
