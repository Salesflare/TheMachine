---
title: Mistral
area: connections
summary: Nutze deine Machine mit Mistrals Modellen und einem API-Schlüssel von Mistral. Le Chat Pro enthält API-Guthaben.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## Wofür

Mistral ist ein europäischer KI-Anbieter. Mit einem Mistral-API-Schlüssel liest deine Machine Mails und erstellt Entwürfe mit Mistrals Modellen. The Machine hat keine eigene KI: Anfragen gehen direkt an Mistral, über dein Konto und gemäß deren Bedingungen.

## API-Schlüssel erstellen

Mistral bietet keine Anmeldung für andere Apps an. Deshalb brauchst du einen API-Schlüssel. Öffne in der [Mistral-Konsole](https://console.mistral.ai/) den Bereich für API-Schlüssel und erstelle einen. Le Chat Pro enthält monatliches API-Guthaben. Danach stellt Mistral die Nutzung in Rechnung.

## Verbinden

Öffne auf einer gehosteten Machine deine Einrichtungsseite, gehe zu „Deine KI“ und öffne **Weitere KI-Dienste**. Wähle Mistral als Anbieter aus, füge den Schlüssel ein und tippe auf **Schlüssel speichern**. Der Schlüssel wird zuerst von Mistral überprüft. Danach testet deine Machine ihn mit einer winzigen Anfrage. Bei einem ungültigen Schlüssel wird dort eine Fehlermeldung angezeigt, und es wird nichts gespeichert.

Mistral Large wird zum Hauptmodell. Mistral Small ist ebenfalls verfügbar, als günstigere Option für Chats oder als Ausweichmodell.

Auf deinem eigenen Computer findest du weitere Informationen in der [Anleitung zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Nutzung

Unter **Einstellungen** steht bei **Modell** „Verwendet deinen Mistral-API-Schlüssel“. Ein API-Schlüssel hat keine Nutzungslimits. Deshalb wird die Hintergrundarbeit nie unterbrochen. Weitere Informationen findest du unter [Modell](model.md).

## Entfernen

Tippe auf deiner Einrichtungsseite unter „Deine KI“ neben Mistral unter **Schlüssel** auf **Entfernen**. Der Schlüssel wird von deiner Machine gelöscht. Wenn Mistral dein Hauptmodell war, übernimmt ein anderes verbundenes Modell. Um den API-Schlüssel selbst zu widerrufen, lösche ihn in der Mistral-Konsole.
