---
title: Browserverlauf
area: connections
summary: Die Seiten, die du besuchst, und deine Google-Suchanfragen, erfasst über die Browsererweiterung von The Machine. Nur als Kontext.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 8b0e59b2c86bae17
---
## Was sie liest

Die Adresse und den Titel jeder Seite, die du in einem Browser mit der Erweiterung von The Machine besuchst, wann du sie besucht hast und die Begriffe deiner Google-Suchanfragen. Sie liest niemals den Inhalt der Seiten.

Sie lässt Folgendes aus:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer Googles Suchbegriffe und einigen IDs, zum Beispiel der eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit Benutzernamen oder Passwort sowie Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Bezahlseiten jeder Website: Übernommen wird nur die Website, ohne Titel.
- Titel mit einem Einmalcode.
- Seiten deiner Machine.
- Websites, die du ausschließt, und alles während sie pausiert ist.

Diese Filter funktionieren nach bestem Bemühen: Es kann sein, dass etwas Privates durchrutscht. Schließe die Website aus oder entferne die Seite, falls das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, etwa von Chrome auf deinem Handy, werden übernommen. Deaktiviere in den Einstellungen der Erweiterung **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert**, damit nur Besuche aus diesem Browser gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal übernommen.

Wenn du die Verbindung herstellst, werden zuerst die letzten 7 Tage übernommen. Danach kommen alle paar Minuten neue Besuche hinzu.

## Was sie damit macht

Besuche und Suchanfragen dienen als Kontext: Sie erscheinen in der Suche, bei Fragen und beim Sprechen, und sonst nirgendwo. Sie erstellen niemals eine Aufgabe oder eine Überprüfung, und kein Hintergrundprozess liest sie.

Sie bleiben verschlüsselt auf deiner Machine, bis du sie entfernst: mit **Entfernen** in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine laufen sie auf dem Weg dorthin über unsere Server in der EU.

Deine Machine verwendet sie nur dann mit dem von dir ausgewählten KI-Anbieter, wenn du suchst, Fragen stellst oder sprichst. Sie gelangen niemals in den geteilten Graph deines Teams oder in eine Work Fleet, zu deiner Familie oder deinen Freunden oder an eine verbundene KI. Sie werden weder in den Wissensexport aufgenommen noch auf eine andere Machine übertragen: Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du beruflich surfst, ändere die Einstellung auf der zugehörigen Karte zu „Arbeit“.

## Was sie kann

Nichts in deinem Browser. Sie liest nur deinen Browserverlauf.

## Verbinden

1. Installiere die Browsererweiterung von The Machine für Chrome, Edge oder Firefox (bis sie im Store verfügbar ist, siehe „Bevor sie im Store ist“ weiter unten). Auf der ersten Seite steht, was sie liest. Sie liest erst etwas, wenn du zustimmst. Erst dann fragt sie deinen Browser nach Zugriff auf den Browserverlauf.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle Browserverlauf. Dort werden die Adresse deiner Machine und ein Code angezeigt.
3. Gib in der Erweiterung die Adresse und den Code ein. Der Code ist 10 Minuten lang gültig und kann einmal verwendet werden.

Bevor du die Verbindung herstellst, zeigt die Erweiterung, an welche Machine dein Browserverlauf gesendet wird. Ein Browser sendet an jeweils eine Machine. Wenn du wechseln willst, trenne zuerst die Verbindung.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Wenn du die Verbindung herstellst, fragt die Erweiterung nach Zugriff auf diese Adresse.

## Bevor sie im Store ist

Solange die Erweiterung noch nicht im Chrome Web Store ist, installiere sie manuell in Chrome oder Edge:

1. Lade `the-machine-browser-extension-<version>.zip` aus der neuesten Version auf [GitHub](https://github.com/Salesflare/TheMachine/releases) herunter und entpacke die Datei.
2. Öffne `chrome://extensions` (in Edge `edge://extensions`) und aktiviere den Entwicklermodus.
3. Klicke auf „Ungepackte Erweiterung laden“ und wähle den entpackten Ordner aus.

Sie aktualisiert sich nicht automatisch. Wechsle daher zur Store-Version, sobald sie verfügbar ist. Firefox installiert nur signierte Erweiterungen. Dort ist sie deshalb nur im Store erhältlich.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt gesendeten Seiten. Mit **Entfernen** entfernst du eine Seite von deiner Machine. **Website ausschließen** sorgt dafür, dass eine Website ab dann nicht mehr berücksichtigt wird. **Pausieren** stoppt das Lesen, bis du es wieder einschaltest. Besuche während der Pause werden niemals gesendet.

Wenn du den Verlauf in deinem Browser löschst, werden dieselben Seiten auch von deiner Machine entfernt und kommen nie zurück, auch nicht, wenn du die Verbindung erneut herstellst. Ein späterer Besuch der Seite wird übernommen. Wenn du den gesamten Verlauf löschst, wird er auch dort gelöscht.

## Browser entfernen

Öffne im Dashboard **Verbindungen** und dann den Browserverlauf. Wähle neben dem Browser **Entfernen**. Danach werden keine Daten mehr gesendet. Was bereits übernommen wurde, bleibt erhalten.

Mit **Trennen** in der Erweiterung kannst du dasselbe direkt im Browser tun. Wenn deine Machine nicht erreichbar ist, zeigt die Erweiterung das an und versucht es automatisch erneut. Wenn du die Verbindung zum Browserverlauf auf der zugehörigen Karte trennst, werden alle Browser getrennt. Dasselbe passiert, wenn du deine Machine aus einem Backup wiederherstellst: Verbinde dann jeden Browser erneut.
