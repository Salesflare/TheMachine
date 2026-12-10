---
title: Browserverlauf
area: connections
summary: Mit The Machine for Chrome kann deine Machine in Chrome surfen und besuchte Seiten als Kontext teilen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 12ab71386ae6aa78
---
## Was gelesen wird

Der Browserverlauf ist optional. Aktiviere in den Einstellungen der Erweiterung **Browser-Verlauf teilen**, um ihn zu teilen. Die Erweiterung liest dann die Adresse und den Titel jeder besuchten Seite, den Zeitpunkt des Besuchs und die Suchbegriffe deiner Google-Suchen. Sie liest niemals den Inhalt der Seiten.

Folgendes wird nicht erfasst:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Suchbegriffen bei Google und einigen IDs, etwa der einer YouTube-Video-ID.
- Teile einer Adresse, die wie ein Schlüssel, Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit einem Benutzernamen oder Passwort sowie Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Checkout-Seiten beliebiger Websites. Erfasst wird nur die Website, ohne Titel.
- Titel mit einem einmaligen Code.
- Seiten deiner Machine.
- Websites, die du ausschließt, und alles, solange die Erfassung pausiert ist.

Diese Filter funktionieren nach bestem Bemühen und können private Inhalte übersehen. Schließe die Website aus oder entferne die Seite, falls das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, etwa von Chrome auf deinem Handy, werden erfasst. Deaktiviere in den Einstellungen der Erweiterung **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert**, damit nur Besuche aus diesem Browser gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal erfasst.

Wenn du die Funktion aktivierst, werden zuerst die letzten 7 Tage erfasst, danach neue Besuche alle paar Minuten. Wenn du sie deaktivierst, gibt die Erweiterung den Zugriff auf deinen Browserverlauf zurück. Besuche aus der Zeit, in der die Funktion deaktiviert war, werden nie gesendet.

## Was damit passiert

Besuche und Suchanfragen dienen als Kontext. Sie erscheinen in der Suche, in „Fragen“ und in „Chat“, sonst nirgends. Sie erstellen weder Aufgaben noch Prüfungen, und kein Hintergrundprozess liest sie.

Sie werden verschlüsselt auf deiner Machine gespeichert, bis du sie entfernst: mit „**Entfernen**“ in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine werden sie auf dem Weg über unsere Server in der EU geleitet.

Wenn ein Update ändert, wie deine Machine Adressen bereinigt, müssen deine Browser sich erneut verbinden. Jeder Browser sendet dann zurück, was noch vorhanden ist (bis zu 90 Tage). Was dein Browser nicht mehr speichert, kann nicht wiederhergestellt werden.

Deine Machine verwendet diese Daten nur dann mit dem KI-Anbieter deiner Wahl, wenn du suchst, eine Frage stellst oder chattest.

Der Browserverlauf, den du teilst, bleibt auf deiner Machine. Wenn deine Machine für eine Aufgabe surft, werden die Inhalte, die sie auf den Seiten liest, an die KI gesendet, die diese Aufgabe ausführt. Sie gelangen niemals in den geteilten Graph deines Teams, in eine Work Fleet oder zu deiner Familie oder deinen Freunden. Sie sind weder im Knowledge-Export enthalten noch werden sie beim Wechsel zu einer anderen Machine übertragen. Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du beruflich surfst, ändere die Einstellung auf der Karte zu „Arbeit“.

## Was die Erweiterung kann

Deine Machine kann für eine Aufgabe in deinem Chrome surfen und ist dabei als du angemeldet. Weitere Informationen findest du weiter unten unter **Für deine Machine surfen**. Der Browserverlauf selbst kann nur lesen.

## Verbindung herstellen

1. Installiere [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Auch Edge, Brave und Arc können die Erweiterung von dort installieren. In den Firefox-Add-ons ist sie noch nicht verfügbar. Auf der ersten Seite wird erklärt, wie sie funktioniert. Nichts beginnt, bevor du zustimmst.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle „Browserverlauf“. Dort werden die Adresse deiner Machine und ein Code angezeigt.
3. Gib in der Erweiterung die Adresse und den Code ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.
4. Wenn du auch deinen Browserverlauf teilen möchtest, aktiviere in den Einstellungen der Erweiterung **Browser-Verlauf teilen**. Dein Browser fragt dann nach Zugriff auf deinen Browserverlauf.

Hast du deinen Browserverlauf schon geteilt, als die Erweiterung noch nicht The Machine for Chrome hieß? Beim Update wirst du einmalig gebeten, der neuen Berechtigung zum Surfen zuzustimmen. Bis du auf der Chrome-Erweiterungsseite zustimmst, lässt Chrome die Erweiterung deaktiviert. Es geht nichts verloren: Sobald sie wieder aktiviert ist, sendet sie die Besuche aus der Zeit, in der sie deaktiviert war.

Damit deine Machine auch hier surfen kann, klicke in der Schaltfläche der Erweiterung auf „**Prüfen**“ und stimme zu. Hast du die Erweiterung bisher nur für deinen Browserverlauf verbunden? Gib dann in den Einstellungen der Erweiterung einen neuen Code aus **Verbindungen** ein. Zum Surfen wird ein eigener Schlüssel verwendet. Der Schlüssel für den Browserverlauf kann das Surfen nicht aktivieren.

Vor dem Verbinden zeigt die Erweiterung an, an welche Machine dein Browserverlauf gesendet wird. Ein Browser sendet immer nur an eine Machine. Wenn du wechseln möchtest, trenne zuerst die Verbindung.

Eine Machine auf deinem eigenen Computer braucht eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store aktualisiert sich automatisch. Verbinde sie anschließend erneut.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt gesendeten Seiten. Mit **Entfernen** entfernst du eine Seite von deiner Machine. **Website ausschließen** verhindert, dass eine Website künftig erfasst wird. **Pausieren** beendet das Lesen, bis du es wieder aktivierst. Besuche während der Pause werden nie gesendet. Wenn deine Machine zu alt ist, um Löschungen zu übernehmen, steht in den Einstellungen „Deine Machine muss aktualisiert werden“. Die Löschungen werden übernommen, sobald ein Update verfügbar ist.

Wenn du eine Seite aus dem Browserverlauf deines Browsers löschst, wird sie auch von deiner Machine entfernt und kommt nie wieder zurück, auch nicht nach einer erneuten Verbindung. Ein späterer Besuch der Seite wird erfasst. Wenn du den gesamten Browserverlauf löschst, wird er auch dort gelöscht. Das Löschen eines bestimmten Zeitraums wird nicht vollständig an deine Machine übertragen: Chrome meldet nur Seiten, für die keine Besuche mehr vorhanden sind. Verwende danach **Geteilten Verlauf löschen**.

Das funktioniert, solange **Browser-Verlauf teilen** aktiviert ist. Löschungen, die du bei deaktivierter Funktion vornimmst, werden nicht an deine Machine übertragen. Lösche den Verlauf dann dort: **Verbindungen** öffnen, „Browserverlauf“ auswählen und **Geteilten Verlauf löschen**. Alle bis dahin von deinen Browsern geteilten Daten werden gelöscht und kommen nicht wieder. Spätere Besuche werden weiterhin erfasst.

## Für deine Machine surfen

Wenn deine Machine für eine Aufgabe eine Website braucht, kann sie dein Chrome verwenden und ist dabei als du angemeldet:

- Deine Machine kann die Seiten in den Tabs lesen und bedienen, die sie öffnet.
- Sie öffnet eigene Tabs in einem Fenster und einer Tabgruppe namens **Deine Machine verwendet Chrome**. Sie verwendet nur diese Tabs, niemals deine anderen. Ziehst du einen Tab aus der Gruppe, gehört er wieder dir.
- Inhalte in ihren Tabs, etwa Seitentexte, Titel, Nachrichten und Screenshots, werden für die Aufgabe an deine Machine und von dort an den für diese Aufgabe eingerichteten KI-Anbieter gesendet. Das gilt auch, wenn das Teilen des Browserverlaufs deaktiviert ist. Webadressen in den Browserdaten werden gekürzt. Dabei kann es um alles gehen, was deine Konten dort anzeigen, etwa Nachrichten sowie Gesundheits- oder Finanzdaten.
- In ihren Tabs behalten Websites die Berechtigungen, die du ihnen bereits in Chrome erteilt hast, etwa für Dateien, die eine Website öffnen darf, deine Kamera oder deinen Standort. Die Erweiterung kann nicht auf den Cookie-Speicher von Chrome zugreifen, selbst Dateien auf deinem Computer auswählen oder Chrome-Einstellungen ändern. Es gelten dieselben Freigaberegeln wie im eigenen Browser deiner Machine.
- Sie kann keine Seiten auf diesem Computer oder in deinem eigenen Netzwerk öffnen, etwa die Seite deines Routers oder Druckers. Aktiviere in den Einstellungen der Erweiterung **Private Websites**, um das zu erlauben. Über öffentliche Namen kann sie möglicherweise trotzdem Geräte in deinem Netzwerk erreichen. Außerdem können gespeicherte Daten einer Website und Hintergrundprozesse in deinem Chrome weiterhin gelesen oder verwendet werden. Wenn „Private Websites“ deaktiviert ist, öffnen ihre Tabs keine WebSockets.
- Der Websitezugriff der Erweiterung muss in Chrome auf **Auf allen Websites** eingestellt sein. Wenn du ihn einschränkst, wird das Surfen sofort deaktiviert und ihre Tabs werden geschlossen, bis du die Einstellung zurücksetzt.
- Sie kann deine Zwischenablage weder lesen noch ändern, auch nicht auf einer Website, der du Zugriff gewährt hast.
- Während sie einen Tab verwendet, zeigt Chrome eine Leiste mit dem Hinweis an, dass The Machine for Chrome mit dem Debuggen dieses Browsers begonnen hat. Das ist normal. Wenn du die Leiste schließt, wird deine Machine beendet.
- Das Symbol der Erweiterung zeigt ON an. Mit „**Stoppen**“ in der Schaltfläche wird der Vorgang sofort beendet: Ihre Tabs werden geschlossen und die Aufgabe wird im eigenen Browser deiner Machine fortgesetzt. Mit **Hier surfen lassen** erlaubst du es wieder. **Trennen** und „Widerrufen“ schließen ihre Tabs ebenfalls. Wenn Chrome die Erweiterung neu startet, werden ihre Tabs geschlossen und die Aufgabe wird in einem neuen Fenster fortgesetzt.
- Das Fenster enthält nur die eigenen Tabs der Erweiterung. Jeder andere Tab darin wird sofort geschlossen. Zieh einen Tab aus dem Fenster, wenn du ihn behalten möchtest. Deine Machine verwendet diesen Tab dann nicht mehr.
- **Surfen mit** in der Erweiterung oder auf der Karte: **Diesen Computer bevorzugen** verwendet dein Chrome, wann immer es geöffnet ist. **Meine Machine bevorzugen** verwendet den eigenen Browser deiner Machine und nur dann dein Chrome, wenn du darum bittest. Wenn Google die Anmeldung deiner Machine ablehnt, kannst du im Anmeldedialog auswählen, es in deinem Chrome zu versuchen. Solange deine Machine für diese Aufgabe dein Chrome verwendet, nutzt auch jeder Chat, der gleichzeitig surft, dein Chrome.
- In den Schritten einer Aufgabe steht, wann sie von einem Browser zum anderen gewechselt ist.

Die Funktion ist in Chrome, Edge, Brave und Arc verfügbar, nicht aber in Firefox.

## Browser entfernen

Öffne im Dashboard **Verbindungen**, dann „Browserverlauf“, und klicke neben dem Browser auf **Entfernen**. Der Browser sendet sofort nichts mehr. Bereits erfasste Daten bleiben erhalten.

Mit **Trennen** in der Erweiterung kannst du dasselbe direkt im Browser tun. Wenn deine Machine nicht erreichbar ist, zeigt die Erweiterung eine Meldung an und versucht es automatisch erneut. Wenn du die Verbindung zu „Browserverlauf“ auf der Karte trennst, werden alle Browser getrennt. Dasselbe passiert, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
