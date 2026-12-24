---
title: Microsoft Teams
area: connections
summary: Teams-Chats, Besprechungschats und Besprechungsnotizen für ein Geschäfts- oder Schulkonto. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## Was sie liest

Deine Einzel-, Gruppen- und Besprechungschats in Teams: beim Verbinden die Nachrichten der letzten 7 Tage, danach alle paar Minuten neue Nachrichten. Etwa ein Jahr ältere Chats und mit Zustimmung deines Admins auch Kanalunterhaltungen werden später nach und nach als [Verlauf](history.md) eingelesen, ohne den Ablauf zu unterbrechen.

Mit Zustimmung deines Admins liest sie außerdem:

- Kanalunterhaltungen in deinen Teams.
- Transkripte von Besprechungen, die du organisiert hast.
- Besprechungsnotizen und Aufgaben von Copilot, wenn du eine Microsoft 365 Copilot-Lizenz hast.

Jedes Transkript und jeder Satz Besprechungsnotizen wird dem jeweiligen Termin in deinem Kalender zugeordnet und mit **Aus Teams** gekennzeichnet. Auch ohne sie ist der Besprechungschat weiterhin verfügbar.

Bots, Apps und Systemnachrichten werden ausgelassen.

## Was sie kann

In einem Einzel-, Gruppen- oder Besprechungschat antworten, aus dem eine Aufgabe stammt. The Machine verfasst den Antwortentwurf. Er wird erst gesendet, nachdem du ihn geprüft und auf **Jetzt senden** gedrückt hast. Die Antwort wird in deinem Namen und in diesem Chat gesendet. The Machine beginnt nie einen neuen Chat.

In Kanälen postet sie nicht. Um in einer Kanalunterhaltung zu antworten, öffne sie mit **In Teams öffnen**.

In Chats, in denen deine Teams-Verbindung Antworten senden kann, kannst du Reaktionen senden und zurücknehmen. Für Kanalnachrichten gibt es keine Auswahl für Reaktionen, weil die Verbindung dort keine Berechtigung zum Senden hat.

## Was sie dafür braucht

Microsoft bittet um die Erlaubnis, The Machine deine Chats und dein Profil lesen und in deinem Namen Chatnachrichten senden zu lassen. Dafür ist keine Admin-Freigabe nötig.

Wenn du Teams verbunden hast, bevor die Verbindung Antworten senden konnte, steht auf der Karte **Zum Senden von Antworten neu verbinden.** Drücke auf **Neu verbinden** und stimme erneut zu. Bis dahin bleibt der Entwurf für dich zum Senden in Teams bereit.

Für Kanäle, Transkripte und Copilot-Notizen muss der Admin deiner Organisation einmalig zustimmen. Bis dahin steht auf der Teams-Karte, was sie noch nicht lesen kann und warum.

Die Verbindung funktioniert nur mit einem Microsoft-Konto für Arbeit oder Schule. Bei persönlichen Konten gibt es keine Teams-Chats, die sie auf diese Weise lesen kann.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen** und dann **Chat** für **Microsoft Teams** oder **Meetings** für **Teams-Meetings**. Für beide wird dieselbe Anmeldung verwendet.
2. Drücke auf **Mit Microsoft anmelden** und stimme zu. Danach bist du wieder im Dashboard.
3. Für Kanäle und Besprechungsnotizen schick deinem Admin den Link, der auf der Anmeldeseite angezeigt wird. Sobald die Freigabe erteilt wurde, verbinde Teams erneut.

Während der Einrichtung gibt es auf der Einrichtungsseite auch **Microsoft Teams verbinden**.

Auf deinem eigenen Computer, sobald sie [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **Chat** oder **Meetings**, wähle **Microsoft Teams** oder **Teams-Meetings** und drücke auf **Mit Microsoft anmelden**. Dort liest sie deine Chats und Besprechungschats. Kanäle und Besprechungsnotizen sind dort noch nicht verfügbar.

## Verbindung entfernen

Im Dashboard: Öffne unter **Verbindungen** Microsoft Teams und dann **Details**. Wähle **Trennen**. Auf einer gehosteten Machine öffnet **Entfernen ↗** die Einrichtungsseite. Drücke dort auf **Entfernen**. Bereits eingelesene Inhalte bleiben erhalten.

## Zugriff in Microsoft widerrufen

Öffne myapps.microsoft.com und entferne The Machine. Wenn Outlook mit derselben Adresse verbunden ist, wird auch diese Verbindung getrennt.
