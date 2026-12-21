---
title: Sharing-Regeln
area: fleet
summary: Was deine Machine pro Fleet und Frageart beantworten darf. Erst mich fragen, Immer oder Nie, und ob Namen genannt werden dürfen.
covers:
code: machine/fleet/core.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: c280dbcaca274aa8
---
## Regeln festlegen

Lege fest, was deine Machine deiner Fleet mitteilt. Öffne im Tab **Fleet** den Bereich **Teilen**. Für jede Frageart gibt es eine Regel:

- **Erst mich fragen**: Du siehst jede Frage und entscheidest.
- **Immer**: Deine Machine antwortet selbst.
- **Nie**: Sie sagt Nein.
- **Namen**: Legt fest, ob die Antwort sagen darf, wer es war, etwa den Namen eines Gasts, oder Namen weglässt.

Deine Machine teilt nie eine ganze E-Mail oder den Inhalt deiner Meetings. In deiner Familie sind **Fragen** (wie „Gibt es Neuigkeiten zum Teppich?“) auf „Erst mich fragen“ oder „Nie“ eingestellt. „Immer“ gilt nur für eine Person auf einmal: siehe [Familie](family.md#always-for-one-person). Mit **Für jemanden anders? Füge eine Ausnahme hinzu** legst du eine Regel für eine einzelne Person fest.

Regeln lassen sich nur im Dashboard ändern, nie über eine Nachricht. Nach einer Wiederherstellung, bei der du dich dafür entschieden hast, ohne ein Journal zu arbeiten, dem die Machine vertrauen kann, bleibt eine Regel auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** wählst. Das gilt auch in einer Work Fleet.

## In einer Work Fleet

In einer Standard Work Fleet gibt es für „Wer kennt wen?“, den Meeting-Kontext und die Zuständigkeit für gemeinsame E-Mails nur **Immer** und **Nie**. Mit **Immer** antwortet deine Machine nur mit dem, was der [Team Graph](team-graph.md) bereits mit deinem Team teilt, und nennt nur Personen, die dort geteilt werden. Eine als **Erst mich fragen** gespeicherte Regel funktioniert wie **Immer**.

Solange der Team Graph nichts teilt, bleiben „Wer kennt wen?“ und der Meeting-Kontext ebenfalls auf **Erst mich fragen**. Das gilt auch für eine vorsichtige Fleet. Siehe [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## Wenn jemand zum ersten Mal fragt

Eine Frage, für die du gebraucht wirst, kommt als Aufgabe mit den Optionen **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie teilen**.
