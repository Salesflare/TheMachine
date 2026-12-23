---
title: Machine-Status
area: connections
summary: Das eigene Protokoll deiner Machine, damit sie Probleme selbst erkennt. Es ist schreibgeschützt.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: fedb39372df30011
---
## Was sie liest

Das eigene Protokoll deiner Machine: fehlgeschlagene Abläufe, abgelehnte Übergaben, Telegram-Nachrichten, die nicht gesendet wurden, und Fehler von The Machine selbst. Eine Aufgabe informiert dich, wenn etwas behoben werden muss.

Eine Aufgabe kann erscheinen, wenn lokale Einträge bestätigen, dass deine Nachricht im privaten Telegram-Bot-Chat unbeantwortet geblieben ist. The Machine hat möglicherweise vor dem Senden einer Antwort angehalten, oder Telegram konnte sie nicht zustellen. Die Aufgabe nennt Datum und Uhrzeit deiner Nachricht. Öffne den Chat und antworte auf deine ursprüngliche Nachricht. Der Text deiner Anfrage bleibt von der Überprüfung ausgeschlossen.

Solange ein erneuter Antwortversuch noch möglich ist oder unklar ist, ob die Antwort zugestellt wurde, bleibt der Hinweis im Machine-Status. Wird die Antwort später bestätigt, wird die Aufgabe automatisch geschlossen.

Auf deinem eigenen Computer kann der Machine-Status auch **Die letzte Aktualisierung fertig installieren** anzeigen: Ein Teil eines Updates muss nachts kurz neu gestartet werden, und das hat einige Nächte lang nicht geklappt. Frag im Chat danach, dann schließt The Machine die Installation ab. Die Aufgabe schließt sich automatisch, sobald dieser Teil installiert ist.

Wenn das nächtliche Update fehlschlägt oder deine Machine seit über einer Woche nicht mehr aktuell war (der Computer ist jede Nacht ausgeschaltet oder im Ruhezustand, etwas läuft jede Nacht oder das Update ist deaktiviert), erhältst du eine Aufgabe mit dem Grund: **Das Update muss überprüft werden**. Sie schließt sich automatisch, sobald das Update installiert ist.

Bei den meisten fehlgeschlagenen Updates musst du nichts tun: In der nächsten Nacht wird es erneut versucht. Wenn du etwas tun kannst, zum Beispiel Node.js aktualisieren oder den Computer neu starten, steht es in der Aufgabe. Du kannst auch im Chat danach fragen, dann kümmert sich The Machine darum.

## Vom Update beiseitegelegte Korrekturen

Wenn The Machine ein Update installiert und eine ihrer eigenen Korrekturen nicht mehr zur neuen Version passt, legt das Update die Korrektur beiseite und fährt fort. So bleibt deine Machine immer auf dem neuesten Stand. Eine Aufgabe mit dem Titel **Eine vom Update beiseitegelegte Korrektur erneut anwenden** nennt die Korrektur.

Mit **Neu machen** lässt du deine Machine die Korrektur für die neue Version erneut erstellen, wie bei jeder eigenen Korrektur: Du siehst die Änderung und tippst auf **„Korrektur zusammenführen“**. Sobald sie zusammengeführt ist, wird die alte Kopie entfernt. Oder schließe die Aufgabe.

## Eigene Dateien, die ein Update behalten hat

Wenn eine neue Version eine Datei mit demselben Namen enthält wie eine Datei, die du selbst hinzugefügt hast, benennt das Update deine Datei um, statt sie zu überschreiben, und fährt fort. Eine Aufgabe nennt die Anzahl der behaltenen Dateien und führt jeweils den alten und den neuen Namen auf. Schließe sie, sobald du die Namen geprüft hast.

## Was sie kann

Sie prüft lokale Einträge. Sie sendet keine Nachrichten erneut.

## Verbinden

- Auf einer gehosteten Machine findest du sie auf der Einrichtungsseite unter **Weitere Quellen** als Machine-Status. Eine pro Machine.
- Auf deinem eigenen Computer: **Verbindungen**, **Andere**, Machine-Status. Oder führe `assistant connect gateway` aus.

## Entfernen

- Im Dashboard: **Verbindungen** öffnen, **Details** und dann **Trennen**.
- Auf einer gehosteten Machine kannst du sie auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.

Du musst sie sonst nirgends deinstallieren.
