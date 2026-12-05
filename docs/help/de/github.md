---
title: GitHub
area: connections
summary: Prüfe Review-Anfragen, Erwähnungen, Zuweisungen und fehlgeschlagene CI-Läufe. Issues werden nur erstellt, wenn du bestätigst.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## Was sie liest

Deine GitHub-Benachrichtigungen: Review-Anfragen, Erwähnungen, Zuweisungen, Antworten und fehlgeschlagene CI-Läufe. Sie markiert sie nie als gelesen.

## Was sie tun kann

Das Lesen ändert nichts auf GitHub. Wenn eine Aufgabe mit einem GitHub-Schritt endet, zum Beispiel mit dem Erstellen eines Issues, steht das in der Aufgabe. Der Schritt wird erst ausgeführt, wenn du auf **Bestätigen** tippst oder im Chat der Aufgabe genau darum gebeten hast. Screenshots werden über den Browser deiner Machine hochgeladen. Ohne verbundene GitHub-Integration weist die Aufgabe darauf hin, dass sie den Browser verwendet, und zeigt **GitHub verbinden** an.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne **Verbindungen**, dann **Code**, und wähle GitHub aus.
2. Wähle **Arbeit** oder **Privat** und klicke auf **Mit GitHub anmelden**.
3. Klicke auf **GitHub öffnen ↗**, gib den angezeigten Code ein und erteile die Berechtigung. Die Verbindung wird automatisch hergestellt.

Auf deiner Einrichtungsseite unter app.themachine.computer/setup findest du dieselbe Anmeldung unter **Weitere Quellen**.

Auf deinem eigenen Computer:

1. Öffne **Verbindungen**, dann **Code**, und wähle GitHub aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat** und klicke auf **Verbinden**.
3. Wenn du dazu aufgefordert wirst, klicke auf **GitHub öffnen ↗**, gib den Code ein und erteile die Berechtigung. Die Verbindung wird automatisch hergestellt.

Oder führe `assistant connect github` aus und bestätige deine GitHub-Anmeldung.

## Verbindung entfernen

- Öffne **Verbindungen**, dann GitHub, **Details** und **Trennen**. Danach werden keine weiteren Daten gelesen. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben GitHub auf **Entfernen** klicken.

## Auf GitHub deinstallieren

Öffne auf GitHub „Einstellungen“, „Anwendungen“ und „Autorisierte OAuth-Apps“ und widerrufe den Zugriff von GitHub CLI. Auf deinem eigenen Computer wirst du damit auch von `gh auth logout` abgemeldet.
