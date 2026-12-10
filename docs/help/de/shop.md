---
title: Über eine Aufgabe bei Shop einkaufen
area: cards
summary: Finde Produkte oder bestelle etwas erneut, das du schon einmal gekauft hast. Prüfe anschließend die Angaben und bezahle im Geschäft.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, reorder_app.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 74a0f0e536d75b47
---
## Produkt auswählen

Tippe bei einer Aufgabe auf **Ausführen**, um etwas zu kaufen. Die Machine durchsucht Shop anhand der Produktdetails, Vorlieben, des Budgets und des Versandlandes, die ihr bekannt sind. Findet sie mindestens zwei passende Produkte, zeigt sie eine kurze Liste mit Bildern, Geschäften und Preisen. Andernfalls sagt sie dir Bescheid und lässt die Liste leer.

Tippe bei einem Produkt auf **Auswählen**, um den Bezahlvorgang zu öffnen. Prüfe dort den Endpreis und die Lieferung. Die Liste garantiert nicht, dass ein Produkt bis zu einem bestimmten Datum ankommt. Beim ausgewählten Produkt bleibt ein Link **Kasse**, über den du zum Bezahlvorgang zurückkehren kannst.

## Etwas erneut kaufen

Tippe bei einer Aufgabe aus [Nachbestellungen](routines.md#templates) auf **Im Geschäft zur Kasse gehen**. Die Machine sucht dasselbe Produkt mit denselben Optionen beim selben Händler. Wenn der aktuelle Preis ungefähr dem entspricht, was du beim letzten Mal bezahlt hast, öffnet sie den Bezahlvorgang des Händlers mit derselben Menge. Du musst dich nicht bei Shop anmelden.

Der Händler zeigt den Endpreis, die Lieferung und die Zahlungsoptionen an. Prüfe die Angaben und bezahle dort. Die Machine übermittelt keine Zahlung und sieht deine Kartendaten nicht.

Wenn es keine genaue Übereinstimmung gibt oder der Bezahlvorgang nicht verfügbar ist, wird aus der Schaltfläche **Im Store öffnen**. Damit gelangst du zur Produktseite beim Händler.

Shop erhält nur Produktbegriffe. Die Machine lässt Namen, Adressen, Telefonnummern und Bestellnummern weg. Der Text auf den Produkten selbst gelangt nie an die Agentin, die die Aufgabe vorbereitet.

## Mit Shop anmelden

Die Suche funktioniert auch ohne Anmeldung. Wenn **Mit Shop anmelden** verfügbar und verbunden ist, wird der Bezahlvorgang mit deiner Shop-Anmeldung geöffnet. Du wählst selbst die Lieferadresse aus und bestätigst im Bezahlvorgang gegebenenfalls Zahlungen mit Shop Pay.
