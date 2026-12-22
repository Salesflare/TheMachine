---
title: Über eine Aufgabe bei Shop einkaufen
area: cards
summary: Finde Produkte oder bestelle etwas erneut, das du schon einmal gekauft hast. Prüfe deine Bestellung und bezahle dann im Store.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## Produkt auswählen

Tippe bei einer Aufgabe auf **Ausführen**, um etwas zu kaufen. The Machine sucht bei Shop anhand der Produktdetails, deiner Vorlieben, deines Budgets und des Versandlands, das sie kennt. Findet sie mindestens zwei passende Produkte, zeigt sie eine kurze Liste mit Bildern, Stores und Preisen. Andernfalls sagt sie dir Bescheid und lässt die Liste leer.

Tippe bei einem Produkt auf **Auswählen**, um zur Kasse zu gehen. Prüfe dort den Endpreis und die Lieferung. Die Liste bestätigt nicht, dass ein Artikel bis zu einem bestimmten Datum ankommt. Beim ausgewählten Produkt bleibt ein Link zu **Kasse**, über den du es wieder aufrufen kannst.

## Erneut bestellen

Tippe bei einer Aufgabe aus [Erneut bestellen](routines.md#templates) auf **Im Geschäft zur Kasse gehen**. The Machine sucht dasselbe Produkt mit denselben Optionen im selben Store. Liegt der aktuelle Preis nahe an dem, was du beim letzten Mal bezahlt hast, öffnet sie die Kasse des Stores mit derselben Menge. Du musst dich nicht bei Shop anmelden.

Der Store zeigt den Endpreis, die Lieferung und die Zahlungsoptionen. Prüfe alles und bezahle dort. The Machine übermittelt keine Zahlung und kann deine Kartendaten nicht sehen.

Gibt es keine exakte Übereinstimmung oder ist die Kasse nicht verfügbar, wird aus der Schaltfläche **Im Store öffnen**. Damit gelangst du zur Produktseite im Store.

Shop sieht nur Produktbegriffe. The Machine lässt Namen, Adressen, Telefonnummern und Bestellnummern weg. Die Produkttexte selbst erreichen nie die Agentin, die die Aufgabe vorbereitet.

## Mit Shop anmelden

Die Suche funktioniert auch ohne Anmeldung. Ist **Mit Shop anmelden** verfügbar und verbunden, öffnet sich die Kasse mit deiner Shop-Anmeldung. Die Lieferadresse wählst du selbst aus und genehmigst Shop-Pay-Zahlungen selbst in der Kasse.
