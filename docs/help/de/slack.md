---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen mit, an denen du beteiligt bist, und sende im Posteingang Nachrichten in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c17781ad2df3d670
---
## Was gelesen wird

Unterhaltungen, an denen du beteiligt bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage eingelesen, danach alle neuen Nachrichten. The Machine tritt nie selbst einem Channel bei und öffnet keine Unterhaltung. Ein ruhiger Channel wird etwa einmal täglich gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Ältere Nachrichten aus etwa einem Jahr kommen später nach und nach als [Verlauf](history.md) dazu.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, nie mit einer Slack-ID. Wird ein Slack-Konto gelöscht, wird die Person als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Es wird nichts gesendet, bis du **Senden** drückst. Mit Enter fügst du eine neue Zeile ein. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du nicht mehr Mitglied bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird im Thread dieser Nachricht gesendet. Der Entwurf ist mit **Im Thread** gekennzeichnet und wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Mit **Mit Slack anmelden** kannst du im Dashboard deine eigenen Reaktionen hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du sie anklickst. Bei einer Anmeldung, die vor dem Hinzufügen von Reaktionen erfolgt ist, gibt es keine Reaktionsschaltfläche. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde dich erneut, wenn du Reaktionen hinzufügen möchtest. Über einen Maton-API-Schlüssel kann Slack keine Reaktionen senden.

## The Machine in Slack

Wenn The Machine in deinem Team verfügbar ist, erwähne The Machine in Slack oder schreibe ihr. Deine eigene Machine antwortet. Unter **Verbindungen**, **Chat**, **The Machine in Slack** siehst du, in welchen Workspaces sie ist. Der Inhaber oder ein Admin einer Work Fleet kann dort **Zu Slack hinzufügen** drücken. Deine Kontoseite öffnet sich im Browser. Erlaube den Zugriff anschließend in Slack. Während der Testphase ist die Funktion für einige Teams verfügbar.

## Was gespeichert bleibt

Alles, was The Machine liest, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hostingdienst speichert weder eine Kopie deiner Nachrichten noch eine Slack-Anmeldung. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine verwendet KI, die Fehler machen kann. Deshalb wird nichts ohne deine Freigabe gesendet.

Wenn eine Nachricht eingeht, teilt Slack dem Hostingdienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du zuerst deine Machine mit deinem Konto auf themachine.computer koppeln.
2. Neue Nachrichten und Direktnachrichten kommen zuerst an: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb erst nach und nach über mehrere Stunden eingelesen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen**, dann **Chat**, und drücke **Mit Slack anmelden**. Melde dich im selben Workspace als derselbe Slack-Nutzer an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Slack und wähle **Details**, dann **Trennen**. Bereits importierte Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben **Entfernen** drücken.

## Slack-App deinstallieren

Wenn du mit Slack angemeldet bist: Öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Die Nachrichten werden sofort nicht mehr gelesen. Du wirst aufgefordert, dich erneut anzumelden. Bereits importierte Inhalte bleiben erhalten. Bei einer Verbindung über Maton entfernst du die Slack-Verbindung in Maton und löschst den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann unter „Apps verwalten“ auch eine der beiden Apps aus dem Workspace entfernen.
