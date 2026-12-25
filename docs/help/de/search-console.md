---
title: Google Search Console
area: connections
summary: So schneiden deine Websites in der Google-Suche ab, mit Google Search Console. Sie liest nur.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: a7ca5d96adecf19f
---
## Was sie liest

Für jede Website, der du folgst: Klicks, Impressionen, Klickrate und durchschnittliche Position pro Tag. Beim Verbinden die letzten 30 Tage, danach jeden neuen Tag. Google braucht zwei bis drei Tage, bis die Daten für einen Tag vollständig sind. Die neuesten Zahlen sind deshalb einige Tage alt.

Mit jedem neuen Tag wird auch eine Übersicht der letzten 28 Tage aktualisiert: wie sie im Vergleich zu den 28 Tagen davor abschneiden, deine häufigsten Suchanfragen und Seiten sowie die, die deutlich mehr oder weniger Klicks bekommen haben. Google lässt seltene Suchanfragen weg, daher ergeben die Suchanfragen zusammen weniger als die Gesamtzahl.

Frag im Chat nach diesen Zahlen oder finde sie in der Suche. Sie erstellen keine Aufgaben.

## Was sie kann

In Search Console kann sie nichts tun. Sie liest nur und ändert niemals deine Websites, Sitemaps oder Nutzer.

## Welche Berechtigungen sie braucht

Die Berechtigung, Search-Console-Daten über das Google-Konto anzusehen, das du auswählst. Dafür meldest du dich separat an. Was dieses Konto hier bereits nutzt, etwa E-Mail und Kalender, bleibt unverändert.

Sie funktioniert auf einer Machine auf deinem eigenen Computer, sobald Gmail oder Google Calendar dort mit deiner eigenen Google-App verbunden ist. Auf von uns gehosteten Machines ist sie noch nicht verfügbar.

## Verbinden

1. Im Dashboard: **Verbindungen**, **Statistiken**, Google Search Console. Auf deinem eigenen Computer erledigt `assistant connect search_console` dasselbe.
2. Lass **Arbeit** ausgewählt oder wähle **Privat**, und klicke auf **Verbinden**.
3. Wähle das Google-Konto aus, mit dem du Search Console öffnest. Klicke auf **Google öffnen** und erlaube den Zugriff.
4. Wähle deine Websites aus. Wenn Search Console eine ganze Domain enthält, gehören ihre einzelnen Adressen dazu und werden nicht aufgeführt.

In einem Browser auf dem Computer deiner Machine wird die Verbindung automatisch hergestellt, sobald du den Zugriff erlaubt hast. Auf deinem Handy oder einem anderen Computer landest du im Browser auf einer Seite, die sich nicht öffnen lässt. Das ist richtig: Kopiere die Adresse dieser Seite, kehre zum Dashboard zurück und klicke auf **Einfügen**. Hast du die Google-Seite geschlossen oder bist du zu spät zurückgekommen? Die Einrichtung ist noch offen: Klicke auf **Google noch einmal öffnen**.

Wenn angezeigt wird, dass die Search Console API in deinem Google Cloud-Projekt deaktiviert ist, klicke dort auf **Google Cloud öffnen**. Melde dich mit dem Konto an, mit dem du deine Google-App erstellt hast. Klicke auf **Aktivieren**, warte eine Minute und klicke dann auf **Erneut versuchen**. Wenn Google die Anmeldung später beendet, fordert dich Search Console unter **Verbindungen** auf, dich erneut anzumelden.

Um anderen Websites zu folgen, öffne Search Console unter **Verbindungen**, dann **Details**, und klicke auf **Neu verbinden**.

## Entfernen

Im Dashboard: **Verbindungen**, öffne Search Console und wähle **Details**. Klicke dann auf **Trennen**. Die Anmeldung wird von deiner Machine entfernt. Bereits importierte Daten bleiben erhalten.
