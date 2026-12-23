---
title: Microsoft Teams
area: connections
summary: Teams-Chats, Meeting-Chats und Meeting-Notizen für ein Geschäfts-, Schul- oder Unikonto. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## Was gelesen wird

Deine 1:1-, Gruppen- und Meeting-Chats in Teams: die letzten 7 Tage beim Verbinden, danach alle paar Minuten neue Nachrichten. Etwa ein Jahr ältere Chats sowie Kanal-Threads, sofern dein Admin zugestimmt hat, werden später nach und nach als [Verlauf](history.md) geladen, ohne den laufenden Betrieb aufzuhalten.

Mit Zustimmung deines Admins liest The Machine auch:

- Kanal-Threads in deinen Teams.
- Transkripte von Meetings, die du organisiert hast.
- Copilot-Meeting-Notizen und Aktionspunkte, wenn du eine Microsoft 365 Copilot-Lizenz hast.

Jedes Transkript und jeder Notizensatz wird dem jeweiligen Meeting in deinem Kalender zugeordnet und mit **Aus Teams** markiert. Auch ohne Transkript oder Notizen ist der Meeting-Chat weiterhin verfügbar.

Bots, Apps und Systemnachrichten werden ausgelassen.

## Was möglich ist

In einem 1:1-, Gruppen- oder Meeting-Chat antworten, aus dem eine Aufgabe stammt. The Machine entwirft die Antwort. Sie wird erst gesendet, nachdem du sie überprüft und auf **Jetzt senden** geklickt hast. Sie wird in deinem Namen und in diesem Chat gesendet. The Machine startet nie einen neuen Chat.

In Kanälen kann The Machine nichts posten. Um in einem Kanal-Thread zu antworten, öffne ihn über **In Teams öffnen**.

In Chats, in denen deine Teams-Verbindung Antworten senden darf, kannst du Reaktionen senden und entfernen. Für Kanalnachrichten gibt es keine Reaktionsauswahl, da die Verbindung dort keine Berechtigung zum Senden hat.

## Welche Berechtigungen nötig sind

Microsoft bittet dich, The Machine den Zugriff auf deine Chats und dein Profil zu erlauben und Chatnachrichten in deinem Namen zu senden. Dafür ist keine Admin-Freigabe nötig.

Wenn du Teams verbunden hast, bevor The Machine Antworten senden konnte, steht auf der Teams-Karte **Neu verbinden, um Antworten zu senden.** Klicke auf **Neu verbinden** und stimme erneut zu. Bis dahin bleibt der Entwurf für dich zum Senden in Teams erhalten.

Für Kanäle, Transkripte und Copilot-Notizen muss der Admin deiner Organisation einmalig zustimmen. Bis dahin steht auf der Teams-Karte, was The Machine noch nicht lesen kann und warum.

The Machine funktioniert nur mit einem Microsoft-Geschäfts- oder Schulkonto. Bei persönlichen Konten gibt es keine Teams-Chats, die auf diese Weise gelesen werden können.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen** und dann **Chat** für **Microsoft Teams** oder **Meetings** für **Teams-Meetings**. Für beide wird dieselbe Anmeldung verwendet.
2. Klicke auf **Mit Microsoft anmelden** und stimme zu. Danach bist du wieder im Dashboard.
3. Für Kanäle und Meeting-Notizen schick deinem Admin den Link, der auf der Anmeldeseite angezeigt wird. Sobald die Freigabe erfolgt ist, verbinde Teams erneut.

Während der Einrichtung findest du auf der Einrichtungsseite auch **Microsoft Teams verbinden**.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt](friends.md#a-machine-on-your-own-computer) hast: Öffne **Verbindungen** und dann **Chat** oder **Meetings**, wähle **Microsoft Teams** oder **Teams-Meetings** und klicke auf **Mit Microsoft anmelden**. Dort liest The Machine deine Chats und Meeting-Chats. Kanäle und Meeting-Notizen sind dort noch nicht verfügbar.

## Verbindung entfernen

Im Dashboard: Öffne unter **Verbindungen** Microsoft Teams, wähle **Details** und dann **Trennen**. Bereits importierte Inhalte bleiben erhalten.

## Zugriff in Microsoft widerrufen

Öffne myapps.microsoft.com und entferne The Machine. Wenn Outlook mit derselben Adresse verbunden ist, wird die Verbindung dort ebenfalls getrennt.
