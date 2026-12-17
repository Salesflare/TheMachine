---
title: Browserverlauf
area: connections
summary: The Machine für Chrome lässt deine Machine in deinem Chrome surfen und kann besuchte Seiten als Kontext teilen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 75277f64ce968e87
---
## Was gelesen wird

Der Browserverlauf ist optional. Aktiviere in den Einstellungen der Erweiterung **Browserverlauf teilen**, um ihn zu teilen. Danach liest sie die Adresse und den Titel jeder besuchten Seite, den Zeitpunkt des Besuchs und die Wörter deiner Google-Suchen. Sie liest niemals den Inhalt der Seiten.

Ausgenommen sind:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Suchbegriffen bei Google und einigen IDs, zum Beispiel der ID eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit einem Benutzernamen oder Passwort, Anmelde-, Passwort-, Einladungs- und Zurücksetzungsseiten, Bank- und Zahlungsseiten sowie lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Checkout-Seiten beliebiger Websites: Gespeichert wird nur die Website, ohne Titel.
- Titel mit einem einmaligen Code.
- Seiten deiner eigenen Machine.
- Websites, die du ausschließt, und alles, solange der Verlauf pausiert ist.

Diese Filter sind nicht perfekt: Es kann etwas Privates durchrutschen. Schließe die Website aus oder entferne die Seite, falls das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, zum Beispiel aus Chrome auf deinem Handy, werden übernommen. Deaktiviere in den Einstellungen der Erweiterung **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert**, damit nur die Besuche aus diesem Browser gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal übernommen.

Wenn du die Funktion einschaltest, werden zuerst die letzten 7 Tage übernommen. Neue Besuche folgen alle paar Minuten. Wenn du sie ausschaltest, gibt die Erweiterung den Zugriff auf deinen Verlauf zurück. Daten aus der Zeit, in der sie ausgeschaltet war, werden niemals gesendet.

## Was damit geschieht

Besuche und Suchen erstellen niemals Aufgaben und fließen nicht in Prüfungen ein.

Sie bleiben versiegelt auf deiner Machine, bis du sie entfernst: mit **Entfernen** in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Wenn ein Update ändert, wie deine Machine Adressen bereinigt, müssen sich deine Browser erneut verbinden. Jeder Browser sendet dann zurück, was noch gespeichert ist, bis zu 90 Tage. Ein Verlauf, den dein Browser nicht mehr speichert, lässt sich nicht wiederherstellen.

Deine Machine verwendet den geteilten Verlauf zusammen mit dem von dir gewählten KI-Anbieter, wenn du suchst, Fragen stellst oder sprichst. Sobald du den aktualisierten Datenschutzhinweis in deiner Browsererweiterung akzeptierst, kann sie passende Einträge im Verlauf auch im Hintergrund zur Vorbereitung von Aufgaben nutzen. Wenn du den Hinweis überspringst, wird der Verlauf weiterhin geteilt.

Die Vorbereitung mit dem Verlauf ist standardmäßig aktiviert, nachdem du zugestimmt und den Verlauf geteilt hast. Öffne zum Deaktivieren unter **Verbindungen** den Browserverlauf und schalte **Für die Vorbereitung von Aufgaben nutzen** aus. Die Änderung gilt ab dem nächsten Versuch, auch für Aufgaben, die bereits warten oder erneut versucht werden.

Nur passende Seiten und Suchen aus den letzten 30 Tagen im jeweiligen Aufgabenbereich können bei der Vorbereitung helfen. Sie erscheinen nicht in Prüfungen und Entwürfen. Wenn du eine Seite entfernst oder den geteilten Verlauf löschst, wird sie beim nächsten Versuch nicht berücksichtigt.

Der geteilte Verlauf wird nicht in den geteilten Graph deines Teams, Work Fleets oder beim Teilen mit Familie und Freunden aufgenommen. Er ist auch nicht im Knowledge-Export enthalten. Wenn deine Machine für eine Aufgabe im Internet surft, werden die Inhalte der gelesenen Seiten an die KI gesendet, die diese Aufgabe ausführt.

Wenn du zu einer neuen Machine wechselst, bleiben gespeicherte Besuche, Suchen und Browserverknüpfungen zurück. Deine Unterhaltungen und Transkripte ziehen mit um und können Spuren früherer Surfaktivitäten enthalten. Verbinde die Erweiterung mit deiner neuen Machine.

Der Browserverlauf ist Persönlich. Wenn du beruflich surfst, ändere die Einstellung auf der zugehörigen Karte zu Arbeit.

## Was damit möglich ist

Deine Machine kann für eine Aufgabe in deinem Chrome surfen und ist dabei mit deinem Konto angemeldet. Mehr dazu unter **Mit deiner Machine surfen** weiter unten. Der Browserverlauf selbst liest nur Daten.

## Verbinden

1. Installiere [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Auch Edge, Brave und Arc können die Erweiterung von dort installieren. In den Firefox-Add-ons ist sie noch nicht verfügbar. Auf der ersten Seite wird erklärt, wie sie funktioniert. Es beginnt nichts, bis du zustimmst.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle Browserverlauf aus. Dort siehst du die Adresse deiner Machine und einen Code.
3. Gib die Adresse und den Code in der Erweiterung ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.
4. Wenn du deinen Verlauf ebenfalls teilen möchtest, aktiviere **Browserverlauf teilen** in den Einstellungen der Erweiterung. Anschließend fragt dein Browser nach Zugriff auf deinen Verlauf.

Hast du deinen Verlauf bereits geteilt, bevor die Erweiterung The Machine for Chrome hieß? Beim Update wirst du einmalig um Zustimmung zur neuen Berechtigung zum Surfen gebeten. Bis du sie auf der Erweiterungsseite von Chrome akzeptierst, bleibt die Erweiterung in Chrome ausgeschaltet. Es geht nichts verloren: Sobald sie wieder aktiviert ist, sendet sie die Besuche aus der Zeit, in der sie ausgeschaltet war.

Damit deine Machine auch hier surfen kann, drücke in der Schaltfläche der Erweiterung auf **Prüfen** und stimme zu. Wenn du sie zuvor nur für deinen Verlauf verbunden hast, gib in den Einstellungen der Erweiterung einen neuen Code aus **Verbindungen** ein. Das Surfen hat einen eigenen Schlüssel. Der Schlüssel für deinen Verlauf kann es nicht aktivieren.

Bevor du verbindest, zeigt die Erweiterung, an welche Machine dein Verlauf gesendet wird. Ein Browser sendet an jeweils eine Machine. Zum Wechseln musst du zuerst die Verbindung trennen.

Für eine Machine auf deinem eigenen Computer ist eine `https`-Adresse erforderlich. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Kopie und installiere die Version aus dem Store. Nur die Store-Version aktualisiert sich automatisch. Verbinde sie anschließend erneut.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt gesendeten Seiten. Mit **Entfernen** löschst du eine Seite von deiner Machine. **Website ausschließen** verhindert das Teilen von dieser Website und ihren Subdomains und entfernt alle zuvor geteilten Besuche und Suchen, auch wenn sie nicht mehr in der Liste stehen.

**Pausieren** stoppt das Lesen, bis du es wieder einschaltest. Besuche während der Pause werden niemals gesendet. Solange die Verbindung besteht, speichert die Erweiterung Löschungen, für die eine Aktualisierung der Machine nötig ist.

Wenn du die Verbindung trennst oder die Berechtigung widerrufst, bevor eine ältere Machine eine ausgeschlossene Website entfernen kann, wird die Verbindung zum Browser trotzdem getrennt. Die Erweiterung weist dich darauf hin, wenn ältere Verlaufsdaten möglicherweise noch vorhanden sind. Um sie zu entfernen, öffne unter **Verbindungen** den Browserverlauf und wähle **Geteilten Verlauf löschen**. Dadurch wird der gesamte geteilte Verlauf gelöscht.

Wenn du eine Seite aus dem Browserverlauf deines Browsers löschst, wird sie auch von deiner Machine entfernt und kommt niemals zurück, auch nicht nach einer erneuten Verbindung. Bei einem späteren Besuch wird sie wieder übernommen. Wenn du den gesamten Verlauf löschst, wird er auch dort gelöscht. Das Löschen eines bestimmten Zeitraums wird nicht vollständig an deine Machine weitergegeben: Chrome meldet nur Seiten, für die keine Besuche mehr vorhanden sind. Wähle danach **Geteilten Verlauf löschen**.

Das funktioniert, solange **Browserverlauf teilen** aktiviert ist: Wenn du den Verlauf löschst, während die Funktion ausgeschaltet ist, wird die Löschung nicht an deine Machine weitergegeben. Lösche ihn stattdessen dort: Öffne unter **Verbindungen** den Browserverlauf und wähle **Geteilten Verlauf löschen**. Dadurch wird alles gelöscht, was deine Browser bis dahin geteilt haben. Nichts davon kommt zurück, spätere Besuche werden aber weiterhin übernommen.

## Mit deiner Machine surfen

Wenn deine Machine für eine Aufgabe eine Website benötigt, kann sie deinen Chrome verwenden und ist dabei mit deinem Konto angemeldet:

- Deine Machine kann die Seiten in den Tabs, die sie öffnet, lesen und bedienen.
- Sie öffnet eigene Tabs in einem Fenster und einer Tabgruppe mit dem Namen **Deine Machine verwendet Chrome**. Sie verwendet nur diese Tabs, niemals deine anderen. Ziehst du einen Tab aus der Gruppe, gehört er wieder dir.
- Wenn Chrome einen dieser Tabs nicht für sicheres Surfen vorbereiten kann, wird der Tab geschlossen.
- Geöffnete Seiten werden nicht als dein Browserverlauf geteilt. Wenn das Teilen des Verlaufs aktiviert ist, werden sie außerdem aus deinem Chrome-Verlauf entfernt, es sei denn, du hast sie selbst ebenfalls besucht.
- Was deine Machine in ihren Tabs sieht, zum Beispiel Seitentext, Titel, Nachrichten und Screenshots, wird für die Aufgabe an deine Machine und von dort an den für die Aufgabe eingerichteten KI-Anbieter gesendet. Das gilt auch, wenn das Teilen des Verlaufs ausgeschaltet ist. Webadressen in Browserdaten werden gekürzt. Zu den Daten kann alles gehören, was in deinen Konten angezeigt wird, etwa Nachrichten sowie Gesundheits- oder Finanzdaten.
- In ihren Tabs behalten Websites die Berechtigungen, die du ihnen bereits in Chrome erteilt hast, zum Beispiel für Dateien, die eine Website öffnen darf, deine Kamera oder deinen Standort. Deine Machine kann den Cookie-Speicher von Chrome nicht verwenden, selbst keine Dateien auf deinem Computer auswählen und die Chrome-Einstellungen nicht ändern. Für sie gelten dieselben Freigaberegeln wie in ihrem eigenen Browser.
- Deine Machine öffnet niemals Seiten auf deinem Computer oder in deinem Heimnetzwerk.
- Eine Anfrage an einen öffentlichen Namen kann trotzdem ein Gerät in deinem Netzwerk erreichen, bevor Chrome die Adresse prüft. Gespeicherte Daten einer Website und Hintergrunddienste in deinem Chrome können weiterhin gelesen oder verwendet werden. Die Tabs deiner Machine öffnen keine WebSocket- oder WebTransport-Verbindungen.
- Der Websitezugriff der Erweiterung muss in Chrome auf **Auf allen Websites** eingestellt sein. Wenn du ihn einschränkst, wird das Surfen sofort deaktiviert und die Tabs werden geschlossen, bis du die Einstellung zurücksetzt.
- Deine Machine kann deine Zwischenablage weder lesen noch ändern, auch nicht auf einer Website, der du Zugriff gewährt hast.
- Während deine Machine einen Tab verwendet, zeigt Chrome eine Leiste mit dem Hinweis, dass The Machine for Chrome mit dem Debuggen dieses Browsers begonnen hat. Das ist normal. Wenn du die Leiste schließt, wird deine Machine gestoppt.
- Das Symbol der Erweiterung zeigt ON an. Mit **Stoppen** in der Schaltfläche wird der Vorgang sofort beendet: Die Tabs werden geschlossen und die Aufgabe läuft im eigenen Browser deiner Machine weiter. Mit **Hier surfen lassen** kannst du es wieder erlauben. Auch beim Trennen der Verbindung oder beim Widerrufen werden die Tabs geschlossen. Wenn Chrome die Erweiterung neu startet, werden ihre Tabs geschlossen und die Aufgabe wird in einem neuen Fenster fortgesetzt.
- Das Fenster enthält nur eigene Tabs. Alle anderen Tabs darin werden sofort geschlossen. Ziehe einen Tab aus dem Fenster, wenn du ihn behalten möchtest: Deine Machine verwendet ihn dann nicht mehr.
- Mit **Surfen mit** in der Erweiterung oder auf der Karte kannst du wählen: **Diesen Computer bevorzugen** verwendet deinen Chrome, wann immer er geöffnet ist. **Meine Machine bevorzugen** verwendet den eigenen Browser deiner Machine und deinen Chrome nur auf Anfrage. Wenn Google die Anmeldung deiner Machine ablehnt, kannst du im Anmeldedialog versuchen, dich über deinen Chrome anzumelden. Solange deine Machine für diese Aufgabe deinen Chrome verwendet, nutzt auch jeder Chat, der gleichzeitig surft, deinen Chrome.
- In den Schritten einer Aufgabe steht, wann zwischen den Browsern gewechselt wurde.

Das funktioniert mit Chrome, Edge, Brave und Arc, aber nicht mit Firefox.

## Browser entfernen

Öffne im Dashboard **Verbindungen**, dann den Browserverlauf, und wähle neben dem Browser **Entfernen**. Der Browser sendet dann sofort nichts mehr. Was er bereits übertragen hat, bleibt erhalten.

Mit **Trennen** in der Erweiterung erreichst du dasselbe direkt im Browser. Wenn deine Machine nicht erreichbar ist, weist die Erweiterung dich darauf hin und versucht es automatisch erneut. Wenn du den Browserverlauf auf der zugehörigen Karte trennst, werden alle Browser getrennt. Das passiert auch, wenn du deine Machine aus einer Sicherung wiederherstellst. Verbinde dann jeden Browser erneut.
