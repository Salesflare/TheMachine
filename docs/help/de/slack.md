---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen mit, an denen du teilnimmst, und sende im Posteingang Nachrichten in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 0518bc059832e45b
---
## Was gelesen wird

Die Unterhaltungen, an denen du teilnimmst: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage gelesen, danach alle neuen Nachrichten. The Machine tritt niemals selbst einem Channel bei und öffnet auch keine Unterhaltung. Ein ruhiger Channel wird etwa einmal am Tag gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Etwa ein Jahr älterer Nachrichten wird später nach und nach als [Verlauf](history.md) geladen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, niemals mit einer Slack-ID. Bei Personen, deren Slack-Konto gelöscht wurde, wird angezeigt, dass sie ehemalige Slack-Nutzer sind.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Es wird nichts gesendet, bevor du **Senden** drückst. Mit der Eingabetaste fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du kein Mitglied mehr bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, von der eine Aufgabe stammt, wird im Thread dieser Nachricht gesendet. Im Entwurf steht **Im Thread**. Er wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Wenn du **Mit Slack anmelden** verwendest, kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf drückst. Bei einer Anmeldung, die vor der Einführung von Reaktionen erfolgt ist, gibt es keine Schaltfläche zum Reagieren. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde die App erneut, wenn du Reaktionen verwenden möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## Was gespeichert wird

Alles, was gelesen wird, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hostingdienst speichert weder eine Kopie deiner Nachrichten noch eine Slack-Anmeldung. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb wird nichts ohne deine Freigabe gesendet.

Wenn eine Nachricht eingeht, teilt Slack dem Hostingdienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Hostingdienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du zuerst dein Konto unter themachine.computer damit verknüpfen.
2. Neue Nachrichten und Direktnachrichten werden zuerst geladen: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb über mehrere Stunden hinweg geladen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen** und dann **Chat**, und drücke **Mit Slack anmelden**. Melde dich im selben Workspace als derselbe Slack-Nutzer an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Entfernen

- Im Dashboard: Öffne unter **Verbindungen** Slack, wähle **Details** und dann **Trennen**. Bereits geladene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du Slack auch auf deiner Einrichtungsseite über **Entfernen** daneben entfernen.

## Slack deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Die App liest sofort keine Nachrichten mehr und fordert dich auf, dich erneut anzumelden. Bereits geladene Inhalte bleiben erhalten. Wenn du Maton verwendest: Entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann eine der beiden Apps ebenfalls unter „Apps verwalten“ aus dem Workspace entfernen.
