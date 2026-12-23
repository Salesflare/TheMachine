---
title: Mistral
area: connections
summary: Nutze deine Machine mit den Modellen von Mistral und einem API-Schlüssel von Mistral. Le Chat Pro enthält API-Guthaben.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## Wofür es da ist

Mistral ist ein europäischer KI-Anbieter. Mit einem Mistral-API-Schlüssel liest deine Machine Inhalte und erstellt Entwürfe mit den Modellen von Mistral. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an Mistral, über dein Konto und gemäß den Nutzungsbedingungen von Mistral. Wenn du stattdessen Inklusive KI auswählst, läuft sie auf Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden.

## API-Schlüssel erstellen

Mistral bietet keine Anmeldung für andere Apps an. Deshalb funktioniert es mit einem API-Schlüssel. Öffne in der [Mistral-Konsole](https://console.mistral.ai/) den Bereich für API-Schlüssel und erstelle einen. Le Chat Pro enthält monatliches API-Guthaben. Danach rechnet Mistral jede Nutzung einzeln ab.

## Verbinden

Wenn deine Machine gehostet ist, öffne deine Einrichtungsseite, gehe zu „Deine KI“ und öffne **Andere KI-Dienste**. Wähle Mistral als Anbieter, füge den Schlüssel ein und klicke auf **Schlüssel speichern**. Der Schlüssel wird zuerst bei Mistral geprüft. Anschließend testet deine Machine ihn mit einer winzigen Anfrage. Bei einem ungültigen Schlüssel erscheint direkt eine Fehlermeldung und es wird nichts gespeichert.

Mistral Large wird zum Hauptmodell. Mistral Small steht ebenfalls zur Verfügung. Es ist günstiger und eignet sich für Chats oder als Ausweichmodell.

Auf deinem eigenen Computer findest du weitere Informationen in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Nutzung

Unter **Einstellungen** steht bei **Modell** „Verwendet deinen Mistral-API-Schlüssel“. Für einen API-Schlüssel gibt es keine Nutzungslimits. Deshalb wird die Hintergrundarbeit nie dafür pausiert. Weitere Informationen findest du unter [Modell](model.md).

## Entfernen

Öffne auf deiner Einrichtungsseite unter „Deine KI“ **Schlüssel** und klicke neben Mistral auf **Entfernen**. Der Schlüssel wird von deiner Machine gelöscht. Wenn Mistral dein Hauptmodell ausgeführt hat, übernimmt ein anderes verbundenes Modell. Um den API-Schlüssel selbst zu widerrufen, lösche ihn in der Mistral-Konsole.
