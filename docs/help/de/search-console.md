---
title: Google Search Console
area: connections
summary: So schneiden deine Websites in der Google-Suche ab, mit Google Search Console. Die Verbindung liest nur.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: 74fa8cfe6952f7c2
---
## Was sie liest

Für jede Website, der du folgst: Klicks, Impressionen, Klickrate und durchschnittliche Position pro Tag. Beim Verbinden die letzten 30 Tage, danach jeden neuen Tag. Google braucht zwei bis drei Tage, bis die Daten für einen Tag vollständig sind. Die neuesten Zahlen sind deshalb einige Tage alt.

Mit jedem neuen Tag wird auch eine Übersicht der letzten 28 Tage aktualisiert: wie sie im Vergleich zu den 28 Tagen davor abschneiden, deine häufigsten Suchanfragen und Seiten sowie die, die deutlich mehr oder weniger Klicks bekommen haben. Google lässt seltene Suchanfragen weg, daher ergeben die Suchanfragen zusammen weniger als die Gesamtzahl.

Frag im Chat nach diesen Zahlen oder finde sie in der Suche. Sie erstellen keine Aufgaben.

## Was sie kann

In Search Console kann sie nichts tun. Sie liest nur und ändert niemals deine Websites, Sitemaps oder Nutzer.

## Welche Berechtigungen sie braucht

Die Berechtigung, Search-Console-Daten über das Google-Konto anzusehen, das du auswählst. Dafür meldest du dich separat an. Was dieses Konto hier bereits nutzt, etwa E-Mail und Kalender, bleibt unverändert.

Auf deinem eigenen Computer verwendet sie deine eigene Google-App, wenn Gmail oder Google Calendar damit verbunden ist. Andernfalls läuft die Anmeldung auch auf von uns gehosteten Machines über **Mit Google anmelden**.

## Verbinden

1. Im Dashboard: **Verbindungen**, **Statistiken**, Google Search Console. Auf deinem eigenen Computer erledigt `assistant connect search_console` dasselbe.
2. Lass **Arbeit** ausgewählt oder wähle **Privat**, und klicke auf **Verbinden**.
3. Wähle das Google-Konto aus, mit dem du Search Console öffnest, klicke auf **Google öffnen** und erlaube dort den Zugriff. Bei **Mit Google anmelden** wählst du das Konto auf der Google-Seite aus.
4. Wähle die Websites aus, denen du folgen möchtest, beliebig viele, und klicke auf **Folgen**. Websites mit Klicks in den letzten 28 Tagen sind bereits ausgewählt. Gibt es nur eine Website, wird ihr sofort gefolgt.

Eine **Domain-Property** umfasst eine ganze Domain mit allen zugehörigen Adressen. Ein **URL-Präfix** umfasst nur Adressen, die mit genau dieser Adresse beginnen. Eine Adresse innerhalb einer Domain in deiner Liste steht darunter und ist nicht ausgewählt: Die Zahlen der Domain enthalten ihre Besuche bereits. Wähle sie ebenfalls aus, wenn du sie auch einzeln sehen möchtest. Für jede Adresse werden eigene Zahlen erfasst. Addiere sie also nicht.

Bei **Mit Google anmelden** kehrst du automatisch zurück und die Liste der Websites wird geöffnet. Hast du sie geschlossen? Unter **Verbindungen** findest du bei Search Console **Websites wählen**. Daten werden erst abgerufen, wenn du Websites ausgewählt hast.

Mit deiner eigenen Google-App erledigst du das in der App von The Machine, auf deinem Handy oder Computer: Sobald du den Zugriff erlaubt hast, geht es automatisch weiter. Das gilt auch für einen Browser auf dem Computer der Machine.

Öffne in einem anderen Browser **In der App von The Machine öffnen**: Die Einrichtung läuft dort weiter und die Seite, die du verlassen hast, wird automatisch geöffnet. Keine App auf diesem Gerät? Klicke auf **App herunterladen** oder **Stattdessen eine Adresse einfügen**: Erlaube den Zugriff, kopiere dann die Adresse der Seite, die sich nicht öffnet, und füge sie im Dashboard ein.

Hast du die Google-Seite geschlossen oder bist du erst später zurückgekommen? Die Einrichtung ist noch offen: Klicke auf **Google noch einmal öffnen**.

Wenn angezeigt wird, dass die Search Console API in deinem Google Cloud-Projekt deaktiviert ist, klicke dort auf **Google Cloud öffnen**. Melde dich mit dem Konto an, mit dem du deine Google-App erstellt hast. Klicke auf **Aktivieren**, warte eine Minute und klicke dann auf **Erneut versuchen**. Wenn Google die Anmeldung später beendet, fordert dich Search Console unter **Verbindungen** auf, dich erneut anzumelden.

Ist deine Website neu in Search Console? Es kann ein paar Tage dauern, bis Google Zahlen anzeigt. Auf der Karte steht das, und die Zahlen werden automatisch geladen.

## Websites ändern

Öffne Search Console unter „**Verbindungen**“ und „**Details**“ und klicke neben „**Websites**“ auf „**Ändern**“. Du musst dich nicht erneut anmelden. Für eine Website, die du abwählst, werden keine neuen Daten mehr erfasst. Die vorhandenen Daten bleiben erhalten. Mit „**Neu verbinden**“ meldest du dich nur erneut an.

## Entfernen

Im Dashboard: **Verbindungen**, öffne Search Console und wähle **Details**. Klicke dann auf **Trennen**. Die Anmeldung wird von deiner Machine entfernt. Bereits importierte Daten bleiben erhalten.
