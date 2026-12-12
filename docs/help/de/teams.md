---
title: Microsoft Teams
area: connections
summary: Teams-Chats, Besprechungs-Chats und Besprechungsnotizen für ein Geschäfts- oder Schulkonto. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## Was gelesen wird

Deine Einzel-, Gruppen- und Besprechungs-Chats in Teams: die letzten 7 Tage beim Verbinden, danach neue Nachrichten alle paar Minuten. Etwa ein Jahr ältere Chats sowie Kanal-Threads werden mit Zustimmung deiner Admins später nach und nach als [Verlauf](history.md) importiert, ohne andere Vorgänge aufzuhalten.

Mit Zustimmung deiner Admins liest The Machine außerdem:

- Kanal-Threads in deinen Teams.
- Transkripte von Besprechungen, die du organisiert hast.
- Copilots Besprechungsnotizen und Aufgaben, wenn du eine Microsoft 365 Copilot-Lizenz hast.

Jedes Transkript und jeder Notizensatz wird der zugehörigen Besprechung in deinem Kalender zugeordnet und mit **Aus Teams** markiert. Auch ohne Transkript oder Notizen bleibt der Besprechungs-Chat verfügbar.

Bots, Apps und Systemnachrichten werden ausgelassen.

## Was damit möglich ist

Aufgaben in einem Einzel-, Gruppen- oder Besprechungs-Chat beantworten, aus dem sie stammen. The Machine entwirft die Antwort. Sie wird erst gesendet, wenn du sie überprüft und auf **Jetzt senden** gedrückt hast. Sie wird von dir und in diesem Chat gesendet. The Machine beginnt nie einen neuen Chat.

In Kanälen kann The Machine nicht posten. Um in einem Kanal-Thread zu antworten, öffne ihn mit **In Teams öffnen**.

In Chats, in denen deine Teams-Verbindung Antworten senden kann, kannst du Reaktionen hinzufügen und entfernen. Bei Kanalnachrichten gibt es keine Reaktionsauswahl, weil die Verbindung dort keine Berechtigung zum Senden hat.

## Welche Berechtigungen nötig sind

Microsoft bittet dich, The Machine das Lesen deiner Chats und deines Profils sowie das Senden von Chatnachrichten in deinem Namen zu erlauben. Dafür ist keine Admin-Freigabe nötig.

Wenn du Teams verbunden hast, bevor die Verbindung Antworten senden konnte, steht auf der Teams-Karte **Erneut verbinden, um Antworten zu senden.** Drücke **Neu verbinden** und stimme erneut zu. Bis dahin bleibt der Entwurf für dich zum Senden in Teams verfügbar.

Für Kanäle, Transkripte und Copilot-Notizen muss der Admin deiner Organisation einmalig die Freigabe erteilen. Bis dahin steht auf der Teams-Karte, was noch nicht gelesen werden kann und warum.

The Machine funktioniert nur mit einem Microsoft-Geschäfts- oder Schulkonto. Bei privaten Konten gibt es keine Teams-Chats, die auf diese Weise gelesen werden können.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen** und dann **Chat** für **Microsoft Teams** oder **Meetings** für **Teams-Meetings**. Für beide Optionen meldest du dich auf dieselbe Weise an.
2. Drücke **Mit Microsoft anmelden** und stimme zu. Danach bist du wieder im Dashboard.
3. Schicke deinem Admin für Kanäle und Besprechungsnotizen den Link, der auf der Anmeldeseite angezeigt wird. Sobald die Freigabe erteilt ist, verbinde Teams erneut.

Während der Einrichtung findest du auf der Einrichtungsseite auch **Microsoft Teams verbinden**.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen** und dann **Chat** oder **Meetings**, wähle **Microsoft Teams** oder **Teams-Meetings** und drücke **Mit Microsoft anmelden**. Dort liest The Machine deine Chats und Besprechungs-Chats. Kanäle und Besprechungsnotizen sind dort noch nicht verfügbar.

## Verbindung entfernen

Im Dashboard: Öffne unter **Verbindungen** Microsoft Teams, dann **Details** und anschließend **Trennen**. Bereits importierte Inhalte bleiben erhalten.

## Zugriff bei Microsoft widerrufen

Öffne myapps.microsoft.com und entferne The Machine. Wenn Outlook mit derselben Adresse verbunden ist, wird auch diese Verbindung getrennt.
