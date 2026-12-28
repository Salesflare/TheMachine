---
title: Trakkr
area: connections
summary: Tägliche Scores dazu, wie KI-Antworten deine Marke erwähnen, von Trakkr. Die Verbindung liest nur.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: d7453e9a607e5249
---
## Was gelesen wird

Die Scores, die Trakkr für deine Marken in KI-Antworten wie ChatGPT, Claude, Perplexity und Gemini erfasst: die letzten 30 Tage ab dem Zeitpunkt der Verbindung und danach jeden neuen Tag.

Für jeden Tag: deinen Sichtbarkeitswert (0 bis 100, je höher, desto früher erwähnen dich KI-Antworten), deine Präsenz (wie viele Antworten dich überhaupt erwähnen), deinen durchschnittlichen Rang und die Erwähnungen sowie die Scores deiner Wettbewerber. Jeden Tag wird außerdem eine Übersicht der letzten 30 Tage aktualisiert, mit deinem Score für jedes KI-Modell und den Websites, die in KI-Antworten am häufigsten zitiert werden.

Frag im Chat nach diesen Zahlen oder finde sie unter „Suche“. Daraus entstehen keine Aufgaben.

## Was die Verbindung kann

Nichts in Trakkr. Die Verbindung liest nur und ändert niemals deine Marken, Prompts oder Einstellungen.

## Was du brauchst

Deine Freigabe bei Trakkr, in einem beliebigen kostenpflichtigen Tarif. Ohne den Scale-Tarif brauchst du keinen API-Schlüssel. Die Verbindung liest bis zu fünf aktive Marken, die du dort sehen kannst.

Wenn dein Tarif Wettbewerber oder zitierte Websites nicht umfasst, werden sie auch hier nicht angezeigt. Beim Scale-Tarif kannst du **Stattdessen einen API-Schlüssel verwenden**.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Statistiken**, Trakkr. Auf deinem eigenen Computer funktioniert auch `assistant connect trakkr`.
2. Lass **Arbeit** ausgewählt (oder wähle **Privat**) und tippe auf **Mit Trakkr anmelden**.
3. Tippe auf **Trakkr öffnen** und erteile dort den Zugriff. Die Verbindung wird automatisch hergestellt. Wenn dein Browser eine Seite anzeigt, die sich nicht öffnet, kopiere ihre Adresse und füge sie hier ein.

Um einen Schlüssel zu verwenden: Tippe auf **Stattdessen einen API-Schlüssel verwenden**. Erstelle einen in Trakkr unter **Exporte**, **API-Schlüssel**, füge ihn ein und tippe auf **Verbinden**.

Deine Marken werden sofort gelesen, und die Verbindung wird nach ihnen benannt. Wenn Trakkr die Anmeldung beendet oder den Schlüssel ablehnt, fordert dich Trakkr unter **Verbindungen** auf, die Verbindung erneut herzustellen. Ein weiterer Trakkr-Arbeitsbereich ist eine eigene Verbindung: Füge ihn mit **+ Hinzufügen** hinzu.

Bereits mit einem Schlüssel verbunden? Melde dich auf dieselbe Weise an. Der Verlauf der Verbindung bleibt erhalten, und es wird nichts doppelt importiert.

## Verbindung entfernen

Im Dashboard: Öffne **Verbindungen**, dann Trakkr und **Details**, und wähle anschließend **Trennen**. Bereits übertragene Daten bleiben erhalten. Eine Anmeldung wird von deiner Machine entfernt. Du kannst sie auch in Trakkr unter **Einstellungen**, **API und MCP** beenden.
