---
title: Papierkram
area: graph
summary: Was du bestellt hast, was du noch zurückgeben kannst, deine Abos und Verträge und alle Käufe aus deinen E-Mails.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: df2dc22d5b7c25f7
---
**Papierkram** erscheint in der Seitenleiste, sobald ein Postfach verbunden ist. Der Bereich bleibt privat: Nichts darin wird mit einem Team oder einer Fleet geteilt.

Deine Machine findet Bestellungen, Rechnungen, Belege, Pakete und Garantien in deinen E-Mails und fasst in einer Zeile zusammen, was zusammengehört. Du musst nichts eintragen.

Eine Bestellung ist eine Zeile, egal wer schreibt: der Marktplatz, der Shop, der dort verkauft, der Zahlungsdienst und der Paketdienst. In der Zeile steht zuerst der Marktplatz, dann der Shop.

Ein Paketdienst nennt oft nur den Shop. Ein Paket gehört zu der Bestellung, deren Nummer in einer deiner E-Mails neben der Paketnummer steht, oder zur einzigen Bestellung dieses Shops, zu der es passen kann. Wenn es zu zwei Bestellungen gehören könnte, bleibt es separat. Sobald es angekommen ist oder sich eine Weile niemand dazu gemeldet hat, findest du es nur noch über die Nummer oder den Paketdienst.

## Was auf der Seite zu sehen ist

Jede Kategorie hat einen eigenen Tab. Tabs ohne Einträge werden nicht angezeigt. Die Suche oben durchsucht alle Käufe.

- **Unterwegs**: Pakete, die noch nicht angekommen sind, und was du noch abholen musst. Oben steht, wann der Shop die Lieferung angekündigt hat. Wo es einen Link zur Sendungsverfolgung gibt, findest du ihn hier. Was schon hätte ankommen sollen, steht separat unter **Sollte inzwischen da sein**.
- **Rücksendungen**: Was angekommen ist und noch zurückgegeben werden kann, mit dem letzten Rückgabetag. Was zuerst abläuft, steht oben. Was du zurückgeschickt hast oder wofür du dein Geld zurückbekommen hast, wird hier nicht angezeigt. Wenn in einer E-Mail nur „30 Tage ab Lieferung“ steht, wird der letzte Tag berechnet und in der Zeile entsprechend gekennzeichnet.
Eine in einer E-Mail erwähnte Garantie findest du im geöffneten Kauf.
- **Abonnements**: Was du regelmäßig bezahlst, mit dem nächsten Zahlungstermin und dem Preis. Oben steht, was am dringendsten ist: eine auslaufende Testphase, die letzte Kündigungsfrist oder eine Preiserhöhung.
- **Gutscheine**: Dazu gehören auch Inspektionen und Bescheinigungen. Geschenkkarten und Shop-Guthaben samt Wert, die nächste Auto- oder Heizkesselinspektion, Genehmigungen und Bescheinigungen. Was zuerst abläuft, steht oben. Tippe auf **Eingelöst**, sobald du einen Gutschein verwendet hast. Rabattcodes aus Werbung werden nicht angezeigt.
- **Alle**: Alle Käufe, die neuesten zuerst. Suche nach Produkt, Shop, Bestellnummer oder Seriennummer.

Tippe auf eine Zeile, um zu sehen, was über den Kauf bekannt ist und in welcher E-Mail es steht. Auch die Dateien kannst du von dort aus öffnen.

Wenn ein Update deiner Machine etwas Neues beibringt, zum Beispiel zu Gutscheinen und Inspektionen, durchsucht sie die bereits gelesenen E-Mails noch einmal, aber nur danach und nur, wenn du sie gerade nicht verwendest.

Deine Machine liest anfangs nach und nach das vergangene Jahr, zuerst die letzten zwei Monate. Sie beginnt nach deinen ersten Aufgaben. Mit Enthaltener KI oder deinem eigenen ChatGPT-Abo dauert es ein bis zwei Tage, mit einem Claude-Abo oder API-Schlüssel bis zu zwei Wochen. Auf der Seite siehst du, wie weit sie ist und wann der Rest verfügbar ist.

Sie liest nur, solange du höchstens die Hälfte deines monatlichen Kontingents für Enthaltene KI verbraucht hast. Danach liest sie nur neue E-Mails. Den Rest liest sie, sobald der nächste Monat beginnt.

Mit deinem eigenen API-Schlüssel liest sie mit einem kleinen, günstigen Modell. Insgesamt kostet das etwa einen Dollar. Wenn dein Anbieter kein ausreichend gutes Modell hat, wird nichts gelesen, bis du auf **Lesen starten** tippst. Auf der Seite siehst du zuerst, was das Lesen des vergangenen Jahres und anschließend neuer E-Mails kostet. Mit einem anderen Hauptmodell fragt sie noch einmal nach.

Bestellungen deiner eigenen Kunden werden hier nicht angezeigt. Auch Rechnungen von Kunden, für die du die Buchhaltung machst, fehlen. Eine Rechnung an ein Unternehmen, das du nicht kennst, zählt nur dann als deine, wenn es nur wenige solcher Unternehmen gibt.

## Wenn ein Paket angekommen ist

Deine Machine markiert ein Paket als angekommen, wenn der Shop oder der Paketdienst das meldet oder wenn du die Rücksendung startest. Viele melden das nicht. Tippe dann auf das Häkchen in der Zeile: **Ist angekommen**. Das Datum wird ab dem angekündigten Liefertag berechnet. Auch eine Rückgabe- oder Garantiefrist, die mit der Lieferung beginnt, startet dann. Mit **Alle als angekommen markieren** markierst du alle Pakete, die inzwischen hätten ankommen sollen.

Eine Woche nach dem angekündigten Liefertag, wenn sich niemand wegen eines Problems gemeldet hat, wird ein Paket einen Monat lang weiter unten im selben Tab unter **Wahrscheinlich angekommen** angezeigt. Tippe auf das Häkchen, wenn es angekommen ist, oder auf **Noch unterwegs**, wenn nicht. Dann erscheint es wieder einen Monat lang weiter oben. Eine neue E-Mail dazu lässt es ebenfalls wieder oben erscheinen. Ein beschädigtes oder verlorenes Paket oder ein Paket, das zum Shop zurückgegangen ist, bleibt höchstens vier Monate lang aufgeführt, bis ein neues verschickt wird oder du dein Geld zurückbekommst.

## Was du selbst hinzufügst

Mit **Kauf hinzufügen** neben der Suche kannst du Käufe hinzufügen, zu denen es keine E-Mail gibt, zum Beispiel von einem Laden um die Ecke oder mit einem Papierbeleg. Gib die Angaben ein oder wähle ein Foto oder PDF des Belegs aus. Deine Machine liest ihn und füllt das Formular aus. Überprüfe die Angaben und speichere sie. Der Beleg bleibt beim Kauf gespeichert.

Öffne einen Kauf, um Angaben hinzuzufügen, die in keiner E-Mail stehen:

- **Garantie oder Seriennummer hinzufügen**: Füge das Garantie-Enddatum, die Seriennummer und die Garantieunterlagen oder den Beleg als PDF oder Foto hinzu. Die Datei bleibt beim Kauf gespeichert.
- **Zu einem Kauf hinzufügen**: Füge ein einzelnes Paket oder eine Garantie dem Kauf hinzu, zu dem es oder sie gehört.
- **Trennen**: Eine E-Mail, die zu etwas anderem gehört, bekommt eine eigene Zeile.
- **Gleiche Bestellung?**: Wenn der Marktplatz und ein Shop möglicherweise zur selben Bestellung geschrieben haben, es aber keinen eindeutigen Hinweis darauf gibt, fragt die Zeile nach. Öffne sie, um den anderen Eintrag zu sehen, und bestätige oder verneine die Zuordnung.

Mit **Rückgängig** kannst du jede dieser Änderungen rückgängig machen.

## Handbücher

Öffne einen Kauf und tippe auf **Handbuch suchen**. Deine Machine sucht einmal im Web, und zwar nur nach dem Produktnamen. Findet sie das Handbuch auf der Website des Herstellers, fügt sie einen Link hinzu. Der Link bleibt beim Kauf gespeichert. Wenn sie sich nicht sicher ist, sagt sie dir das. Sie sucht nie selbstständig nach Handbüchern und bietet die Suche nur für Produkte an, deren Modellname in der E-Mail steht.

## Abos

Die Liste enthält sowohl Abos, die deine Machine in deinen E-Mails gefunden hat, als auch die der Routine **Abos und Testphasen**. Jedes Abo erscheint nur einmal, unter dem Namen, den die meisten dafür verwenden. Für einen Eintrag muss belegt sein, dass sich die Zahlung wiederholt: Die E-Mail sagt es ausdrücklich oder die Zahlungen erfolgen regelmäßig. Eine einzelne Rechnung steht unter **Weitere Rechnungen**, eine Aufladung oder ein Datenpaket für eine Reise unter **Alle**.

Auch Zahlungen, die sich nicht kündigen lassen, stehen unter **Weitere Rechnungen**: Steuern, Sozialversicherung und der gesetzlich vorgeschriebene Beitrag zu einer Krankenkasse. Dort stehen auch Beträge, die ein Zahlungsdienst von den Zahlungen deiner Kunden einbehält, sowie Jahresrechnungen, auf denen nur der Name des Unternehmens steht. Eine Auszahlung an dich verursacht keine Kosten und erscheint nicht auf der Seite.

Ein Produkt, das unter zwei Namen auftritt, der Marke und dem dahinterstehenden Unternehmen, erscheint in einer Zeile. Dasselbe gilt, wenn der Zahlungsdienst zusätzlich zu seinen eigenen Belegen dafür Belege schickt: Was du für einen der beiden auswählst oder änderst, gilt für beide. Was du über einen App Store bezahlst, erscheint unter seinem eigenen Namen, nicht unter dem des Stores.

Nach einem Update, bei dem alles neu sortiert wird, erscheint auf der Seite **Deine Abos werden erneut sortiert**. Die Summen können sich ändern, bis dieser Hinweis verschwindet.

Eine Zahlung wird nur dem Unternehmen zugeordnet, das in der E-Mail genannt wird, nicht dem Portal oder der Buchhaltung, die sie geschickt hat. Eine Zahlung, die deutlich höher ist als der übliche Betrag eines Eintrags, wird diesem nicht zugerechnet. Sie steht unter **Alle** als **Unsicher**.

Steht der Betrag nur in einem angehängten PDF, wird er angezeigt, sobald das PDF ausgelesen wurde. **Betrag nicht gefunden** bedeutet, dass er in keinem lesbaren Inhalt steht. Öffne die E-Mail, um ihn nachzusehen. Eine Rechnung über 0.00 wird erkannt, bleibt aber aus den Listen heraus, bis ein Betrag fällig wird.

Ein Eintrag ohne Zahlung in den letzten 13 Monaten bleibt nur dann bestehen, wenn noch ein Termin ansteht, etwa das Ende einer Testphase oder eine Verlängerung, solange ein Vertrag läuft oder das Unternehmen weiterhin Rechnungen schickt. Trifft nichts davon zu, findest du ihn unter **Alle**. Mit der nächsten Zahlung erscheint er automatisch wieder. Ein Eintrag, bei dem du **Behalten** gewählt oder den du geändert hast, bleibt bestehen.

E-Mails im Spam oder Papierkorb sowie E-Mails, deren Absender nicht zu dem darin genannten Unternehmen gehören kann, werden ausgelassen. Energie-, Wasser-, Internet- und Handyverträge sind ebenfalls dabei. Bei der Jahresrechnung wird auch dein Verbrauch angezeigt.

Wenn in einer E-Mail nur die Vertragsbedingungen stehen, zum Beispiel „12 Monate, Kündigungsfrist zwei Monate“, werden das Vertragsende und die letzte Kündigungsfrist berechnet. Das wird in der Zeile kenntlich gemacht. Bei Versicherungen und anderen Verträgen, die sich automatisch verlängern, werden die Daten für die nächste Vertragslaufzeit angezeigt.

Öffne ein Abo und tippe auf **Behalten**, **Kündigen** oder **Bereits gekündigt**. Das ist dieselbe Entscheidung wie bei der Aufgabe der Routine: Was du hier behältst, wird dort nicht abgefragt, solange sich der Preis nicht ändert.

Mit **Kündigen** öffnet sich die Kündigungsseite des Anbieters oder ein Entwurf mit der Bitte um Kündigung. Der Entwurf wird erst gesendet, wenn du ihn abschickst. Tippe auf **Bereits gekündigt**, sobald die Kündigung durch ist.

Mit **Bereits gekündigt** wird die nächste Zahlung entfernt und der Eintrag ab dann nicht mehr in die Summen eingerechnet. Unter **Abonnements** bleibt er bis zum letzten bezahlten Tag stehen, etwa mit „Endet am 4. Jan.“. Danach findest du ihn unter **Alle**. Mit **Rückgängig** in der Zeile stellst du ihn wieder her. Eine offene Aufgabe dazu wird geschlossen.

Wenn danach trotzdem abgebucht wird, steht der Eintrag wieder ganz oben: **Nach deiner Kündigung abgerechnet**, zusammen mit der Zahlung. Die letzte Rechnung für den Zeitraum, den du noch genutzt hast, zählt nicht dazu.

Wenn du ein oder mehrere eigene Unternehmen hast, ist die Liste danach aufgeteilt, wer bezahlt: nach den einzelnen Unternehmen und **Privat**. Maßgeblich ist der Name auf der Rechnung, andernfalls das Postfach, an das sie gesendet wurde. Öffne eine Zeile und wähle unter **Bezahlt von** eine andere Option aus, um sie zu verschieben. Künftige Einträge dieses Anbieters werden dann derselben Option zugeordnet.

Für jede Gruppe werden ungefähr die monatlichen und jährlichen Kosten in der Währung angezeigt, in der du am meisten einkaufst. Bei einem Diagramm siehst du, was tatsächlich bezahlt wurde: den Durchschnitt der abgeschlossenen Monate seit der ersten Zahlung und die Gesamtsumme des vergangenen Jahres.

Bei Rechnungen, deren Betrag sich jedes Mal ändert, wird der Durchschnitt zugrunde gelegt. Bei einem Unternehmen mit mehreren Rechnungen pro Monat wird der Gesamtbetrag des letzten abgeschlossenen Monats angezeigt. Bei zwei Kundennummern erscheinen zwei Zeilen. **Vorher** zeigt, was eine Zeile vor einer Preiserhöhung gekostet hat. Bei einer Erhöhung um mindestens 5 % wird der Betrag farbig angezeigt.

Andere Währungen werden mit den Tageskursen der Europäischen Zentralbank umgerechnet. Eine Zeile, bei der Zeitraum, Preis oder Währung unbekannt sind, wird nicht in die Summe eingerechnet. Rechnungen, die du an Kunden schickst, erscheinen nicht in der Liste. Eine Rechnung, die ein Unternehmen von dir an ein anderes stellt, zählt als Ausgabe des anderen Unternehmens.

**Monatlich bezahlt** zeigt die Kosten für jeden der letzten zwölf Monate. Rechnung und zugehöriger Beleg werden jeweils nur einmal gezählt. Wird eine Rechnung erst Wochen später bezahlt, zählt sie zum Monat der Rechnung, nicht zum Zahlungsmonat. Tippe auf einen Balken, um den Betrag zu sehen. Für den noch nicht abgeschlossenen Monat ist der Balken gestrichelt. Für Gruppen mit Zahlungen in weniger als sechs Monaten wird kein Diagramm angezeigt.

Ein Abo, das beendet wurde, verschwindet automatisch aus der Liste. Das gilt auch für ein Abo, für das seit eineinhalb Abrechnungszeiträumen keine Zahlung eingegangen ist.

## Weitere Rechnungen

Hier stehen Rechnungen von Unternehmen, die dir etwas in Rechnung stellen, ohne dass es ein Abo ist: zum Beispiel eine Buchhaltung, Steuern, Sozialversicherung, eine freiberufliche Person oder eine Schule. Pro Unternehmen gibt es einen Eintrag, sortiert danach, wer bezahlt. Angezeigt werden die Summe der Rechnungen des letzten Jahres, ihre Anzahl und das Datum der letzten Rechnung. Tippe auf einen Eintrag, um die Rechnungen zu sehen. Rechnungen eines Unternehmens, das unter **Abos und Testphasen** steht, findest du dort im geöffneten Eintrag.

Wenn du ein eigenes Unternehmen hast, wählst du in einer geöffneten Zeile unter **Bezahlt von** ein anderes aus, um das Unternehmen samt allen Rechnungen dorthin zu verschieben. Künftige Rechnungen werden ebenfalls dort eingeordnet.

Die Summe einer Gruppe enthält nur Beträge, die deine Machine kennt, in deiner Währung. Außerdem wird angezeigt, wie viele Rechnungen nicht mitgerechnet werden. Einmalige Käufe, zum Beispiel eine Hotelübernachtung, eine Taxifahrt oder etwas aus einem Laden, stehen unter **Alle**. Eine Auszahlung an dich, eine fehlgeschlagene Zahlung oder ein Kontoauszug ist keine Rechnung. Hier musst du nichts aktuell halten: Deine Machine kann dein Bankkonto nicht einsehen und zeigt deshalb nicht an, was noch bezahlt werden muss.

## Wenn etwas nicht stimmt

Stimmt ein Name, Betrag, Datum oder die Zuordnung zu **Arbeit** oder **Privat** nicht, öffne den Eintrag und tippe auf **…** und dann auf **Bearbeiten**. Deine Änderungen bleiben erhalten, auch wenn weitere E-Mails eingehen.

Tippe in einer Zeile auf ✕ oder öffne sie und tippe auf **…** und dann auf **Entfernen**. In den anderen Tabs wird der Eintrag nur aus der jeweiligen Liste entfernt. Unter **Alle** wird der gesamte Kauf entfernt. Er bleibt entfernt, auch wenn weitere E-Mails eingehen. Mit **Rückgängig** stellst du ihn wieder her.

**Unsicher** zeigt dir, was du selbst klären kannst. Öffne die Zeile:

- In keiner E-Mail steht, dass der Kauf angekommen ist: Trage den letzten Tag ein, an dem du ihn zurückgeben kannst.
- Nur eine Rechnung von einem Absender, von dem du sonst nie etwas erhalten hast: Tippe auf **Das gehört mir** oder auf **…** und dann auf **Entfernen**.
- Eine Zahlung, die für dieses Unternehmen deutlich höher ist als üblich: Geh genauso vor.

Bei einem Betrag ohne eindeutige Währung wird das Währungszeichen aus der E-Mail übernommen, zum Beispiel $24.00. Der Betrag zählt als US-Dollar, außer andere Bestellungen beim Shop zeigen, um welchen Dollar es sich handelt, oder der Shop ist in deinem Land.

Beträge in einer anderen Währung zählen nur, wenn die E-Mail diese Währung beim Betrag nennt. Ein Betrag ohne Währungsangabe wird als Zahl angezeigt und nicht in die Summen eingerechnet, außer die Adresse des Shops, das Konto für die Zahlung oder andere E-Mails des Shops geben die Währung an.

## Verspätete Pakete

Wenn ein Paket mindestens drei Tage nach dem vom Shop genannten Tag noch nicht angekommen ist und der Shop sich seitdem nicht gemeldet hat, bekommst du eine Aufgabe, um nachzufragen, wo es ist. Sie wird automatisch geschlossen, sobald das Paket ankommt oder der Shop schreibt.

Eine Rechnung wird nur dann als bezahlt angezeigt, wenn es einen Beleg oder einen anderen Nachweis gibt. Wenn du eine E-Mail löschst, werden auch die daraus stammenden Informationen gelöscht.

Auch Fragen beantwortet die Funktion anhand dieser Informationen, zum Beispiel: „Wo habe ich mein Handy gekauft und was hat es gekostet?“ Das gilt auch für Claude, ChatGPT und andere KI-Assistentinnen, die du unter **Nachrichten** verbunden hast. Mehr dazu: [Andere KIs verbinden](ai-connections.md).
