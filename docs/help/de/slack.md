---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen mit, an denen du beteiligt bist, und sende Nachrichten aus deinem Posteingang in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 5bf3b07b04dc9495
---
## Was gelesen wird

Die Unterhaltungen, an denen du beteiligt bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage gelesen, danach alle neuen Nachrichten. The Machine tritt niemals selbst einem Channel bei und öffnet auch keine Unterhaltung. Ein wenig aktiver Channel wird etwa einmal am Tag gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Ältere Nachrichten aus etwa einem Jahr werden später nach und nach als [Verlauf](history.md) geladen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, niemals mit einer Slack-ID. Wer kein Slack-Konto mehr hat, wird als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Erst wenn du **Senden** drückst, wird die Nachricht verschickt. Mit der Eingabetaste fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird niemand benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du kein Mitglied mehr bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, von der eine Aufgabe stammt, wird im Thread dieser Nachricht gesendet. Der Entwurf ist mit **Im Thread** gekennzeichnet und wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Mit **Mit Slack anmelden** kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf drückst. Bei einer Slack-Anmeldung, die vor der Einführung von Reaktionen eingerichtet wurde, gibt es keine Reaktionsschaltfläche. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde Slack erneut, wenn du Reaktionen verwenden möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## Was gespeichert wird

Die gelesenen Inhalte bleiben auf deiner Machine, bis du sie oder die Machine löschst. Der Hosting-Dienst speichert weder Kopien deiner Nachrichten noch Slack-Anmeldedaten. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb siehst du jede Nachricht, bevor sie gesendet wird.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du zuerst dein Konto auf themachine.computer damit koppeln.
2. Neue Nachrichten und Direktnachrichten werden zuerst geladen: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack lässt Apps etwa eine Unterhaltung pro Minute lesen. Deshalb werden ältere Nachrichten über mehrere Stunden verteilt geladen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen**, dann **Chat**, und drücke **Mit Slack anmelden**. Melde dich im selben Workspace mit demselben Slack-Nutzer an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung trennen

- Im Dashboard: Wähle **Verbindungen**, öffne Slack und dann **Details** und **Trennen**. Bereits geladene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben **Entfernen** drücken.

## In Slack deinstallieren

Wenn du dich mit Slack angemeldet hast, öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Das Lesen wird sofort beendet und du wirst aufgefordert, dich erneut anzumelden. Bereits geladene Inhalte bleiben erhalten. Bei einer Verbindung über Maton entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann auch eine der beiden Apps unter „Apps verwalten“ aus dem Workspace entfernen.
