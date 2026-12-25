---
title: GitHub
area: connections
summary: Prüfe Review-Anfragen, Erwähnungen, Zuweisungen und Antworten. Erstellt Issues nur, wenn du bestätigst.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: c8e25b1286741b48
---
## Was gelesen wird

Deine GitHub-Benachrichtigungen: Review-Anfragen, Erwähnungen, Zuweisungen und Antworten. Sie werden nie als gelesen markiert.

## Fehlgeschlagene Checks

Fehlgeschlagene Checks (GitHub Actions) werden nur abgerufen, wenn du eine [Routine](routines.md) hast, die darauf reagiert, zum Beispiel „Wenn ein Check auf main in GitHub fehlschlägt, sag mir, was kaputt ist und warum“. Sie gehen nur an diese Routine und werden nie von selbst zu Aufgaben.

- Wo gesucht wird: im Standard-Branch der Repositories, in die in den letzten zwei Wochen gepusht wurde, bis zu 20. Nenne in der Routine ein Repository oder einen Branch, um stattdessen dort zu suchen. Die Verbindung sieht, was du auch siehst, wenn du dich bei GitHub anmeldest, und benötigt keinen zusätzlichen Zugriff.
- Was zählt: eine Meldung pro Commit, unabhängig davon, wie viele Checks fehlschlagen. Wenn ein fehlgeschlagener Check erneut ausgeführt wird, kommt keine weitere Meldung dazu. Checks auf Pull Requests zählen nicht.
- Wann: Die Verbindung sucht alle 10 Minuten und liest das Ende des Protokolls des fehlgeschlagenen Checks aus, um den Grund zu nennen. Wenn du die Routine pausierst oder stoppst, wird nicht weiter gesucht.

## Was sie tun kann

Das Lesen ändert nichts auf GitHub. Wenn eine Aufgabe mit einem GitHub-Schritt endet, zum Beispiel mit dem Erstellen eines Issues, steht das in der Aufgabe. Der Schritt wird erst ausgeführt, wenn du auf **Bestätigen** tippst oder genau das im Chat der Aufgabe angefordert hast. Screenshots werden über den Browser deiner Machine hinzugefügt. Ohne GitHub-Verbindung weist die Aufgabe darauf hin, dass sie den Browser verwendet, und zeigt **GitHub verbinden**.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne **Verbindungen**, dann **Code**, und wähle GitHub aus.
2. Wähle **Arbeit** oder **Privat** und tippe auf **Mit GitHub anmelden**.
3. Tippe auf **GitHub öffnen ↗**, gib den angezeigten Code ein und erteile die Berechtigung. Die Verbindung wird automatisch hergestellt.

Auf deiner Einrichtungsseite unter app.themachine.computer/setup findest du dieselbe Anmeldemöglichkeit unter **Weitere Quellen**.

Auf deinem eigenen Computer:

1. Öffne **Verbindungen**, dann **Code**, und wähle GitHub aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat** und tippe auf **Verbinden**.
3. Wenn du dazu aufgefordert wirst, tippe auf **GitHub öffnen ↗**, gib den Code ein und erteile die Berechtigung. Die Verbindung wird automatisch hergestellt.

Oder führe `assistant connect github` aus und bestätige deine GitHub-Anmeldung.

## Verbindung trennen

- Öffne **Verbindungen**, dann GitHub, **Details** und **Trennen**. Die Verbindung liest dann nichts mehr. Bereits abgerufene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** tippen.

## Auf GitHub deinstallieren

Öffne auf GitHub Einstellungen, Anwendungen und Autorisierte OAuth-Apps und widerrufe den Zugriff von GitHub CLI. Auf deinem eigenen Computer wirst du damit auch bei `gh auth logout` abgemeldet.
