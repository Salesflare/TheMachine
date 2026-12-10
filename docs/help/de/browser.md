---
title: Browserverlauf
area: connections
summary: Die Seiten, die du besuchst, und deine Google-Suchanfragen, erfasst über die Browsererweiterung von The Machine. Dienen nur als Kontext.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e6667a69321ac2a6
---
## Was erfasst wird

Die Adresse und der Titel jeder Seite, die du mit der Erweiterung von The Machine im Browser besuchst, der Zeitpunkt deines Besuchs und die Wörter deiner Google-Suchanfragen. Die Inhalte der Seiten werden nie gelesen.

Nicht erfasst werden:

- Inkognito- und private Fenster.
- Alles nach einem `?` in einer Adresse, außer den Google-Suchwörtern und einigen IDs, zum Beispiel der ID eines YouTube-Videos.
- Teile einer Adresse, die wie ein Schlüssel, ein Code oder eine lange zufällige ID aussehen, sowie alles, was danach kommt.
- Adressen mit Benutzernamen oder Passwort sowie Seiten zum Anmelden, für Passwörter, Einladungen, Zurücksetzungen, Banken und Zahlungen und lokale Adressen.
- Abrechnungs-, Rechnungs-, Zahlungs- und Bezahlseiten jeder Website. Erfasst wird nur die Website, ohne Titel.
- Titel mit einem einmalig verwendbaren Code.
- Die eigenen Seiten deiner Machine.
- Websites, die du ausschließt, sowie alles während der Pause.

Diese Filter funktionieren so gut wie möglich, können aber etwas Privates übersehen. Schließe die Website aus oder entferne die Seite, wenn das passiert.

Auch Besuche, die dein Browser von anderen Geräten synchronisiert, zum Beispiel von Chrome auf deinem Handy, werden erfasst. Deaktiviere in den Einstellungen der Erweiterung **„Besuche von meinen anderen Geräten einbeziehen, die dieser Browser synchronisiert“**, damit nur Besuche aus diesem Browser gesendet werden. Wenn zwei deiner Browser denselben Besuch senden, wird er nur einmal erfasst.

Wenn du die Erweiterung verbindest, werden zuerst die letzten 7 Tage übertragen. Danach kommen alle paar Minuten neue Besuche hinzu.

## Wofür die Daten verwendet werden

Besuche und Suchanfragen dienen als Kontext. Sie erscheinen in der Suche, in „Fragen“ und „Sprechen“, sonst nirgends. Sie erstellen weder Aufgaben noch Reviews, und kein Hintergrundprozess liest sie.

Sie bleiben versiegelt auf deiner Machine, bis du sie entfernst: über „**Entfernen**“ in der Erweiterung oder indem du sie aus dem Browserverlauf löschst (siehe unten). Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Wenn ein Update ändert, wie deine Machine Adressen bereinigt, müssen deine Browser sich erneut verbinden. Jeder Browser sendet dann zurück, was noch vorhanden ist, bis zu 90 Tage. Was dein Browser nicht mehr im Verlauf hat, lässt sich nicht wiederherstellen.

Deine Machine verwendet die Daten nur dann mit dem von dir gewählten KI-Anbieter, wenn du suchst, „Fragen“ oder „Sprechen“ nutzt.

Dein geteilter Browserverlauf bleibt auf deiner Machine. Wenn deine Machine für eine Aufgabe im Web surft, werden die Inhalte der gelesenen Seiten an die KI gesendet, die diese Aufgabe ausführt. Die Daten gelangen nie in den Shared Graph deines Teams, eine Work Fleet oder zu deiner Familie oder deinen Freunden. Sie sind weder im Knowledge-Export enthalten noch beim Umzug auf eine andere Machine. Verbinde die Erweiterung stattdessen mit der neuen Machine.

Der Browserverlauf ist persönlich. Wenn du für die Arbeit surfst, ändere die Einstellung auf der zugehörigen Karte zu „Arbeit“.

## Was die Erweiterung kann

Nichts in deinem Browser. Sie liest nur deinen Browserverlauf.

## Verbindung herstellen

1. Installiere [The Machine: Browserverlauf](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) aus dem Chrome Web Store. Edge, Brave und Arc installieren die Erweiterung ebenfalls von dort. In den Firefox-Add-ons ist sie noch nicht verfügbar. Auf der ersten Seite steht, was die Erweiterung erfasst. Sie liest nichts, bis du zustimmst. Erst dann fragt sie deinen Browser nach Zugriff auf den Browserverlauf.
2. Öffne im Dashboard „**Verbindungen**“, dann „**Andere**“, und wähle „Browserverlauf“ aus. Dort findest du die Adresse deiner Machine und einen Code.
3. Gib die Adresse und den Code in der Erweiterung ein. Der Code ist 10 Minuten lang gültig und kann nur einmal verwendet werden.

Bevor du die Verbindung herstellst, zeigt die Erweiterung, an welche Machine dein Browserverlauf gesendet wird. Ein Browser sendet an jeweils eine Machine. Zum Wechseln musst du zuerst die Verbindung trennen.

Eine Machine auf deinem eigenen Computer benötigt eine `https`-Adresse. Beim Verbinden fragt die Erweiterung nach Zugriff auf diese Adresse.

Hast du die Erweiterung vor ihrer Veröffentlichung im Store manuell aus einer ZIP-Datei installiert? Entferne diese Version und installiere die aus dem Store. Nur die Version aus dem Store wird automatisch aktualisiert. Verbinde sie danach erneut.

## In der Erweiterung

Die Schaltfläche der Erweiterung zeigt die zuletzt gesendeten Seiten. Mit „**Entfernen**“ löschst du eine Seite von deiner Machine. Mit „**Website ausschließen**“ wird eine Website ab dann nicht mehr erfasst. „**Pausieren**“ stoppt das Lesen, bis du es wieder aktivierst. Besuche während der Pause werden nie gesendet.

Wenn du den Browserverlauf in deinem Browser löschst, werden dieselben Seiten auch von deiner Machine entfernt. Sie kommen nicht zurück, auch nicht, wenn du die Verbindung erneut herstellst. Ein späterer Besuch der Seite wird wieder erfasst. Wenn du den gesamten Verlauf löschst, wird er auch dort vollständig entfernt.

## Browser entfernen

Öffne im Dashboard „**Verbindungen**“, dann „Browserverlauf“, und wähle neben dem Browser „**Entfernen**“. Der Browser sendet dann sofort nichts mehr. Was er bereits übertragen hat, bleibt erhalten.

Mit „**Trennen**“ in der Erweiterung erreichst du dasselbe direkt im Browser. Wenn deine Machine nicht erreichbar ist, weist die Erweiterung darauf hin und versucht es automatisch erneut. Wenn du den Browserverlauf auf seiner Karte trennst, werden alle Browser getrennt. Das passiert auch, wenn du deine Machine aus einem Backup wiederherstellst. Verbinde dann jeden Browser erneut.
