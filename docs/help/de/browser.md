---
title: Browserverlauf
area: connections
summary: Die Seiten, die du besuchst, und deine Google-Suchanfragen über die Browser-Erweiterung von The Machine. Nur als Kontext.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 213d6c607baab4f3
---
## Was gelesen wird

Die Adresse und der Titel jeder Seite, die du in einem Browser mit der Erweiterung von The Machine besuchst, wann du sie besucht hast und die Wörter deiner Google-Suchanfragen. Der Inhalt der Seiten wird nie gelesen.

Folgendes wird ausgelassen:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Suchbegriffen bei Google und einigen IDs, zum Beispiel der eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit Benutzername oder Passwort sowie Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Bezahlseiten jeder Website: Es wird nur die Website ohne Titel übernommen.
- Titel mit einem einmaligen Code.
- Die eigenen Seiten deiner Machine.
- Websites, die du ausschließt, und alles, solange der Verlauf pausiert ist.

Diese Filter sind nach bestem Bemühen erstellt und können private Inhalte übersehen. Schließe die Website aus oder entferne die Seite, falls das passiert.

Auch Besuche, die dein Browser von deinen anderen Geräten synchronisiert, zum Beispiel von Chrome auf deinem Handy, werden übernommen. Deaktiviere in den Einstellungen der Erweiterung **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert**, damit nur die Besuche dieses Browsers gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal übernommen.

Nach dem Verbinden werden zuerst die letzten 7 Tage übernommen, danach neue Besuche alle paar Minuten.

## Was damit passiert

Besuche und Suchanfragen dienen als Kontext: Sie erscheinen in der Suche, bei Fragen und im Chat und sonst nirgendwo. Sie erstellen nie eine Aufgabe oder eine Überprüfung, und kein Hintergrundprozess liest sie.

Sie werden ein Jahr lang verschlüsselt auf deiner Machine gespeichert. Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Deine Machine verwendet sie nur dann mit dem KI-Anbieter deiner Wahl, wenn du suchst, Fragen stellst oder chattest. Sie gelangen nie in den Shared Graph deines Teams oder in eine Work Fleet, zu deiner Familie oder deinen Freunden oder an eine verbundene KI. Sie sind nicht im Wissensexport enthalten und werden nicht auf eine andere Machine übertragen. Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du beruflich surfst, ändere die Einstellung auf der zugehörigen Karte zu „Arbeit“.

## Was damit möglich ist

Nichts in deinem Browser. Die Erweiterung liest nur deinen Verlauf.

## Verbindung herstellen

1. Installiere die Browser-Erweiterung von The Machine in Chrome, Edge oder Firefox. Auf der ersten Seite steht, was sie liest. Sie liest nichts, bevor du zustimmst. Erst dann fragt sie deinen Browser nach Zugriff auf den Verlauf.
2. Öffne im Dashboard **Verbindungen** und dann **Andere**. Wähle „Browserverlauf“ aus. Die Adresse deiner Machine und ein Code werden angezeigt.
3. Gib in der Erweiterung die Adresse und den Code ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.

Bevor du die Verbindung herstellst, zeigt die Erweiterung, an welche Machine dein Verlauf gesendet wird. Ein Browser sendet an eine Machine. Wenn du wechseln möchtest, trenne zuerst die Verbindung.

Für eine Machine auf deinem eigenen Computer ist eine `https`-Adresse erforderlich. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die neuesten gesendeten Seiten. Mit **Entfernen** löschst du eine Seite von deiner Machine. Mit **Website ausschließen** wird eine Website ab dann nicht mehr übernommen. **Pausieren** beendet das Lesen, bis du es wieder einschaltest. Besuche während der Pause werden nie gesendet.

Wenn du den Verlauf in deinem Browser löschst, werden dieselben Seiten auch von deiner Machine entfernt und kommen nie wieder zurück, auch nicht, wenn du die Verbindung erneut herstellst. Ein späterer Besuch der Seite wird übernommen. Wenn du den gesamten Verlauf löschst, wird er auch dort vollständig entfernt.

## Browser entfernen

Im Dashboard: Öffne **Verbindungen**, wähle „Browserverlauf“ und dann neben dem Browser **Entfernen**. Der Browser sendet sofort nichts mehr. Bereits übernommene Inhalte bleiben erhalten.

Mit **Trennen** in der Erweiterung kannst du dasselbe im Browser tun. Wenn deine Machine nicht erreichbar ist, zeigt die Erweiterung eine Meldung an und versucht es automatisch erneut. Wenn du den Browserverlauf auf der zugehörigen Karte trennst, werden alle Browser getrennt. Dasselbe passiert, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
