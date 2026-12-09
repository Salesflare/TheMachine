---
title: Slack
area: connections
summary: Die Channels und Direktnachrichten, in denen du Mitglied bist. Sendet eine Direktnachricht erst, nachdem du sie freigegeben hast.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## Was gelesen wird

Die Unterhaltungen, in denen du Mitglied bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden die letzten 7 Tage, danach alle neuen Nachrichten. Die Machine tritt niemals selbst einem Channel bei und öffnet auch keine Unterhaltung. Ein stiller Channel wird etwa einmal am Tag gelesen. Wenn für eine Aufgabe die neuesten Nachrichten benötigt werden, liest die Machine sie sofort.

Etwa ein Jahr ältere Nachrichten kommen später nach und nach als [Verlauf](history.md) hinzu.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem App-Namen, niemals mit einer Slack-ID. Ist das Slack-Konto einer Person nicht mehr vorhanden, wird sie als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Eine Direktnachricht an eine Person, in deinem Namen und erst, nachdem du sie auf der Aufgabe freigegeben hast. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird im Thread dieser Nachricht gesendet, also in der Direktnachricht oder im Channel. Im Entwurf steht **Im Thread**. Die Machine startet niemals einen neuen Beitrag in einem Channel.

## Was gespeichert wird

Alles, was die Machine liest, bleibt auf deiner Machine, bis du es oder die Machine löschst. Der Hosting-Dienst speichert weder eine Kopie deiner Nachrichten noch eine Slack-Anmeldung. Kein KI-Modell wird mit deinen Slack-Daten trainiert. Die Machine nutzt KI, die Fehler machen kann. Deshalb siehst du jede Nachricht, bevor sie gesendet wird.

Wenn eine Nachricht eingeht, teilt Slack dem Hosting-Dienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Wähle **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du zuerst dein Konto auf themachine.computer damit verbinden.
2. Neue Nachrichten und Direktnachrichten werden zuerst abgerufen: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden daher über mehrere Stunden hinweg nachgeladen.

Oder verwende einen Maton-API-Schlüssel: Melde dich bei maton.ai an, verbinde dort Slack und kopiere deinen Maton-API-Schlüssel aus der Startseite. Öffne dann unter Slack **Oder einen Maton-API-Schlüssel verwenden** und füge den Schlüssel ein, oder führe auf deinem eigenen Computer `assistant connect slack` aus. Eine über Maton verbundene Slack-Integration funktioniert weiter wie bisher.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Slack auswählen und **Details** und dann **Trennen** wählen. Bereits übertragene Daten bleiben erhalten.
- Bei einer gehosteten Machine kannst du Slack auch über **Entfernen** neben Slack auf der Einrichtungsseite entfernen.

## Slack-App deinstallieren

Wenn du dich mit Slack angemeldet hast: Öffne in Slack auf der Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Die Machine liest sofort keine Nachrichten mehr und fordert dich auf, dich erneut anzumelden. Bereits übertragene Daten bleiben erhalten. Bei einer Verbindung über Maton: Entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann beide Apps ebenfalls über „Apps verwalten“ aus dem Workspace entfernen.
