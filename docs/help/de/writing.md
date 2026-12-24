---
title: Schreiben
area: settings
summary: Deine E-Mail-Signaturen und ein paar Zeilen pro Kanal dazu, wie du schreibst. Entwürfe richten sich danach.
covers: settings:writing
code: dashboard.html, machine/sending/signatures.py, machine/authorship.py, machine/learning/loop.py
order: 3
keywords: tone, style, voice, write like me, sound like me, my style, wording, formal, informal
translated: 82e30297e2a9a95d
---
## Signaturen

Unter **Einstellungen** und **Schreiben** hat jedes E-Mail-Konto eine Signatur für deine ausgehenden E-Mails. **Aus Gmail importieren** übernimmt die Signatur aus Gmail. Für Outlook findest du sie mit **In gesendeter Mail suchen** in deinen gesendeten Nachrichten. Passe sie nach Wunsch an und klicke auf **Speichern**. Die Schaltfläche erscheint, sobald du etwas änderst.

## Wie du schreibst

Ein paar Zeilen pro Kanal, etwa für E-Mail oder Slack, und eine für alle Kanäle. Entwürfe richten sich danach. Die Zeilen werden anhand deiner Nachrichten, Notizen und Änderungen automatisch aktualisiert. Ändere eine Zeile und klicke auf **Speichern**, oder **Entfernen**.

Solange sie deinen Schreibstil noch nicht kennt, hält die KI Entwürfe schlicht: kurze Sätze, einfache Wörter und ungefähr so lang wie die Nachricht, auf die sie antworten. Wenn du länger oder formeller schreibst, haben deine Zeilen Vorrang.

Eine Chat-Antwort, etwa für WhatsApp, Telegram, Slack oder Teams, ist ungefähr so lang wie deine letzten Nachrichten dort. Wenn du mit der Person schon genug geschrieben hast, orientiert sich die Antwort an euren Nachrichten. Gibt es keine Beispiele, bleibt sie ein oder zwei Zeilen lang.

Am schnellsten bringst du der KI deinen Schreibstil bei, indem du einen Entwurf vor dem Senden bearbeitest. Sie lernt aus deinen Änderungen.

Sie lernt nur aus Texten, die du selbst geschrieben hast. Bei E-Mails berücksichtigt sie deine gesendeten Nachrichten. Ein Entwurf, den du unverändert sendest, zählt nie als dein Schreibstil, auch wenn du die vorbereitete Alternative ausgewählt hast.

Hast du OpenClaw schon einmal verwendet? Entwürfe nutzen die Einstellung `USER.md` daraus, nicht `AGENTS.md` oder `SOUL.md`. Regeln dazu, wie Entwürfe formuliert werden, kannst du in `USER.md` belassen oder mit **Änderungen anfragen** mitteilen.

### Die KI lernt weiter

Etwa zweimal am Tag prüft sie, ob es genügend Neues gibt. Dafür berücksichtigt sie bearbeitete Entwürfe, verworfene oder zurückgestellte Aufgaben und Korrekturen im Chat einer Aufgabe. Anschließend nimmt sie ein paar kleine Anpassungen an deinem Schreibstil, deinen Regeln und Fakten vor. Wenn dein Tariflimit knapp wird, pausieren diese Prüfungen.

Unter **Lernen** > **Änderungen** siehst du jede Anpassung und den Grund dafür. Mit **Rückgängig** machst du sie rückgängig. Zeilen, die du selbst geschrieben hast, bleiben unverändert.

### Wenn eine Zeile nicht stimmt

Korrigiere sie direkt an der Stelle, an der du sie siehst:

- Ändere unter **Einstellungen** > **Schreiben** den Text im Feld des jeweiligen Kanals und klicke auf **Speichern**. Deine Formulierung bleibt dann erhalten.
- Oder schreib es in den Chat einer beliebigen Aufgabe, zum Beispiel: „Ich schreibe nur Satzanfänge klein, keine Namen.“ Im Chat erscheint **In „Wie du schreibst“ gespeichert** mit der Option **Bearbeiten**.
- Unter **Lernen** > **Was ich gelernt habe** findest du ebenfalls jede Zeile, jeweils mit **Bearbeiten**.

Formuliere genau: Entwürfe halten sich wortwörtlich an diese Zeilen. „Alles kleinschreiben“ allein schreibt auch Namen klein. „Satzanfänge klein, Namen weiterhin groß“ tut das nicht. Schreibgewohnheiten gelten nur für den jeweiligen Kanal. Eine Gewohnheit aus einem Chat wirkt sich also nie auf deine E-Mails aus.
