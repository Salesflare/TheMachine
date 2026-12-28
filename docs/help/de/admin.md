---
title: Papierkram
area: graph
summary: Was du bestellt hast, was du noch zurückgeben kannst, was unter Garantie steht, deine Abos und Verträge und alle Käufe aus deinen E-Mails.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: e7044095bec12566
---
**Papierkram** ist ein Experiment. Wenn er auf deiner Machine aktiviert ist, erscheint er in der Seitenleiste. Alles bleibt privat: Nichts davon wird mit einem Team oder einer Fleet geteilt.

Deine Machine findet Bestellungen, Rechnungen, Belege, Pakete und Garantien in deinen E-Mails und fasst in einer Zeile zusammen, was zusammengehört. Du musst nichts eintragen.

## Was auf der Seite zu sehen ist

- **Unterwegs**: Pakete, die noch nicht angekommen sind. Pakete, die du abholen musst, stehen ganz oben. Dazu siehst du den vom Shop genannten Tag und, sofern der Zusteller einen anbietet, einen Link zur Sendungsverfolgung. Ein Paket, zu dem es einen Monat lang keine Nachricht gab, verschwindet aus dieser Liste.
- **Rückgabe möglich**: bis zu welchem Tag du einen Kauf zurückgeben kannst. Was zuerst abläuft, steht oben. Wenn in einer E-Mail nur „30 Tage ab Lieferung“ steht, wird der Tag berechnet und in der Zeile entsprechend gekennzeichnet.
- **Unter Garantie**: bis wann die Garantie gilt. Die Garantie und die Rechnung sind mit einem Fingertipp erreichbar.
- **Abos und Verträge**: wofür du regelmäßig zahlst, wann die nächste Zahlung fällig ist, wie viel es kostet und was es im Jahr insgesamt kostet. Was am dringendsten deine Aufmerksamkeit braucht, steht oben: eine auslaufende Testphase, der letzte Tag zum Kündigen oder eine Preiserhöhung.
- **Alle Käufe**: die neuesten zuerst. Suche nach Produkt, Shop, Bestellnummer oder Seriennummer.

Tippe auf eine Zeile, um zu sehen, was über den Kauf bekannt ist und in welcher E-Mail es steht. Auch die Dateien kannst du von dort aus öffnen.

Deine Machine liest zuerst nach und nach das letzte Jahr deiner E-Mails, beginnend mit den letzten zwei Monaten. Bei deinem eigenen ChatGPT-Abo dauert das ein bis zwei Tage, bei Included AI ein paar Wochen. Auf der Seite siehst du, wie weit sie ist und wann der Rest verfügbar ist.

## Abos

Die Liste enthält alles, was deine Machine in deinen E-Mails gefunden hat, und alles, was die Routine **Abos und Testphasen** gefunden hat, jeweils nur einmal. Auch Verträge für Strom, Wasser, Internet und Handy stehen darin. Wenn die Jahresrechnung deinen Verbrauch angibt, wird er ebenfalls angezeigt.

Öffne ein Abo und tippe auf **Behalten** oder **Kündigen**. Damit triffst du zugleich die Entscheidung für die Aufgabe der Routine: Was du hier behältst, wird dort nicht erneut abgefragt, solange sich der Preis nicht ändert. **Kündigen** öffnet die Kündigungsseite des Anbieters oder erstellt einen Entwurf mit der Bitte um Kündigung. Er wird erst gesendet, wenn du ihn abschickst.

Was abgelaufen ist oder wofür keine Zahlungen mehr anfallen, verschwindet von selbst aus der Liste.

## Wenn etwas nicht stimmt

Tippe bei einer Zeile auf ✕ oder öffne sie und tippe auf **Nicht richtig**. In den Listen über **Alle Käufe** wird der Eintrag nur aus dieser Liste entfernt. Unter **Alle Käufe** wird der ganze Kauf entfernt. Er bleibt ausgeblendet, auch wenn neue E-Mails eingehen. Mit **Rückgängig** kannst du ihn wiederherstellen.

**Unsicher** zeigt dir, was du selbst klären kannst. Öffne die Zeile:

- In keiner E-Mail steht, dass der Kauf angekommen ist: Trage den letzten Tag ein, an dem du ihn zurückgeben kannst.
- Es gibt nur eine Rechnung von einem Absender, von dem du sonst nie etwas bekommen hast: Tippe auf **Das gehört mir** oder **Nicht richtig**.

Bei einem Betrag ohne eindeutige Währung wird das Währungssymbol aus der E-Mail übernommen, zum Beispiel $24.00, außer andere Bestellungen beim Shop oder das Land des Shops verraten, um welchen Dollar es sich handelt.

## Verspätete Pakete

Wenn ein Paket mindestens drei Tage nach dem vom Shop genannten Tag noch nicht angekommen ist und der Shop sich seitdem nicht gemeldet hat, bekommst du eine Aufgabe, um nachzufragen, wo es ist. Sie wird automatisch geschlossen, sobald das Paket ankommt oder der Shop schreibt.

Eine Rechnung wird nur dann als bezahlt angezeigt, wenn es einen Beleg oder einen anderen Nachweis gibt. Wenn du eine E-Mail löschst, werden auch die daraus stammenden Informationen gelöscht.

Auch Ask beantwortet Fragen dazu, zum Beispiel: „Wo habe ich mein Handy gekauft und was hat es gekostet?“
