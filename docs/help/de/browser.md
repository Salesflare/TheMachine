---
title: Browserverlauf
area: connections
summary: The Machine für Chrome lässt deine Machine in deinem Chrome surfen und kann die besuchten Seiten als Kontext teilen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: c80495f13e023e09
---
## Was gelesen wird

Der Browserverlauf ist optional. Aktiviere in den Einstellungen der Erweiterung **Browserverlauf teilen**, um ihn zu teilen. Danach liest sie die Adresse und den Titel jeder besuchten Seite, den Zeitpunkt des Besuchs und die Wörter deiner Google-Suchanfragen. Den Inhalt der Seiten liest sie nie.

Ausgenommen sind:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Suchbegriffen bei Google und einigen IDs, zum Beispiel der ID eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit einem Benutzernamen oder Passwort sowie Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Bezahlseiten jeder Website. Übertragen wird nur die Website, ohne Titel.
- Titel mit einem Einmalcode.
- Die eigenen Seiten deiner Machine.
- Websites, die du ausschließt, und alles, solange die Erfassung pausiert ist.

Diese Filter funktionieren nach bestem Bemühen, können aber private Inhalte übersehen. Schließe die Website aus oder entferne die Seite, wenn das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, etwa von Chrome auf deinem Handy, werden übertragen. Deaktiviere in den Einstellungen der Erweiterung **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert**, damit nur Besuche aus diesem Browser übertragen werden. Wenn zwei deiner Browser denselben Besuch übertragen, kommt er nur einmal an.

Wenn du die Funktion aktivierst, werden zuerst die letzten 7 Tage übertragen. Danach kommen neue Besuche alle paar Minuten hinzu. Wenn du sie deaktivierst, entzieht die Erweiterung den Zugriff auf deinen Browserverlauf. Daten aus der Zeit, in der die Funktion deaktiviert war, werden nie übertragen.

## Was damit geschieht

Besuche und Suchanfragen dienen als Kontext. Sie erscheinen in der Suche, bei „Fragen“ und in Chats, sonst nirgends. Sie erstellen nie eine Aufgabe oder eine Prüfung, und kein Hintergrundprozess liest sie.

Sie bleiben verschlüsselt auf deiner Machine, bis du sie entfernst: über „**Entfernen**“ in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine werden sie auf dem Weg über unsere Server in der EU geleitet.

Wenn eine Aktualisierung ändert, wie deine Machine Adressen bereinigt, müssen deine Browser sich erneut verbinden. Jeder Browser sendet dann alles zurück, was noch vorhanden ist, bis zu 90 Tage. Was dein Browser nicht mehr speichert, lässt sich nicht wiederherstellen.

Deine Machine verwendet die Daten nur dann mit dem von dir gewählten KI-Anbieter, wenn du suchst, Fragen stellst oder chattest.

Der geteilte Browserverlauf bleibt auf deiner Machine. Wenn deine Machine für eine Aufgabe surft, werden die Inhalte der gelesenen Seiten an die KI übertragen, die diese Aufgabe ausführt. Die Daten gelangen nie in den gemeinsamen Graph deines Teams, in einen Work Fleet oder zu deiner Familie oder deinen Freunden. Sie sind auch nicht im Knowledge-Export oder beim Umzug auf eine andere Machine enthalten. Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist Persönlich. Wenn du beruflich surfst, ändere die Einstellung auf der zugehörigen Karte zu Arbeit.

## Was damit möglich ist

Deine Machine kann für eine Aufgabe in deinem Chrome surfen und ist dabei als du angemeldet. Weitere Informationen findest du weiter unten unter **Für deine Machine surfen**. Der Browserverlauf selbst liest nur Daten.

## Verbindung herstellen

1. Installiere [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Auch Edge, Brave und Arc können die Erweiterung von dort installieren. In den Firefox-Add-ons ist sie noch nicht verfügbar. Auf der ersten Seite wird erklärt, wie sie funktioniert. Sie startet erst, wenn du zustimmst.
2. Öffne im Dashboard „**Verbindungen**“ und dann „**Andere**“. Wähle Browserverlauf aus. Dort werden die Adresse deiner Machine und ein Code angezeigt.
3. Gib die Adresse und den Code in der Erweiterung ein. Der Code ist 10 Minuten lang gültig und kann nur einmal verwendet werden.
4. Wenn du auch deinen Browserverlauf teilen möchtest, aktiviere in den Einstellungen der Erweiterung „**Browserverlauf teilen**“. Dein Browser fragt dann nach der Berechtigung, auf den Browserverlauf zuzugreifen.

Hast du deinen Browserverlauf schon geteilt, bevor die Erweiterung The Machine for Chrome hieß? Nach der Aktualisierung wirst du einmal aufgefordert, der neuen Berechtigung zum Surfen zuzustimmen. Bis du das auf der Erweiterungsseite von Chrome bestätigst, bleibt die Erweiterung in Chrome deaktiviert. Es geht nichts verloren. Sobald sie wieder aktiviert ist, überträgt sie die Besuche aus der Zeit, in der sie deaktiviert war.

Damit deine Machine auch hier surfen kann, klicke in der Schaltfläche der Erweiterung auf „**Prüfen**“ und stimme zu. Wenn du bisher nur den Browserverlauf verbunden hast, gib in den Einstellungen der Erweiterung einen neuen Code aus „**Verbindungen**“ ein. Fürs Surfen wird ein eigener Schlüssel verwendet. Mit dem Schlüssel für den Browserverlauf lässt es sich nicht aktivieren.

Bevor du die Verbindung herstellst, zeigt die Erweiterung, an welche Machine dein Browserverlauf übertragen wird. Ein Browser sendet Daten nur an eine Machine. Um zu wechseln, musst du zuerst die Verbindung trennen.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach der Berechtigung, auf diese Adresse zuzugreifen.

Hast du die Erweiterung vor der Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Version und installiere die Version aus dem Store. Nur diese wird automatisch aktualisiert. Verbinde sie dann erneut.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt übertragenen Seiten. Mit „**Entfernen**“ löschst du eine Seite von deiner Machine. Mit „Website ausschließen“ werden Besuche dieser Website ab dann nicht mehr übertragen. „**Pausieren**“ stoppt das Lesen, bis du es wieder aktivierst. Besuche während der Pause werden nie übertragen. Wenn deine Machine zu alt ist, um Löschungen zu verarbeiten, steht in den Einstellungen „Deine Machine muss aktualisiert werden“. Die Löschungen werden verarbeitet, sobald sie aktualisiert wurde.

Wenn du eine Seite aus dem Browserverlauf deines Browsers löschst, wird sie auch von deiner Machine entfernt und kommt nicht wieder, auch nicht nach einer erneuten Verbindung. Ein späterer Besuch der Seite wird übertragen. Wenn du den gesamten Browserverlauf löschst, wird er auch dort vollständig entfernt. Beim Löschen eines bestimmten Zeitraums wird deine Machine nicht vollständig aktualisiert: Chrome meldet nur Seiten, für die keine Besuche mehr vorhanden sind. Verwende danach „**Geteilten Verlauf löschen**“.

Das funktioniert, solange „**Browserverlauf teilen**“ aktiviert ist. Löschungen, die du bei deaktivierter Funktion vornimmst, werden nicht an deine Machine übertragen. Lösche den Verlauf stattdessen dort: Öffne „**Verbindungen**“, wähle Browserverlauf und dann „**Geteilten Verlauf löschen**“. Alle bis dahin von deinen Browsern geteilten Daten werden entfernt und kommen nicht wieder. Spätere Besuche werden weiterhin übertragen.

## Für deine Machine surfen

Wenn deine Machine für eine Aufgabe eine Website benötigt, kann sie deinen Chrome verwenden und ist dabei als du angemeldet:

- Deine Machine kann Seiten in den von ihr geöffneten Tabs lesen und bedienen.
- Sie öffnet eigene Tabs in einem Fenster und einer Tabgruppe namens **Deine Machine verwendet Chrome**. Sie verwendet nur diese Tabs, nie deine anderen Tabs. Ziehst du einen Tab aus der Gruppe, gehört er wieder dir.
- Geöffnete Seiten werden nicht als Browserverlauf geteilt. Wenn das Teilen des Browserverlaufs aktiviert ist, werden sie außerdem aus deinem Chrome-Verlauf entfernt, es sei denn, du hast sie selbst ebenfalls besucht.
- Was sie in ihren Tabs sieht, etwa Seitentexte, Titel, Nachrichten und Screenshots, wird für die Aufgabe an deine Machine und von dort an den für die Aufgabe eingerichteten KI-Anbieter übertragen. Das gilt auch bei deaktiviertem Teilen des Browserverlaufs. Webadressen in den Browserdaten werden gekürzt. Die Daten können alles enthalten, was in deinen Konten angezeigt wird, etwa Nachrichten sowie Gesundheits- oder Finanzdaten.
- In ihren Tabs behalten Websites alle Berechtigungen, die du ihnen in Chrome bereits erteilt hast, etwa zum Öffnen von Dateien oder für den Zugriff auf deine Kamera oder deinen Standort. Die Erweiterung kann nicht auf den Cookie-Speicher von Chrome zugreifen, selbst Dateien auf deinem Computer auswählen oder Chrome-Einstellungen ändern. Für sie gelten dieselben Genehmigungsregeln wie für den eigenen Browser deiner Machine.
- Sie kann keine Seiten auf diesem Computer oder in deinem eigenen Netzwerk öffnen, zum Beispiel die Seite deines Routers oder Druckers. Aktiviere in den Einstellungen der Erweiterung „Private Websites“, um das zuzulassen. Über öffentliche Namen kann sie möglicherweise trotzdem Geräte in deinem Netzwerk erreichen. Außerdem können gespeicherte Daten einer Website und Hintergrundprozesse in deinem Chrome weiterhin gelesen oder verwendet werden. Bei deaktivierter Einstellung „Private Websites“ werden in ihren Tabs keine WebSockets geöffnet.
- In Chrome muss der Websitezugriff der Erweiterung auf „Auf allen Websites“ eingestellt sein. Wenn du den Zugriff einschränkst, wird das Surfen sofort deaktiviert und die Tabs bleiben geschlossen, bis du die Einstellung zurücksetzt.
- Sie kann deine Zwischenablage weder lesen noch ändern, auch nicht auf einer Website, der du Zugriff gewährt hast.
- Während sie einen Tab verwendet, zeigt Chrome eine Leiste mit dem Hinweis „The Machine for Chrome hat mit dem Debuggen dieses Browsers begonnen“ an. Das ist normal. Wenn du die Leiste schließt, wird deine Machine angehalten.
- Das Symbol der Erweiterung zeigt ON an. Mit „**Stoppen**“ in der Schaltfläche wird sie sofort beendet: Ihre Tabs schließen sich und die Aufgabe läuft im eigenen Browser deiner Machine weiter. Mit „Hier surfen lassen“ kannst du es wieder erlauben. Auch beim Trennen der Verbindung und beim Widerrufen schließen sich ihre Tabs. Wenn Chrome die Erweiterung neu startet, schließen sich ihre Tabs und die Aufgabe wird in einem neuen Fenster fortgesetzt.
- Ihr Fenster enthält nur ihre eigenen Tabs. Alle anderen Tabs darin werden sofort geschlossen. Ziehe einen Tab aus dem Fenster, wenn du ihn behalten möchtest. Deine Machine verwendet ihn danach nicht mehr.
- Über „Surfen mit“ in der Erweiterung oder auf der Karte kannst du wählen: „**Diesen Computer bevorzugen**“ verwendet deinen Chrome, wann immer er geöffnet ist. „**Meine Machine bevorzugen**“ verwendet den eigenen Browser deiner Machine und nur auf deine Anfrage hin deinen Chrome. Wenn Google die Anmeldung deiner Machine ablehnt, bietet der Anmeldedialog an, es in deinem Chrome zu versuchen. Solange deine Machine für diese Aufgabe deinen Chrome verwendet, nutzt auch jeder Chat, der gleichzeitig surft, deinen Chrome.
- In den Schritten einer Aufgabe wird angezeigt, wann sie von einem Browser zum anderen wechselt.

Das funktioniert in Chrome, Edge, Brave und Arc, nicht in Firefox.

## Browser entfernen

Öffne im Dashboard „**Verbindungen**“ und dann Browserverlauf. Klicke neben dem Browser auf „**Entfernen**“. Die Übertragung wird sofort beendet. Bereits übertragene Daten bleiben erhalten.

Mit „**Trennen**“ in der Erweiterung erreichst du dasselbe direkt im Browser. Wenn deine Machine nicht erreichbar ist, zeigt die Erweiterung eine Meldung an und versucht es automatisch erneut. Wenn du die Verbindung zum Browserverlauf auf der zugehörigen Karte trennst, werden alle Browser getrennt. Dasselbe passiert, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
