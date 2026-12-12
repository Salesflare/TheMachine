---
title: Slack
area: connections
summary: Lies Slack-Unterhaltungen mit, an denen du teilnimmst, und sende aus dem Posteingang Nachrichten in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: d84a4dd3068f6f84
---
## Was gelesen wird

Unterhaltungen, an denen du teilnimmst: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage gelesen, danach alle neuen Nachrichten. The Machine tritt nie selbst einem Channel bei und öffnet auch keine Unterhaltung. Ein ruhiger Channel wird etwa einmal am Tag gelesen. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Etwa ein Jahr ältere Nachrichten kommen später nach und nach als [Verlauf](history.md) hinzu.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, nie mit einer Slack-ID. Ist das Slack-Konto einer Person nicht mehr vorhanden, wird sie als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) einen Slack-Channel oder eine Gruppen-DM und schreibe in das Feld unten. Um auf eine bestimmte Nachricht zu antworten, bewege den Mauszeiger darüber und wähle **Im Thread antworten**. Auf dem Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet. Eine Antwort auf eine Nachricht, die bereits in einem Thread ist, bleibt in diesem Thread. Wähle **×**, um zum Channel zurückzukehren.

Erst wenn du **Senden** drückst, wird etwas verschickt. Mit der Eingabetaste fügst du eine neue Zeile hinzu. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du nicht mehr Mitglied bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin eine Direktnachricht an eine Person als Entwurf erstellen. Eine Antwort auf die Slack-Nachricht, von der eine Aufgabe stammt, wird im Thread dieser Nachricht gesendet. Der Entwurf ist mit **Im Thread** gekennzeichnet und wartet auf deine Freigabe.

Slack-Reaktionen werden an der Nachricht angezeigt. Reaktionen kannst du nur mit einer bestehenden Slack-Anmeldung senden oder zurücknehmen, die bereits die Berechtigung hat, Reaktionen zu schreiben. Bei der Standardverbindung wird diese Berechtigung nicht angefragt.

## Was gespeichert wird

Alles, was The Machine liest, bleibt auf deiner Machine, bis du es oder deine Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch eine Slack-Anmeldung. Außerdem wird kein KI-Modell mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb siehst du jede Nachricht, bevor sie gesendet wird.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du zuerst dein Konto auf themachine.computer damit verbinden.
2. Neue Nachrichten und Direktnachrichten kommen zuerst an: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb über einige Stunden hinweg nachgeladen.

Oder verwende einen Maton-API-Schlüssel: Melde dich bei maton.ai an, verbinde dort Slack und kopiere deinen Maton-API-Schlüssel aus Home. Öffne dann unter Slack **Oder einen Maton-API-Schlüssel verwenden** und füge den Schlüssel ein, oder führe `assistant connect slack` auf deinem eigenen Computer aus. Eine über Maton verbundene Slack-Verbindung funktioniert weiter wie bisher.

## Verbindung entfernen

- Im Dashboard: Wähle **Verbindungen**, öffne Slack und wähle **Details** und dann **Trennen**. Bereits übertragene Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Slack auf **Entfernen** drücken.

## In Slack deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. The Machine liest dann sofort nichts mehr und fordert dich auf, dich erneut anzumelden. Bereits übertragene Daten bleiben erhalten. Wenn du Maton verwendest, entferne dort die Slack-Verbindung und lösche den Maton-API-Schlüssel, den du angegeben hast. Eine Slack-Adminperson kann beide Apps auch im Workspace unter „Apps verwalten“ entfernen.
