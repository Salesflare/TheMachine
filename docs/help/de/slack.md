---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen, an denen du teilnimmst, und sende im Posteingang Nachrichten in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## Was gelesen wird

Unterhaltungen, an denen du beteiligt bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage eingelesen, danach alle neuen Nachrichten. The Machine tritt nie selbst einem Channel bei und öffnet keine Unterhaltung. Ein ruhiger Channel wird etwa einmal täglich gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Etwa ein Jahr älterer Nachrichten wird später nach und nach als [Verlauf](history.md) eingelesen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, nie mit einer Slack-ID. Wenn jemand kein Slack-Konto mehr hat, wird die Person als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Erst wenn du **Senden** drückst, wird etwas verschickt. Mit Enter fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird niemand benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du nicht mehr Mitglied bist, kannst du die Unterhaltung nur lesen.

Für eine Aufgabe kann weiterhin ein Entwurf für eine Direktnachricht an eine Person erstellt werden. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird in deren Thread gesendet. Der Entwurf ist mit **Im Thread** gekennzeichnet und wartet auf deine Freigabe.

## Was gespeichert wird

Die gelesenen Inhalte bleiben auf deiner Machine, bis du sie oder deine Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch deine Slack-Anmeldedaten. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb siehst du jede Nachricht, bevor sie gesendet wird.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du deine Machine zuerst unter themachine.computer mit deinem Konto koppeln.
2. Neue Nachrichten und Direktnachrichten werden zuerst eingelesen: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb über mehrere Stunden hinweg eingelesen.

Oder verwende einen Maton-API-Schlüssel: Melde dich bei maton.ai an, verbinde Slack dort und kopiere deinen Maton-API-Schlüssel unter „Startseite“. Öffne dann unter Slack **Oder einen Maton-API-Schlüssel verwenden** und füge den Schlüssel ein, oder führe `assistant connect slack` auf deinem eigenen Computer aus. Eine über Maton verbundene Slack-Verbindung funktioniert wie bisher weiter.

## Verbindung entfernen

- Im Dashboard: Wähle **Verbindungen**, öffne Slack und wähle **Details** und dann **Trennen**. Bereits eingelesene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## In Slack deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack die Seite „Apps verwalten“ deines Arbeitsbereichs und entferne The Machine. Die Verbindung wird sofort getrennt und du wirst aufgefordert, dich erneut anzumelden. Bereits eingelesene Inhalte bleiben erhalten. Wenn du Maton verwendest: Entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann auch eine der beiden Apps im Arbeitsbereich unter „Apps verwalten“ entfernen.
