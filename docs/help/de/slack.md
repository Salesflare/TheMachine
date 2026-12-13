---
title: Slack
area: connections
summary: Lies Slack-Unterhaltungen, an denen du teilnimmst, und sende Nachrichten in deinem Namen aus dem Posteingang.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 4d32dda44775365b
---
## Was gelesen wird

Die Unterhaltungen, in denen du Mitglied bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage gelesen, danach alles Neue. The Machine tritt nie selbst einem Channel bei und öffnet auch keine Unterhaltung. Ein ruhiger Channel wird etwa einmal täglich gelesen. Braucht eine Aufgabe die neuesten Nachrichten, liest The Machine sie sofort.

Ältere Nachrichten aus etwa einem Jahr werden später nach und nach als [Verlauf](history.md) eingelesen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, nie mit einer Slack-ID. Wer kein Slack-Konto mehr hat, wird als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, fahre mit der Maus darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Es wird nichts gesendet, bevor du **Senden** drückst. Mit Enter fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird niemand benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du kein Mitglied mehr bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann trotzdem einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird in deren Thread gesendet. Im Entwurf steht **Im Thread**. Er wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Wenn du dich mit Slack anmeldest, kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf drückst. Bei einer Anmeldung, die vor der Einführung von Reaktionen eingerichtet wurde, gibt es keine Schaltfläche zum Reagieren. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde Slack erneut, wenn du Reaktionen nutzen möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## Was gespeichert wird

Die gelesenen Inhalte bleiben auf deiner Machine, bis du sie oder deine Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch deine Slack-Anmeldedaten. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb siehst du jede Nachricht, bevor sie gesendet wird.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann „Mit Slack anmelden“. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du zuerst dein Konto unter themachine.computer damit verbinden.
2. Neue Nachrichten und Direktnachrichten werden zuerst eingelesen. Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb über mehrere Stunden hinweg eingelesen.

Oder einen Maton-API-Schlüssel verwenden: Melde dich bei maton.ai an, verbinde Slack dort und kopiere deinen Maton-API-Schlüssel von der Startseite. Öffne dann unter Slack **Oder einen Maton-API-Schlüssel verwenden** und füge den Schlüssel ein, oder führe `assistant connect slack` auf deinem eigenen Computer aus. Eine über Maton verbundene Slack-Instanz funktioniert weiterhin wie bisher.

## Verbindung entfernen

- Im Dashboard: Wähle **Verbindungen**, öffne Slack und wähle **Details** und dann **Trennen**. Bereits eingelesene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben **Entfernen** wählen.

## Slack deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack die Seite zum Verwalten von Apps in deinem Workspace und entferne The Machine. The Machine liest sofort nichts mehr und fordert dich auf, dich erneut anzumelden. Bereits eingelesene Inhalte bleiben erhalten. Bei einer Verbindung über Maton entfernst du die Slack-Verbindung in Maton und löschst den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann beide Apps auch im Workspace unter „Apps verwalten“ entfernen.
