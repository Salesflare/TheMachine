---
title: Mit einer Aufgabe im Shop einkaufen
area: cards
summary: Finde Produkte oder bestelle etwas erneut, das du schon gekauft hast. Prüfe die Bestellung und bezahle im Shop.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: f5df62ed8ce9fca1
---
## Produkt auswählen

Tippe bei einer Aufgabe auf **Ausführen**, um etwas zu kaufen. Die Machine durchsucht Shop anhand der Produktdetails, deiner Vorlieben, deines Budgets und deines Versandlands, die ihr bekannt sind. Findet sie mindestens zwei passende Produkte, zeigt sie eine kurze Liste mit Bildern, Shops und Preisen. Andernfalls sagt sie dir Bescheid und lässt die Liste leer.

Tippe bei einem Produkt auf **Auswählen**, um die Kasse zu öffnen. Prüfe dort den Endpreis und die Lieferung. Die Liste bestätigt nicht, dass ein Artikel bis zu einem bestimmten Datum ankommt. Beim ausgewählten Produkt bleibt der Link **Kasse** verfügbar, über den du dorthin zurückkehren kannst.

## Etwas erneut kaufen

Tippe bei einer Aufgabe aus [Nachbestellungen](routines.md#templates) auf **Im Geschäft zur Kasse gehen**. Die Machine sucht im selben Shop nach demselben Produkt und denselben Optionen. Liegt der aktuelle Preis nahe am zuletzt gezahlten Preis, öffnet sie die Kasse des Shops mit derselben Menge. Du musst dich nicht bei Shop anmelden.

Der Shop zeigt den Endpreis, die Lieferung und die Zahlungsmöglichkeiten. Prüfe die Angaben und bezahle dort. Die Machine gibt keine Zahlung in Auftrag und sieht deine Kartendaten nicht.

Wenn es keine genaue Übereinstimmung gibt oder die Kasse nicht verfügbar ist, wird aus der Schaltfläche **Im Store öffnen**. Sie führt zur Produktseite im Shop.

Shop sieht nur Produktbegriffe. Die Machine lässt Namen, Adressen, Handynummern und Bestellnummern weg. Der Text der Produkte selbst gelangt nie zur Agentin, die die Aufgabe vorbereitet.

## Mit Shop anmelden

Die Suche funktioniert auch ohne Anmeldung. Wenn **Mit Shop anmelden** verfügbar und verbunden ist, öffnet sich die Kasse mit deiner Shop-Anmeldung. Du wählst selbst die Lieferadresse aus und genehmigst in der Kasse gegebenenfalls eine Zahlung mit Shop Pay.
