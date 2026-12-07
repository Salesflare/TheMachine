---
title: Browserverlauf
area: connections
summary: Die Seiten, die du besuchst, und deine Google-Suchbegriffe, erfasst über die Browsererweiterung von The Machine. Nur als Kontext.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: fd2806f76ccce09e
---
## Was gelesen wird

Die Adresse und der Titel jeder Seite, die du in einem Browser mit der Erweiterung von The Machine besuchst, wann du sie besucht hast und die Wörter deiner Google-Suchen. Inhalte der Seiten werden nie gelesen.

Nicht erfasst werden:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Suchbegriffen bei Google und einigen IDs, zum Beispiel der ID eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, und alles danach.
- Adressen mit Benutzernamen oder Passwort, Anmelde-, Passwort-, Einladungs-, Zurücksetzungs-, Bank- und Zahlungsseiten sowie lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Bezahlseiten jeder Website: Erfasst wird nur die Website, ohne Titel.
- Titel mit einem Einmalcode.
- Die eigenen Seiten deiner Machine.
- Websites, die du ausschließt, sowie alles, während der Browserverlauf pausiert ist.

Diese Filter funktionieren nach bestem Bemühen. Dabei kann etwas Privates durchrutschen. Schließe die Website aus oder entferne die Seite, wenn das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, etwa von Chrome auf deinem Handy, werden erfasst. Deaktiviere **Besuche von anderen Geräten einbeziehen, die dieser Browser synchronisiert** in den Einstellungen der Erweiterung, damit nur die Besuche dieses Browsers gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal erfasst.

Nach dem Verbinden werden zuerst die letzten 7 Tage erfasst, danach alle paar Minuten neue Besuche.

## Was damit geschieht

Besuche und Suchanfragen dienen als Kontext: Sie erscheinen in der Suche, bei Fragen und im Chat, sonst nirgends. Sie erstellen nie eine Aufgabe oder eine Überprüfung, und kein Hintergrundprozess liest sie.

Sie bleiben versiegelt auf deiner Machine, bis du sie entfernst: mit **Entfernen** in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Auf einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Deine Machine verwendet sie nur dann mit dem KI-Anbieter deiner Wahl, wenn du suchst, Fragen stellst oder chattest. Sie gelangen nie in den geteilten Graph oder eine Work Fleet deines Teams, zu deiner Familie oder deinen Freunden oder an eine verbundene KI. Sie sind weder im Wissensexport enthalten noch beim Umzug auf eine andere Machine dabei. Verbinde stattdessen die Erweiterung mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du beruflich surfst, ändere die Einstellung auf der zugehörigen Karte zu Arbeit.

## Was die Erweiterung kann

Nichts in deinem Browser. Sie liest nur deinen Browserverlauf.

## Verbinden

1. Installiere [The Machine: Browserverlauf](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Auch Edge, Brave und Arc installieren die Erweiterung von dort. In den Firefox-Add-ons ist sie noch nicht verfügbar. Auf der ersten Seite steht, was sie liest. Sie liest nichts, bevor du zustimmst. Erst dann fragt sie deinen Browser nach dem Zugriff auf den Browserverlauf.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, und wähle **Browserverlauf** aus. Dort findest du die Adresse deiner Machine und einen Code.
3. Gib die Adresse und den Code in der Erweiterung ein. Der Code ist 10 Minuten lang gültig und kann nur einmal verwendet werden.

Bevor du verbindest, zeigt die Erweiterung, an welche Machine dein Browserverlauf gesendet wird. Ein Browser sendet an eine Machine. Wenn du wechseln möchtest, trenne die Verbindung zuerst.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach dem Zugriff auf diese Adresse.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei geladen? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store aktualisiert sich automatisch. Verbinde sie danach erneut.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt gesendeten Seiten. Mit **Entfernen** löschst du eine Seite von deiner Machine. **Website ausschließen** sorgt dafür, dass eine Website von da an nicht mehr erfasst wird. **Pausieren** beendet das Lesen, bis du es wieder einschaltest. Besuche während der Pause werden nie gesendet.

Wenn du den Browserverlauf in deinem Browser löschst, werden dieselben Seiten auch von deiner Machine gelöscht. Sie kommen nie zurück, auch nicht, wenn du die Verbindung erneut herstellst. Ein späterer Besuch der Seite wird erfasst. Wenn du den gesamten Browserverlauf löschst, wird er auch dort gelöscht.

## Browser entfernen

Öffne im Dashboard **Verbindungen**, wähle **Browserverlauf** aus und klicke neben dem Browser auf **Entfernen**. Dann werden sofort keine Daten mehr gesendet. Bereits erfasste Daten bleiben erhalten.

Mit **Trennen** in der Erweiterung trennst du die Verbindung direkt im Browser. Wenn deine Machine nicht erreichbar ist, zeigt die Erweiterung das an und versucht es automatisch erneut. Wenn du den Browserverlauf über die zugehörige Karte trennst, werden alle Browser getrennt. Das gilt auch, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
