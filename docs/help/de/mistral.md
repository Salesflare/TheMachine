---
title: Mistral
area: connections
summary: Nutze deine Machine mit Mistrals Modellen und einem API-Schlüssel von Mistral. Le Chat Pro enthält API-Guthaben.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## Wofür du Mistral nutzen kannst

Mistral ist ein europäischer KI-Anbieter. Mit einem Mistral-API-Schlüssel liest deine Machine Mails und verfasst Entwürfe mit Mistrals Modellen. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an Mistral, über dein Konto und nach den dort geltenden Bedingungen. Wenn du stattdessen die enthaltene KI auswählst, läuft sie über Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden.

## Schlüssel erstellen

Mistral bietet keine Anmeldung für andere Apps an. Deshalb funktioniert es mit einem API-Schlüssel. Öffne in der [Mistral-Konsole](https://console.mistral.ai/) den Bereich für API-Schlüssel und erstelle einen Schlüssel. Le Chat Pro enthält monatliches API-Guthaben. Danach berechnet Mistral die Nutzung.

## Verbinden

Öffne auf einer gehosteten Machine deine Einrichtungsseite, gehe zu „Deine KI“ und öffne **Andere KI-Dienste**. Wähle Mistral als Anbieter aus, füge den Schlüssel ein und klicke auf **Schlüssel speichern**. Zuerst wird der Schlüssel bei Mistral geprüft. Anschließend testet ihn deine Machine mit einer winzigen Anfrage. Ein falscher Schlüssel wird direkt angezeigt und nicht gespeichert.

Mistral Large wird zum Hauptmodell. Mistral Small ist ebenfalls verfügbar. Es ist eine günstigere Option für Chats oder als Ausweichmodell.

Wenn du deinen eigenen Computer verwendest, findest du weitere Informationen in der [Anleitung zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Nutzung

Unter **Einstellungen** und **Modell** steht „Verwendet deinen Mistral-API-Schlüssel“. Ein API-Schlüssel hat keine Nutzungslimits. Deshalb wird die Hintergrundarbeit nie wegen eines Limits angehalten. Weitere Informationen findest du unter [Modell](model.md).

## Entfernen

Klicke auf deiner Einrichtungsseite unter „Deine KI“ neben Mistral in **Schlüssel** auf **Entfernen**. Der Schlüssel wird von deiner Machine gelöscht. Wenn Mistral dein Hauptmodell ausgeführt hat, übernimmt ein anderes verbundenes Modell. Um den Schlüssel selbst zu widerrufen, lösche ihn in der Mistral-Konsole. Bis dahin funktioniert er weiterhin. Auch ältere verschlüsselte Backups deiner Machine können ihn enthalten, bis sie ablaufen.
