---
title: Gesundheit der Machine
area: connections
summary: Das eigene Protokoll deiner Machine, damit sie Probleme erkennt. Es wird nur gelesen.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: b4accfe20895b234
---
## Was sie liest

Das eigene Protokoll deiner Machine: fehlgeschlagene Durchläufe, abgelehnte Übergaben, nicht gesendete Telegram-Nachrichten und Fehler von The Machine selbst. Eine Aufgabe informiert dich, wenn etwas behoben werden muss.

Eine Aufgabe kann erscheinen, wenn lokale Einträge bestätigen, dass deine Nachricht im privaten Chat mit dem Telegram-Bot unbeantwortet blieb. Vielleicht hat die Machine angehalten, bevor sie geantwortet hat, oder Telegram konnte die Nachricht nicht zustellen. Die Aufgabe nennt Datum und Uhrzeit deiner Nachricht. Öffne den Chat und antworte auf deine ursprüngliche Nachricht. Der Text deiner Anfrage bleibt bei der Überprüfung außen vor.

Solange eine Antwort noch einmal gesendet werden kann oder unklar ist, ob sie zugestellt wurde, bleibt der Hinweis in „Gesundheit der Machine“. Wird später bestätigt, dass eine Antwort zugestellt wurde, wird die Aufgabe automatisch geschlossen.

Auf deinem eigenen Computer kann „Gesundheit der Machine“ auch **Die letzte Aktualisierung fertig installieren** anzeigen: Ein Teil eines Updates benötigt nachts einen kurzen Neustart, und das hat mehrere Nächte lang nicht geklappt. Frag im Chat danach, dann erledigt The Machine das. Die Aufgabe wird automatisch geschlossen, sobald dieser Teil installiert ist.

Wenn das nächtliche Update fehlschlägt oder deine Machine seit über einer Woche nicht mehr aktualisiert wurde (der Computer ist jede Nacht ausgeschaltet oder im Ruhezustand, etwas läuft jede Nacht oder das Update ist deaktiviert), erhältst du eine Aufgabe mit dem Hinweis **Das Update muss überprüft werden** und dem Grund dafür. Deine Version funktioniert weiter. Frag im Chat danach, dann kümmert sich The Machine darum. Die Aufgabe wird automatisch geschlossen, sobald das Update installiert ist.

## Korrekturen, die ein Update beiseitegelegt hat

Wenn The Machine ein Update installiert und eine ihrer eigenen Korrekturen nicht mehr zur neuen Version passt, legt das Update diese Korrektur beiseite und fährt fort. So bleibt deine Machine immer auf dem aktuellen Stand. Eine Aufgabe mit dem Hinweis **Eine vom Update beiseitegelegte Korrektur erneut anwenden** nennt die Korrektur.

Mit **Neu machen** lässt du deine Machine die Korrektur in der neuen Version erneut erstellen, wie bei jeder ihrer eigenen Korrekturen: Du siehst die Änderung und tippst auf **Korrektur zusammenführen**. Sobald sie zusammengeführt ist, wird die alte Version entfernt. Du kannst die Aufgabe auch schließen.

## Deine eigenen Dateien, die ein Update behalten hat

Wenn eine neue Version eine Datei mit demselben Namen enthält wie eine Datei, die du selbst hinzugefügt hast, benennt das Update deine Datei um, statt sie zu überschreiben, und fährt fort. Eine Aufgabe zeigt an, wie viele Dateien behalten wurden, und listet jeweils den alten und den neuen Namen auf. Schließe sie, sobald du die Namen überprüft hast.

## Was sie kann

Sie prüft lokale Einträge. Sie sendet keine Nachrichten erneut.

## Verbinden

- Auf einer gehosteten Machine findest du sie auf deiner Einrichtungsseite unter **Weitere Quellen** als „Gesundheit der Machine“. Eine pro Machine.
- Auf deinem eigenen Computer: **Verbindungen**, **Andere**, „Gesundheit der Machine“. Oder führe `assistant connect gateway` aus.

## Entfernen

- Im Dashboard: **Verbindungen** öffnen, **Details** und dann **Trennen**.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch daneben auf **Entfernen** tippen.

Du musst sie nirgendwo sonst deinstallieren.
