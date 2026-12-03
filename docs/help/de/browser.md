---
title: Browserverlauf
area: connections
summary: Die Seiten, die du besuchst, und deine Google-Suchanfragen über die Browsererweiterung von The Machine. Nur als Kontext.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e35eb132cafc2148
---
## Was sie liest

Die Adresse und den Titel jeder Seite, die du mit einem Browser mit der Erweiterung von The Machine besuchst, den Zeitpunkt deines Besuchs und die Wörter deiner Google-Suchanfragen. Sie liest niemals den Inhalt der Seiten.

Ausgenommen sind:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Google-Suchbegriffen und einigen IDs, zum Beispiel denen eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles danach.
- Adressen mit einem Nutzernamen oder Passwort, Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten sowie lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Bezahlseiten jeder Website. Es wird nur die Website übernommen, ohne Titel.
- Titel mit einem einmaligen Code.
- Die eigenen Seiten deiner Machine.
- Websites, die du ausschließt, und alles, solange die Erweiterung pausiert ist.

Diese Filter funktionieren nach bestem Bemühen. Dabei kann etwas Privates durchrutschen. Schließe die Website aus oder entferne die Seite, wenn das passiert.

Besuche, die dein Browser von deinen anderen Geräten synchronisiert, zum Beispiel von Chrome auf deinem Handy, werden ebenfalls übernommen. Deaktiviere **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert** in den Einstellungen der Erweiterung, damit nur Besuche aus diesem Browser gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal übernommen.

Nach dem Verbinden werden zuerst die letzten 7 Tage übernommen. Danach kommen alle paar Minuten neue Besuche hinzu.

## Was sie damit macht

Besuche und Suchanfragen dienen als Kontext. Sie tauchen in der Suche, bei Fragen und beim Sprechen auf, sonst nirgendwo. Sie erstellen niemals eine Aufgabe oder eine Überprüfung, und kein Hintergrundprozess liest sie.

Sie werden ein Jahr lang versiegelt auf deiner Machine gespeichert. Bei einer gehosteten Machine laufen sie auf dem Weg dorthin über unsere Server in der EU.

Deine Machine verwendet sie mit dem KI-Anbieter deiner Wahl nur, wenn du suchst, Fragen stellst oder sprichst. Sie gelangen niemals in den geteilten Graph deines Teams oder eine Work Fleet, zu deiner Familie oder deinen Freunden oder zu einer verbundenen KI. Sie sind weder im Knowledge-Export noch beim Umzug auf eine andere Machine enthalten. Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du beruflich surfst, stelle ihn auf der zugehörigen Karte auf „Arbeit“ um.

## Was sie kann

Nichts in deinem Browser. Sie liest nur deinen Verlauf.

## Verbinden

1. Installiere die Browsererweiterung von The Machine in Chrome, Edge oder Firefox. (Bis sie im Store ist, lies unten „Bevor sie im Store ist“.) Auf der ersten Seite steht, was sie liest. Sie liest nichts, bevor du zustimmst. Erst danach fragt sie deinen Browser nach Zugriff auf deinen Verlauf.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle „Browserverlauf“ aus. Dort werden die Adresse deiner Machine und ein Code angezeigt.
3. Gib in der Erweiterung die Adresse und den Code ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.

Bevor du die Verbindung herstellst, zeigt die Erweiterung, an welche Machine dein Verlauf gesendet wird. Ein Browser sendet an eine Machine. Wenn du wechseln möchtest, trenne zuerst die Verbindung.

Eine Machine auf deinem eigenen Computer braucht eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

## Bevor sie im Store ist

Solange die Erweiterung noch nicht im Chrome Web Store ist, installiere sie manuell in Chrome oder Edge:

1. Lade `the-machine-browser-extension-<version>.zip` aus der neuesten Version auf [GitHub](https://github.com/Salesflare/TheMachine/releases) herunter und entpacke die Datei.
2. Öffne `chrome://extensions` (in Edge `edge://extensions`) und aktiviere den Entwicklermodus.
3. Klicke auf „Entpackte Erweiterung laden“ und wähle den entpackten Ordner aus.

Die Erweiterung aktualisiert sich nicht automatisch. Wechsle deshalb zur Store-Version, sobald sie verfügbar ist. Firefox installiert nur signierte Erweiterungen. Dort ist sie deshalb nur im Store erhältlich.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die neuesten Seiten, die sie gesendet hat. Mit **Entfernen** wird eine Seite von deiner Machine gelöscht. **Website ausschließen** sorgt dafür, dass eine Website von da an nicht mehr übernommen wird. **Pausieren** beendet das Lesen, bis du es wieder einschaltest. Besuche während der Pause werden niemals gesendet.

Wenn du den Verlauf in deinem Browser löschst, werden dieselben Seiten auch von deiner Machine gelöscht und kommen niemals zurück, auch nicht, wenn du die Verbindung erneut herstellst. Ein späterer Besuch der Seite wird übernommen. Wenn du den gesamten Verlauf löschst, wird er auch dort vollständig gelöscht.

## Browser entfernen

Öffne im Dashboard **Verbindungen**, dann „Browserverlauf“, und klicke neben dem Browser auf **Entfernen**. Der Browser sendet sofort nichts mehr. Bereits übernommene Inhalte bleiben erhalten.

Mit **Trennen** in der Erweiterung geht das auch direkt im Browser. Wenn deine Machine nicht erreichbar ist, zeigt die Erweiterung eine Meldung an und versucht es automatisch erneut. Wenn du den Browserverlauf auf der zugehörigen Karte trennst, werden alle Browser getrennt. Das gilt auch, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
