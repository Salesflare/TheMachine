---
title: Google Search Console
area: connections
summary: So schneiden deine Websites in der Google-Suche ab, mit Google Search Console. Der Zugriff ist nur lesend.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## Was gelesen wird

Für jede Website, der du folgst: Klicks, Impressionen, Klickrate und durchschnittliche Position pro Tag. Beim Verbinden werden die letzten 30 Tage geladen, danach kommen täglich die neuen Daten hinzu. Google braucht zwei bis drei Tage, bis die Daten für einen Tag vollständig sind. Deshalb sind die neuesten Zahlen ein paar Tage alt.

Jeden Tag wird außerdem eine Übersicht der letzten 28 Tage aktualisiert: wie sie im Vergleich zu den vorherigen 28 Tagen abschneiden, deine häufigsten Suchanfragen und Seiten sowie die, die deutlich Klicks dazugewonnen oder verloren haben. Google lässt seltene Suchanfragen weg, deshalb ergeben die Suchanfragen zusammen weniger als deine Gesamtzahl.

Frag im Chat nach diesen Zahlen oder such unter „Suche“ danach. Sie werden nie zu Aufgaben.

## Was es kann

In Search Console kann es nichts tun. Es liest nur Daten und ändert nie deine Websites, Sitemaps oder Nutzer.

## Welche Berechtigungen es braucht

Die Berechtigung, Search-Console-Daten in dem Google-Konto anzusehen, das du auswählst. Dafür musst du dich separat anmelden. Was dieses Konto hier bereits nutzt, zum Beispiel Mail und Kalender, bleibt unverändert.

Es funktioniert auf einer Machine auf deinem eigenen Computer, sobald du dort Gmail oder Google Calendar mit deiner eigenen Google-App verbunden hast. Auf von uns gehosteten Machines ist es noch nicht verfügbar.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, **Statistiken** und Google Search Console. Auf deinem eigenen Computer macht `assistant connect search_console` dasselbe.
2. Lass **Arbeit** ausgewählt oder wähle **Privat** und drücke **Verbinden**.
3. Wähle das Google-Konto aus, mit dem du Search Console öffnest, und erlaube den Zugriff auf der Google-Seite.
4. Wähle deine Websites aus. Wenn Search Console eine ganze Domain enthält, gehören die einzelnen Adressen dazu und werden nicht aufgeführt.

Wenn angezeigt wird, dass die Search Console API in deinem Google Cloud-Projekt deaktiviert ist, drücke dort **Google Cloud öffnen**. Melde dich mit dem Konto an, mit dem du deine Google-App erstellt hast, drücke **Aktivieren** und warte eine Minute. Drücke dann **Erneut versuchen**. Wenn Google die Anmeldung später beendet, wirst du in Search Console unter **Verbindungen** aufgefordert, dich erneut anzumelden.

Um weitere Websites zu verfolgen, öffne Search Console unter **Verbindungen**, **Details** und drücke **Neu verbinden**.

## Entfernen

Öffne im Dashboard **Verbindungen**, dann Search Console und **Details**, und drücke **Trennen**. Die Anmeldung wird von deiner Machine entfernt. Bereits übernommene Daten bleiben erhalten.
