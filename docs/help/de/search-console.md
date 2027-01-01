---
title: Google Search Console
area: connections
summary: So schneiden deine Websites in der Google-Suche ab, mit Google Search Console. Die Verbindung liest nur.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: bb720ee1c56fd8ce
---
## Was sie liest

Für jede Website, der du folgst: Klicks, Impressionen, Klickrate und durchschnittliche Position pro Tag. Beim Verbinden die letzten 30 Tage, danach jeden neuen Tag. Google braucht zwei bis drei Tage, bis die Daten für einen Tag vollständig sind. Die neuesten Zahlen sind deshalb einige Tage alt.

Mit jedem neuen Tag wird auch eine Übersicht der letzten 28 Tage aktualisiert: wie sie im Vergleich zu den 28 Tagen davor abschneiden, deine häufigsten Suchanfragen und Seiten sowie die, die deutlich mehr oder weniger Klicks bekommen haben. Google lässt seltene Suchanfragen weg, daher ergeben die Suchanfragen zusammen weniger als die Gesamtzahl.

Frag im Chat nach diesen Zahlen oder finde sie in der Suche. Sie erstellen keine Aufgaben.

## Was sie kann

In Search Console kann sie nichts tun. Sie liest nur und ändert niemals deine Websites, Sitemaps oder Nutzer.

## Welche Berechtigungen sie braucht

Die Berechtigung, Search-Console-Daten über das Google-Konto anzusehen, das du auswählst. Dafür meldest du dich separat an. Was dieses Konto hier bereits nutzt, etwa E-Mail und Kalender, bleibt unverändert.

Das ist **Mit Google anmelden**. So funktioniert es auf von uns gehosteten Machines und auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer). Du kommst automatisch zurück. Ein Computer, der nicht gekoppelt ist, verwendet deine eigene Google-App.

## Verbinden

1. Öffne im Dashboard **Verbindungen** > **Statistiken** > Google Search Console.
2. Klicke auf **Mit Google anmelden**, wähle das Google-Konto aus, mit dem du Search Console öffnest, und erlaube den Zugriff.
3. Wähle die Websites aus, denen du folgen möchtest. Du kannst beliebig viele auswählen. Websites mit Klicks in den letzten 28 Tagen sind bereits ausgewählt. Eine einzelne Website wird sofort abonniert.

Eine **Domain-Property** umfasst eine ganze Domain mit allen zugehörigen Adressen. Ein **URL-Präfix** umfasst nur Adressen, die mit genau dieser Adresse beginnen. Eine Adresse innerhalb einer Domain in deiner Liste steht darunter und ist nicht ausgewählt: Die Zahlen der Domain enthalten ihre Besuche bereits. Wähle sie ebenfalls aus, wenn du sie auch einzeln sehen möchtest. Für jede Adresse werden eigene Zahlen erfasst. Addiere sie also nicht.

Die Liste der Websites öffnet sich automatisch, sobald du dich angemeldet hast. Schon geschlossen? Öffne Search Console unter **Verbindungen** und wähle **Websites wählen**. Bis du Websites ausgewählt hast, werden keine Daten abgerufen.

Hast du vorher deine eigene Google-App verbunden? Sie funktioniert weiterhin. Mit **Neu verbinden** wechselst du zu **Mit Google anmelden**. Deine Websites und Zahlen bleiben erhalten, wenn du dasselbe Google-Konto auswählst.

## Mit deiner eigenen Google-App

Nur auf einem Computer, der nicht mit einem Konto gekoppelt ist. `assistant connect search_console` funktioniert ebenfalls. Lass **Arbeit** ausgewählt oder wähle **Privat**. Klicke auf **Verbinden**, wähle das Google-Konto aus, klicke auf **Google öffnen** und erlaube dort den Zugriff.

Erledige das in der App von The Machine auf deinem Handy oder Computer. Sobald du den Zugriff erlaubt hast, wird die Einrichtung automatisch fortgesetzt. Das gilt auch für einen Browser auf dem eigenen Computer der Machine.

Klicke in einem anderen Browser auf **In der App von The Machine öffnen**. Die Einrichtung wird dort fortgesetzt und die Seite, die du verlassen hast, öffnet sich automatisch. Ohne die App erledigst du das direkt dort: Erlaube den Zugriff, kopiere dann die Adresse der Seite, die sich nicht öffnet, und füge sie im Dashboard ein. Wenn sich die App nicht öffnet, zeigt die Seite diese Schritte automatisch an.

Hast du die Google-Seite geschlossen oder bist du erst später zurückgekommen? Die Einrichtung ist noch offen: Klicke auf **Google noch einmal öffnen**.

Wenn angezeigt wird, dass die Search Console API in deinem Google Cloud-Projekt deaktiviert ist, klicke dort auf **Google Cloud öffnen**. Melde dich mit dem Konto an, mit dem du deine Google-App erstellt hast. Klicke auf **Aktivieren**, warte eine Minute und klicke dann auf **Erneut versuchen**. Wenn Google die Anmeldung später beendet, fordert dich Search Console unter **Verbindungen** auf, dich erneut anzumelden.

Ist deine Website neu in Search Console? Es kann ein paar Tage dauern, bis Google Zahlen anzeigt. Auf der Karte steht das, und die Zahlen werden automatisch geladen.

## Websites ändern

Öffne Search Console unter „**Verbindungen**“ und „**Details**“ und klicke neben „**Websites**“ auf „**Ändern**“. Du musst dich nicht erneut anmelden. Für eine Website, die du abwählst, werden keine neuen Daten mehr erfasst. Die vorhandenen Daten bleiben erhalten. Mit „**Neu verbinden**“ meldest du dich nur erneut an.

## Entfernen

Im Dashboard: **Verbindungen**, öffne Search Console und wähle **Details**. Klicke dann auf **Trennen**. Die Anmeldung wird von deiner Machine entfernt. Bereits importierte Daten bleiben erhalten.
