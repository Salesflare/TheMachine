---
title: Browserverlauf
area: connections
summary: Mit The Machine for Chrome kann deine Machine in deinem Chrome surfen und besuchte Seiten als Kontext verwenden.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 94cd1becaf24d4f1
---
## Was gelesen wird

Der Browserverlauf ist optional. Aktiviere in den Einstellungen der Erweiterung **Browserverlauf teilen**, um ihn freizugeben. Danach liest sie die Adresse und den Titel jeder besuchten Seite, den Zeitpunkt des Besuchs und die Wörter deiner Google-Suchen. Sie liest niemals den Inhalt der Seiten.

Ausgenommen sind:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, mit Ausnahme der Suchbegriffe bei Google und einiger IDs, zum Beispiel der ID eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit Benutzernamen oder Passwort sowie Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Kassenseiten jeder Website. Dabei wird nur die Website ohne Titel übernommen.
- Titel mit einem Einmalcode.
- Seiten deiner Machine.
- Websites, die du ausschließt, und alles, solange der Verlauf pausiert ist.

Diese Filter funktionieren nach bestem Bemühen, können aber etwas Privates übersehen. Schließe die Website aus oder entferne die Seite, falls das passiert.

Auch Besuche, die dein Browser von deinen anderen Geräten synchronisiert, zum Beispiel aus Chrome auf deinem Handy, werden übernommen. Deaktiviere in den Einstellungen der Erweiterung **Besuche von meinen anderen Geräten einbeziehen, die dieser Browser synchronisiert**, damit nur Besuche aus diesem Browser gesendet werden. Wird derselbe Besuch von zwei deiner Browser gesendet, wird er nur einmal übernommen.

Wenn du die Funktion aktivierst, werden zuerst die letzten 7 Tage übernommen. Danach kommen alle paar Minuten neue Besuche hinzu. Wenn du sie deaktivierst, gibt die Erweiterung den Zugriff auf deinen Verlauf frei. Besuche aus der Zeit, in der sie deaktiviert war, werden niemals gesendet.

## Was damit passiert

Besuche und Suchen erstellen keine Aufgaben und gehen nicht in Prüfungen ein.

Sie werden versiegelt auf deiner Machine gespeichert, bis du sie entfernst: über **Entfernen** in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine werden sie auf dem Weg über unsere Server in der EU geleitet.

Ändert ein Update, wie deine Machine Adressen bereinigt, müssen deine Browser erneut verbunden werden. Jeder Browser sendet dann zurück, was noch vorhanden ist, bis zu 90 Tage. Was dein Browser nicht mehr speichert, lässt sich nicht wiederherstellen.

Deine Machine nutzt den geteilten Verlauf mit dem KI-Anbieter deiner Wahl für die Suche, Ask und Talk. Nach deiner Zustimmung zum neuen Datenschutzhinweis in der Browser-Erweiterung kann sie auch im Hintergrund passende Aufgaben vorbereiten. Ohne Zustimmung läuft das Teilen weiter.

Nach Zustimmung und Freigabe des Verlaufs ist die Vorbereitung standardmäßig an. Öffne unter **Verbindungen** den Browserverlauf, um **Für die Vorbereitung von Aufgaben nutzen** auszuschalten. Das gilt ab dem nächsten Versuch, auch für wartende Aufgaben und Wiederholungen.

Nur passende Seiten und Suchen der letzten 30 Tage aus dem Bereich der Aufgabe helfen bei der Vorbereitung. Sie erscheinen nie in Prüfungen oder Entwürfen. Entfernte Seiten und gelöschter Verlauf werden ab dem nächsten Versuch nicht mehr verwendet.

Der geteilte Verlauf gelangt weder in den geteilten Graph deines Teams oder eine Work Fleet noch zu deiner Familie oder deinen Freunden. Er bleibt aus dem Knowledge-Export. Beim Surfen für eine Aufgabe sendet deine Machine gelesene Seiteninhalte an die KI, die die Aufgabe ausführt.

Bei einem Umzug bleiben gespeicherte Besuche, Suchen und Browser-Verbindungen zurück. Deine Gespräche und Transkripte ziehen mit um und können Spuren früheren Surfens enthalten. Verbinde die Erweiterung mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du für die Arbeit surfst, ändere die Einstellung auf der zugehörigen Karte zu „Arbeit“.

## Was möglich ist

Deine Machine kann für eine Aufgabe in deinem Chrome surfen und ist dabei als du angemeldet. Siehe unten unter **Für deine Machine surfen**. Der Browserverlauf selbst liest nur.

## Verbinden

1. Installiere [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Edge, Brave und Arc können die Erweiterung ebenfalls von dort installieren. Im Firefox Add-ons Store ist sie noch nicht verfügbar. Auf der ersten Seite erfährst du, wie sie funktioniert. Nichts beginnt, bevor du zustimmst.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle „Browserverlauf“ aus. Dort werden die Adresse deiner Machine und ein Code angezeigt.
3. Gib die Adresse und den Code in der Erweiterung ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.
4. Wenn du auch deinen Verlauf teilen möchtest, aktiviere in den Einstellungen der Erweiterung **Browserverlauf teilen**. Dein Browser fragt dann nach Zugriff auf deinen Verlauf.

Hast du deinen Verlauf bereits geteilt, bevor die Erweiterung The Machine for Chrome hieß? Beim Update wirst du einmalig gebeten, der neuen Berechtigung zum Surfen zuzustimmen. Bis du das auf der Chrome-Erweiterungsseite getan hast, hält Chrome die Erweiterung deaktiviert. Es geht nichts verloren: Sobald sie wieder aktiviert ist, sendet sie die Besuche aus der Zeit, in der sie deaktiviert war.

Damit deine Machine auch hier surfen kann, drücke **Prüfen** auf der Schaltfläche der Erweiterung und stimme zu. Hast du die Erweiterung bisher nur für deinen Verlauf verbunden? Gib dann in den Einstellungen der Erweiterung einen neuen Code aus **Verbindungen** ein. Zum Surfen wird ein eigener Schlüssel verwendet. Der Schlüssel für deinen Verlauf kann das Surfen nicht aktivieren.

Bevor du die Verbindung herstellst, zeigt die Erweiterung, an welche Machine dein Verlauf gesendet wird. Ein Browser sendet Daten immer nur an eine Machine. Zum Wechseln musst du zuerst die Verbindung trennen.

Eine Machine auf deinem eigenen Computer braucht eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Version und installiere die aus dem Store. Nur die Store-Version wird automatisch aktualisiert. Verbinde sie anschließend erneut.

## In der Erweiterung

Die Erweiterung zeigt die zuletzt gesendeten Seiten. **Entfernen** löscht eine davon von deiner Machine. **Website ausschließen** beendet das Teilen für die Website und ihre Subdomains und löscht alle früher geteilten Besuche und Suchen, auch wenn sie nicht mehr in der Liste stehen.

**Pausieren** stoppt das Lesen bis zum Fortsetzen. Besuche während der Pause werden nicht gesendet. Kann deine Machine eine Löschung noch nicht verarbeiten, speichert die Erweiterung sie bis zur Aktualisierung.

Wenn du eine Seite aus dem Browserverlauf löschst, wird sie auch von deiner Machine entfernt und kommt nie wieder, auch nicht nach einer erneuten Verbindung. Ein späterer Besuch der Seite wird übernommen. Wenn du den gesamten Verlauf löschst, wird er auch dort gelöscht. Beim Löschen eines Zeitraums wird deine Machine nicht vollständig aktualisiert: Chrome meldet nur Seiten, für die keine Besuche mehr vorhanden sind. Verwende danach **Geteilten Verlauf löschen**.

Das funktioniert, solange **Browserverlauf teilen** aktiviert ist. Verlauf, den du löschst, während die Funktion deaktiviert ist, wird nicht an deine Machine weitergegeben. Lösche ihn stattdessen dort: Öffne **Verbindungen**, dann „Browserverlauf“ und wähle **Geteilten Verlauf löschen**. Damit wird alles gelöscht, was deine Browser bis dahin geteilt haben, und nichts davon kommt zurück. Spätere Besuche werden weiterhin übernommen.

## Für deine Machine surfen

Wenn deine Machine für eine Aufgabe eine Website aufrufen muss, kann sie deinen Chrome verwenden und ist dabei als du angemeldet:

- Deine Machine kann die Seiten in den geöffneten Tabs lesen und Aktionen darauf ausführen.
- Sie öffnet eigene Tabs in einem Fenster und einer Tabgruppe mit dem Namen **Deine Machine verwendet Chrome**. Sie verwendet nur diese Tabs, niemals deine anderen Tabs. Ziehst du einen Tab aus der Gruppe, gehört er wieder dir.
- Kann Chrome einen dieser Tabs nicht für sicheres Surfen vorbereiten, wird der Tab geschlossen.
- Geöffnete Seiten werden nicht als dein Verlauf geteilt. Wenn die Verlaufsfreigabe aktiviert ist, werden sie auch aus deinem Chrome-Verlauf entfernt, es sei denn, du hast sie selbst ebenfalls besucht.
- Was sie in ihren Tabs sieht, zum Beispiel Seitentexte, Titel, Nachrichten und Screenshots, wird für die Aufgabe an deine Machine und von dort an den für diese Aufgabe eingerichteten KI-Anbieter gesendet. Das gilt auch, wenn die Verlaufsfreigabe deaktiviert ist. Webadressen in Browserdaten werden gekürzt. Dabei kann es sich um alles handeln, was deine Konten dort anzeigen, zum Beispiel Nachrichten, Gesundheits- oder Finanzdaten.
- In ihren Tabs behalten Websites die Berechtigungen, die du ihnen bereits in Chrome erteilt hast, zum Beispiel für Dateien, die eine Website öffnen kann, deine Kamera oder deinen Standort. Die Erweiterung kann nicht auf den Cookie-Speicher von Chrome zugreifen, selbst keine Dateien auf deinem Computer auswählen und keine Chrome-Einstellungen ändern. Für sie gelten dieselben Genehmigungsregeln wie für den eigenen Browser deiner Machine.
- Deine Machine öffnet niemals Seiten auf deinem eigenen Computer oder in deinem Heimnetzwerk.
- Eine Anfrage an einen öffentlichen Namen kann trotzdem ein Gerät in deinem Netzwerk erreichen, bevor Chrome die Adresse überprüft. Auch gespeicherte Daten einer Website und Hintergrundprozesse in deinem Chrome können gelesen oder verwendet werden. Die Tabs deiner Machine öffnen keine WebSocket- oder WebTransport-Verbindungen.
- Der Website-Zugriff der Erweiterung muss in Chrome auf **Auf allen Websites** eingestellt sein. Wenn du ihn einschränkst, wird das Surfen sofort deaktiviert und die Tabs werden geschlossen, bis du die Einstellung wieder änderst.
- Sie kann deine Zwischenablage weder lesen noch ändern, auch nicht auf einer Website, der du Zugriff gewährt hast.
- Während sie einen Tab verwendet, zeigt Chrome eine Leiste mit dem Hinweis „The Machine for Chrome hat mit dem Debuggen dieses Browsers begonnen“. Das ist normal. Wenn du die Leiste schließt, stoppst du damit deine Machine.
- Das Symbol der Erweiterung zeigt ON an. Mit **Stoppen** auf der Schaltfläche beendest du den Vorgang sofort: Die Tabs werden geschlossen und die Aufgabe läuft im eigenen Browser deiner Machine weiter. **Hier surfen lassen** erlaubt es wieder. Auch **Trennen** und **Zugriff widerrufen** schließen die Tabs. Wenn Chrome die Erweiterung neu startet, werden ihre Tabs geschlossen und die Aufgabe läuft in einem neuen Fenster weiter.
- Das Fenster enthält nur eigene Tabs. Alle anderen Tabs darin werden sofort geschlossen. Ziehe einen Tab aus dem Fenster, um ihn zu behalten. Deine Machine verwendet ihn dann nicht mehr.
- Mit **Surfen mit** in der Erweiterung oder auf der Karte legst du fest: **Diesen Computer bevorzugen** verwendet deinen Chrome, wann immer er geöffnet ist. **Meine Machine bevorzugen** verwendet den eigenen Browser deiner Machine und deinen Chrome nur, wenn du darum bittest. Lehnt Google die Anmeldung deiner Machine ab, kannst du im Anmeldedialog versuchen, dich über deinen Chrome anzumelden. Solange deine Machine für diese Aufgabe deinen Chrome verwendet, nutzt auch jeder Chat, der gleichzeitig surft, deinen Chrome.
- In den Schritten einer Aufgabe steht, wenn zwischen den Browsern gewechselt wurde.

Das funktioniert in Chrome, Edge, Brave und Arc, aber nicht in Firefox.

## Browser entfernen

Öffne im Dashboard **Verbindungen**, dann „Browserverlauf“, und wähle neben dem Browser **Entfernen** aus. Er sendet dann sofort nichts mehr. Bereits übertragene Daten bleiben erhalten.

Mit **Trennen** in der Erweiterung kannst du dasselbe direkt im Browser tun. Kann deine Machine nicht erreicht werden, zeigt die Erweiterung einen Hinweis an und versucht es automatisch erneut. Wenn du den Browserverlauf auf der zugehörigen Karte trennst, werden alle Browser getrennt. Dasselbe passiert, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
