---
title: Papierkram
area: graph
summary: Was du bestellt hast, was du noch zurückgeben kannst und bis wann, was unter Garantie steht und alle Käufe, direkt aus deinen E-Mails.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: 3d5a9fae82eca10d
---
**Papierkram** ist ein Experiment. Wenn er auf deiner Machine aktiviert ist, erscheint er in der Seitenleiste. Alles bleibt privat: Nichts davon wird mit einem Team oder einer Fleet geteilt.

Deine Machine findet Bestellungen, Rechnungen, Belege, Pakete und Garantien in deinen E-Mails und fasst in einer Zeile zusammen, was zusammengehört. Du musst nichts eintragen.

## Was auf der Seite zu sehen ist

- **Unterwegs**: Pakete, die noch nicht angekommen sind. Pakete, die du abholen musst, stehen ganz oben. Dazu siehst du den vom Shop genannten Tag und, sofern der Zusteller einen anbietet, einen Link zur Sendungsverfolgung. Ein Paket, zu dem es einen Monat lang keine Nachricht gab, verschwindet aus dieser Liste.
- **Rückgabe möglich**: bis zu welchem Tag du einen Kauf zurückgeben kannst, wobei der früheste Tag ganz oben steht. Wenn in einer E-Mail nur „30 Tage ab Zustellung“ steht, wird der Tag berechnet und das in der Zeile angegeben.
- **Unter Garantie**: bis wann die Garantie gilt. Die Garantie und die Rechnung sind mit einem Fingertipp erreichbar.
- **Alle Käufe**: die neuesten zuerst. Suche nach Produkt, Shop, Bestellnummer oder Seriennummer.

Tippe auf eine Zeile, um zu sehen, was über den Kauf bekannt ist und in welcher E-Mail es steht. Auch die Dateien kannst du von dort aus öffnen.

Zunächst liest deine Machine nach und nach das vergangene Jahr ein, beginnend mit den letzten zwei Monaten. Das dauert ein paar Wochen. Auf der Seite siehst du, wie weit sie ist.

## Wenn etwas nicht stimmt

Tippe in einer Zeile auf ✕ oder öffne sie und tippe auf **Nicht richtig**. In den ersten drei Listen wird der Eintrag dadurch nur aus dieser Liste entfernt. Unter **Alle Käufe** wird der ganze Kauf entfernt. Er bleibt ausgeblendet, auch wenn weitere E-Mails dazukommen. Mit **Rückgängig** holst du ihn zurück.

**Unsicher** zeigt dir, was du selbst klären kannst. Öffne die Zeile:

- Es gibt keine E-Mail, die bestätigt, dass das Paket angekommen ist: Trag den letzten Tag ein, an dem du den Kauf zurückgeben kannst.
- Es gibt nur eine Rechnung von einem Absender, von dem du sonst nie etwas bekommen hast: Tippe auf **Das gehört mir** oder **Nicht richtig**.

Bei einem Betrag ohne eindeutige Währung wird das Währungssymbol aus der E-Mail übernommen, zum Beispiel $24.00, außer andere Bestellungen beim Shop oder das Land des Shops verraten, um welchen Dollar es sich handelt.

## Verspätete Pakete

Wenn ein Paket mindestens drei Tage nach dem vom Shop genannten Tag noch nicht angekommen ist und der Shop sich seitdem nicht gemeldet hat, bekommst du eine Aufgabe, um nachzufragen, wo es ist. Sie wird automatisch geschlossen, sobald das Paket ankommt oder der Shop schreibt.

Eine Rechnung wird nur dann als bezahlt angezeigt, wenn es einen Beleg oder einen anderen Nachweis gibt. Wenn du eine E-Mail löschst, werden auch die daraus stammenden Informationen gelöscht.

Auch Ask beantwortet Fragen dazu, zum Beispiel: „Wo habe ich mein Handy gekauft und was hat es gekostet?“
