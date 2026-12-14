---
title: Browserverlauf
area: connections
summary: Mit The Machine for Chrome kann deine Machine in deinem Chrome surfen und besuchte Seiten als Kontext teilen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 825b342f6bd1f8d1
---
## Was gelesen wird

Der Browserverlauf ist optional. Aktiviere in den Einstellungen der Erweiterung **Browserverlauf teilen**, um ihn zu teilen. Dann liest sie die Adresse und den Titel jeder Seite, die du besuchst, den Zeitpunkt deines Besuchs und die Wörter deiner Google-Suchanfragen. Sie liest niemals den Inhalt der Seiten.

Ausgenommen sind:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, mit Ausnahme der Google-Suchbegriffe und einiger IDs, zum Beispiel der ID eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was darauf folgt.
- Adressen mit Benutzername oder Passwort sowie Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Checkout-Seiten aller Websites. Dabei wird nur die Website ohne Titel aufgenommen.
- Titel mit einem Einmalcode.
- Die eigenen Seiten deiner Machine.
- Websites, die du ausschließt, und alles, während der Zugriff pausiert ist.

Diese Filter funktionieren so gut wie möglich, können aber private Inhalte übersehen. Schließe die Website aus oder entferne die Seite, falls das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, zum Beispiel von Chrome auf deinem Handy, werden übernommen. Deaktiviere **Besuche von meinen anderen Geräten einbeziehen, die dieser Browser synchronisiert** in den Einstellungen der Erweiterung, damit nur die Besuche dieses Browsers gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal übernommen.

Wenn du die Funktion aktivierst, werden zuerst die letzten 7 Tage übernommen. Danach kommen alle paar Minuten neue Besuche hinzu. Wenn du sie deaktivierst, gibt die Erweiterung den Zugriff auf deinen Browserverlauf zurück. Während der Deaktivierung wird nichts gesendet.

## Was damit passiert

Besuche und Suchanfragen dienen als Kontext. Sie erscheinen in der Suche, bei „Fragen“ und „Chatten“, aber sonst nirgendwo. Sie erstellen niemals Aufgaben oder Prüfungen, und kein Hintergrundprozess liest sie.

Sie werden versiegelt auf deiner Machine gespeichert, bis du sie entfernst: mit **Entfernen** in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Wenn eine Aktualisierung ändert, wie deine Machine Adressen bereinigt, müssen sich deine Browser erneut verbinden. Jeder Browser sendet dann zurück, was noch vorhanden ist, bis zu 90 Tage. Was dein Browser nicht mehr speichert, lässt sich nicht wiederherstellen.

Deine Machine verwendet die Besuche nur dann mit dem von dir ausgewählten KI-Anbieter, wenn du suchst, eine Frage stellst oder chattest.

Der geteilte Browserverlauf bleibt auf deiner Machine. Wenn deine Machine für eine Aufgabe surft, werden die Inhalte der gelesenen Seiten an die KI gesendet, die diese Aufgabe ausführt. Die Besuche werden niemals mit dem Shared Graph deines Teams, einer Work Fleet oder deiner Familie oder deinen Freunden geteilt. Sie sind auch nicht im Knowledge-Export oder beim Umzug auf eine andere Machine enthalten. Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du beruflich surfst, stelle ihn auf der zugehörigen Karte auf „Arbeit“ um.

## Was damit möglich ist

Deine Machine kann für eine Aufgabe in deinem Chrome surfen und ist dabei als du angemeldet. Weitere Informationen findest du weiter unten unter **Surfen für deine Machine**. Der Browserverlauf selbst kann nur lesen.

## Verbinden

1. Installiere [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Auch Edge, Brave und Arc können die Erweiterung von dort installieren. In Firefox Add-ons ist sie noch nicht verfügbar. Auf der ersten Seite wird erklärt, wie sie funktioniert. Nichts beginnt, bevor du zustimmst.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle „Browserverlauf“ aus. Dort werden die Adresse deiner Machine und ein Code angezeigt.
3. Gib die Adresse und den Code in der Erweiterung ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.
4. Wenn du auch deinen Browserverlauf teilen möchtest, aktiviere **Browserverlauf teilen** in den Einstellungen der Erweiterung. Dein Browser fragt dann nach Zugriff auf deinen Browserverlauf.

Hast du deinen Browserverlauf bereits geteilt, bevor die Erweiterung The Machine for Chrome hieß? Bei der Aktualisierung wirst du einmal aufgefordert, der neuen Berechtigung zum Surfen zuzustimmen. Bis du das auf der Erweiterungsseite von Chrome getan hast, deaktiviert Chrome die Erweiterung. Es geht nichts verloren. Sobald sie wieder aktiviert ist, sendet sie die Besuche aus der Zeit, in der sie deaktiviert war.

Damit deine Machine auch hier surfen kann, drücke **Prüfen** auf der Schaltfläche der Erweiterung und stimme zu. Hast du sie bisher nur für deinen Browserverlauf verbunden? Gib dann in den Einstellungen der Erweiterung einen neuen Code aus **Verbindungen** ein. Das Surfen erhält einen eigenen Schlüssel. Der Schlüssel für den Browserverlauf kann es nicht aktivieren.

Bevor du die Verbindung herstellst, zeigt die Erweiterung an, an welche Machine dein Browserverlauf gesendet wird. Ein Browser sendet immer nur an eine Machine. Zum Wechseln musst du zuerst die Verbindung trennen.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Hast du die Erweiterung manuell aus einer ZIP-Datei geladen, bevor sie im Store verfügbar war? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store wird automatisch aktualisiert. Verbinde sie anschließend erneut.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt gesendeten Seiten. Mit **Entfernen** entfernst du eine Seite von deiner Machine. **Website ausschließen** sorgt dafür, dass eine Website ab jetzt nicht mehr aufgenommen wird. Mit **Pausieren** wird das Lesen beendet, bis du es wieder aktivierst. Während der Pause werden keine Besuche gesendet. Falls deine Machine zu alt ist, um Seiten zu entfernen, steht in den Einstellungen „Deine Machine braucht ein Update“. Die Seiten werden entfernt, sobald das Update installiert ist.

Wenn du eine Seite aus dem Browserverlauf deines Browsers löschst, wird sie auch von deiner Machine entfernt und kommt nie wieder zurück, auch nicht nach einer erneuten Verbindung. Ein späterer Besuch der Seite wird übernommen. Wenn du den gesamten Browserverlauf löschst, wird er auch dort gelöscht. Das Löschen eines bestimmten Zeitraums wird nicht vollständig an deine Machine übertragen: Chrome meldet nur Seiten, für die keine Besuche mehr vorhanden sind. Verwende danach **Geteilten Verlauf löschen**.

Das funktioniert, solange **Browserverlauf teilen** aktiviert ist. Seiten, die du löschst, während die Funktion deaktiviert ist, werden nicht an deine Machine weitergegeben. Lösche sie stattdessen dort: Öffne **Verbindungen**, dann „Browserverlauf“, und wähle **Geteilten Verlauf löschen**. Dadurch werden alle Besuche gelöscht, die deine Browser bis dahin geteilt haben. Sie lassen sich nicht wiederherstellen. Spätere Besuche werden weiterhin übernommen.

## Surfen für deine Machine

Wenn deine Machine für eine Aufgabe eine Website benötigt, kann sie deinen Chrome verwenden und ist dabei als du angemeldet:

- Deine Machine kann die Seiten in den von ihr geöffneten Tabs lesen und Aktionen darauf ausführen.
- Sie öffnet eigene Tabs in einem Fenster und einer Tabgruppe namens **Deine Machine verwendet Chrome**. Sie verwendet nur diese Tabs, niemals deine anderen Tabs. Ziehst du einen Tab aus der Gruppe, gehört er wieder dir.
- Die geöffneten Seiten werden nicht als dein Browserverlauf geteilt. Wenn du den Browserverlauf teilst, werden sie außerdem aus deinem Chrome-Verlauf entfernt, es sei denn, du hast sie selbst auch besucht.
- Alles, was sie in ihren Tabs sieht, zum Beispiel Seitentext, Titel, Nachrichten und Screenshots, wird für die Aufgabe an deine Machine und von dort an den für die Aufgabe eingerichteten KI-Anbieter gesendet. Das gilt auch, wenn das Teilen des Browserverlaufs deaktiviert ist. Webadressen in den Browserdaten werden gekürzt. Die Inhalte können alles umfassen, was deine Konten dort anzeigen, zum Beispiel Nachrichten oder Gesundheits- und Finanzdaten.
- In ihren Tabs behalten Websites die Berechtigungen, die du ihnen bereits in Chrome erteilt hast. Dazu gehören etwa der Zugriff auf Dateien, deine Kamera oder deinen Standort. Deine Machine kann den Cookie-Speicher von Chrome nicht verwenden, selbst keine Dateien auf deinem Computer auswählen und die Chrome-Einstellungen nicht ändern. Für sie gelten dieselben Bestätigungsregeln wie in ihrem eigenen Browser.
- Deine Machine öffnet niemals Seiten auf deinem Computer oder in deinem Heimnetzwerk.
- Eine Anfrage an einen öffentlichen Namen kann trotzdem ein Gerät in deinem Netzwerk erreichen, bevor Chrome dessen Adresse überprüft. Auch die gespeicherten Daten einer Website und Hintergrundprozesse in deinem Chrome können gelesen oder verwendet werden. Die Tabs deiner Machine öffnen keine WebSocket- oder WebTransport-Verbindungen.
- Der Websitezugriff der Erweiterung muss in Chrome auf **Auf allen Websites** eingestellt sein. Schränkst du ihn ein, wird das Surfen sofort beendet und die Tabs werden geschlossen, bis du die Einstellung wieder änderst.
- Deine Machine kann deine Zwischenablage weder lesen noch ändern, auch nicht auf einer Website, der du den Zugriff erlaubt hast.
- Während sie einen Tab verwendet, zeigt Chrome eine Leiste mit dem Hinweis an, dass The Machine for Chrome mit dem Debuggen dieses Browsers begonnen hat. Das ist normal. Wenn du die Leiste schließt, wird das Surfen für deine Machine beendet.
- Das Symbol der Erweiterung zeigt ON an. Mit **Stoppen** auf der Schaltfläche wird das Surfen sofort beendet: Die Tabs werden geschlossen und die Aufgabe läuft im eigenen Browser deiner Machine weiter. Mit **Hier surfen lassen** kannst du es wieder erlauben. Auch wenn du die Verbindung trennst oder den Zugriff widerrufst, werden die Tabs geschlossen. Wenn Chrome die Erweiterung neu startet, werden ihre Tabs geschlossen und die Aufgabe wird in einem neuen Fenster fortgesetzt.
- Das Fenster enthält nur die eigenen Tabs deiner Machine. Jeder andere Tab darin wird sofort geschlossen. Zieh einen Tab aus dem Fenster, um ihn zu behalten. Deine Machine verwendet diesen Tab dann nicht mehr.
- Über **Surfen mit** in der Erweiterung oder auf der Karte legst du fest, welchen Browser deine Machine verwendet: **Diesen Computer bevorzugen** verwendet deinen Chrome, wenn er geöffnet ist. **Meine Machine bevorzugen** verwendet den eigenen Browser deiner Machine und nur dann deinen Chrome, wenn du darum bittest. Falls Google die Anmeldung deiner Machine ablehnt, kannst du im Anmeldedialog versuchen, dich über deinen Chrome anzumelden. Solange deine Machine deinen Chrome für diese Aufgabe verwendet, nutzt ihn auch jeder Chat, der gleichzeitig surft.
- In den Schritten einer Aufgabe wird angezeigt, wann sie von einem Browser zum anderen gewechselt hat.

Das funktioniert in Chrome, Edge, Brave und Arc, aber nicht in Firefox.

## Browser entfernen

Öffne im Dashboard **Verbindungen**, dann „Browserverlauf“, und wähle neben dem Browser **Entfernen**. Er sendet dann sofort nichts mehr. Was bereits übertragen wurde, bleibt erhalten.

Mit **Trennen** in der Erweiterung kannst du dasselbe direkt im Browser tun. Wenn deine Machine nicht erreichbar ist, weist die Erweiterung darauf hin und versucht es automatisch erneut. Wenn du „Browserverlauf“ auf der zugehörigen Karte trennst, werden alle Browser getrennt. Dasselbe passiert, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
