---
title: Machine-Status
area: connections
summary: Das eigene Protokoll deiner Machine, damit sie Probleme selbst erkennt. Sie kann es nur lesen.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: c75c98082e880fb9
---
## Was sie liest

Das eigene Protokoll deiner Machine: fehlgeschlagene Abläufe, abgelehnte Übergaben, nicht gesendete Telegram-Nachrichten und Fehler von The Machine. Eine Aufgabe zeigt dir, wenn etwas repariert werden muss.

Eine Aufgabe kann angezeigt werden, wenn lokale Einträge bestätigen, dass deine Nachricht im privaten Telegram-Bot-Chat unbeantwortet blieb. The Machine hat vielleicht angehalten, bevor sie geantwortet hat, oder Telegram konnte die Nachricht nicht zustellen. Die Aufgabe nennt Datum und Uhrzeit deiner Nachricht. Öffne den Chat und antworte auf deine ursprüngliche Nachricht. Der Text deiner Anfrage wird bei der Prüfung nicht angezeigt.

Solange ein erneuter Antwortversuch noch möglich ist oder unklar ist, ob die Nachricht zugestellt wurde, bleibt der Hinweis im Machine-Status. Wird später bestätigt, dass eine Antwort zugestellt wurde, wird die Aufgabe automatisch geschlossen.

Auf deinem eigenen Computer kann Machine-Status dir auch **Die letzte Aktualisierung fertig installieren** anzeigen: Ein Teil eines Updates muss nachts kurz neu gestartet werden, und das hat in einigen Nächten nicht geklappt. Frag im Chat danach, dann schließt The Machine die Installation ab. Die Aufgabe wird automatisch geschlossen, sobald dieser Teil installiert ist.

## Korrekturen, die ein Update beiseitegelegt hat

Wenn The Machine ein Update installiert und eine ihrer eigenen Korrekturen nicht mehr zur neuen Version passt, legt das Update die Korrektur beiseite und fährt fort. So bleibt deine Machine immer auf dem neuesten Stand. Eine Aufgabe namens **Eine vom Update beiseitegelegte Korrektur erneut anwenden** nennt die Korrektur.

Mit **Neu machen** lässt du deine Machine die Korrektur in der neuen Version neu erstellen, wie bei jeder eigenen Korrektur: Du siehst die Änderung und tippst auf **Korrektur zusammenführen**. Sobald sie zusammengeführt ist, wird die alte Kopie entfernt. Oder schließ die Aufgabe.

## Eigene Dateien, die ein Update beibehalten hat

Wenn eine neue Version eine Datei mit demselben Namen enthält wie eine Datei, die du selbst hinzugefügt hast, benennt das Update deine Datei um, statt sie zu überschreiben, und fährt fort. Eine Aufgabe nennt die Anzahl der beibehaltenen Dateien und führt jeden alten und neuen Namen auf. Schließ die Aufgabe, sobald du sie überprüft hast.

## Was sie kann

Sie prüft lokale Einträge. Sie sendet keine Nachrichten erneut.

## Verbinden

- Auf einer gehosteten Machine findest du sie auf deiner Einrichtungsseite unter **Weitere Quellen** unter dem Namen Machine-Status. Eine pro Machine.
- Auf deinem eigenen Computer: **Verbindungen**, **Andere**, Machine-Status. Oder führe `assistant connect gateway` aus.

## Entfernen

- Im Dashboard: **Verbindungen** öffnen, dann **Details** und **Trennen** auswählen.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** tippen.

Anderswo musst du nichts deinstallieren.
