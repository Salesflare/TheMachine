---
title: Microsoft Teams
area: connections
summary: Teams-Chats, Meeting-Chats und Meeting-Notizen für ein Geschäfts- oder Schulkonto. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## Was gelesen wird

Deine 1:1-, Gruppen- und Meeting-Chats in Teams: die letzten 7 Tage beim Verbinden, danach alle paar Minuten neue Nachrichten. Etwa ein Jahr älterer Chats und, mit Zustimmung deines Admins, Kanal-Threads werden später nach und nach als [Verlauf](history.md) importiert, ohne andere Abläufe aufzuhalten.

Mit Zustimmung deines Admins werden außerdem gelesen:

- Kanal-Threads in deinen Teams.
- Transkripte von Meetings, die du organisiert hast.
- Meeting-Notizen und Aufgaben von Copilot, wenn du eine Microsoft 365 Copilot-Lizenz hast.

Jedes Transkript und jeder Notizensatz wird dem zugehörigen Meeting in deinem Kalender hinzugefügt und mit **Aus Teams** gekennzeichnet. Auch ohne Transkript oder Notizen bleibt der Meeting-Chat verfügbar.

Bots, Apps und Systemnachrichten werden ausgelassen.

## Was möglich ist

Auf eine Aufgabe kannst du in dem 1:1-, Gruppen- oder Meeting-Chat antworten, aus dem sie stammt. The Machine entwirft die Antwort. Sie wird erst gesendet, wenn du sie prüfst und auf **Jetzt senden** drückst. Die Antwort erscheint von dir in diesem Chat. The Machine beginnt nie einen neuen Chat.

In Kanälen wird nichts gepostet. Um in einem Kanal-Thread zu antworten, öffne ihn mit **In Teams öffnen**.

Du kannst in Chats, in denen deine Teams-Verbindung Antworten senden kann, auf Nachrichten reagieren und Reaktionen zurücknehmen. Für Kanalnachrichten gibt es keine Auswahl, da die Verbindung keine Berechtigung hat, dort etwas zu senden.

## Welche Berechtigungen erforderlich sind

Microsoft fragt, ob The Machine deine Chats und dein Profil lesen und Chatnachrichten in deinem Namen senden darf. Dafür ist keine Admin-Freigabe nötig.

Wenn du Teams verbunden hast, bevor The Machine Antworten senden konnte, steht auf der Teams-Karte **Erneut verbinden, um Antworten zu senden.** Drücke **Neu verbinden** und erteile die Freigabe noch einmal. Bis dahin bleibt der Entwurf gespeichert, damit du ihn in Teams senden kannst.

Für Kanäle, Transkripte und Copilot-Notizen muss dein Organisationsadmin einmalig die Freigabe erteilen. Bis dahin zeigt die Teams-Karte an, was noch nicht gelesen werden kann und warum.

Die Verbindung funktioniert nur mit einem Microsoft-Geschäfts- oder Schulkonto. Persönliche Konten enthalten keine Teams-Chats, die auf diese Weise gelesen werden können.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen** und dann **Chat** für **Microsoft Teams** oder **Meetings** für **Teams-Meetings**. Für beides verwendest du dieselben Anmeldedaten.
2. Drücke **Mit Microsoft anmelden** und erteile die Freigabe. Danach kehrst du zum Dashboard zurück.
3. Schicke deinem Admin für Kanäle und Meeting-Notizen den Link, der auf der Anmeldeseite angezeigt wird. Sobald die Freigabe erteilt wurde, verbinde Teams noch einmal.

Während der Einrichtung findest du auf der Einrichtungsseite auch **Microsoft Teams verbinden**.

Auf deinem eigenen Computer, nachdem er [mit deinem Konto gekoppelt wurde](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen** und dann **Chat** oder **Meetings**, wähle **Microsoft Teams** oder **Teams-Meetings** und drücke **Mit Microsoft anmelden**. Dort liest The Machine deine Chats und Meeting-Chats. Kanäle und Meeting-Notizen sind dort noch nicht verfügbar.

## Verbindung trennen

Im Dashboard: Öffne unter **Verbindungen** Microsoft Teams, wähle **Details** und dann **Trennen**. Bereits importierte Inhalte bleiben erhalten.

## Berechtigung bei Microsoft widerrufen

Öffne myapps.microsoft.com und entferne The Machine. Wenn Outlook mit derselben Adresse verbunden ist, wird auch diese Verbindung getrennt.
