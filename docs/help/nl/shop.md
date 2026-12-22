---
title: Iets kopen vanuit een to-do
area: cards
summary: Zoek producten of bestel iets opnieuw dat je eerder hebt gekocht. Controleer en betaal daarna in de winkel.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: f5df62ed8ce9fca1
---
## Een product kiezen

Tik op **Doe het** bij een to-do om iets te kopen. The Machine zoekt in Shop op basis van de productgegevens, voorkeuren, het budget en het verzendland die hij kent. Als hij minstens twee goede matches vindt, toont hij een korte lijst met afbeeldingen, winkels en prijzen. Zo niet, dan laat hij dat weten en blijft de lijst leeg.

Tik bij een product op **Kiezen** om de afrekenpagina te openen. Controleer daar de uiteindelijke prijs en de levering. De lijst garandeert niet dat een product op een bepaalde datum aankomt. Bij het gekozen product blijft een link naar **Afrekenen** staan, zodat je er later naar terug kunt gaan.

## Iets opnieuw kopen

Tik bij een to-do uit [Opnieuw bestellen](routines.md#templates) op **Afrekenen in de winkel**. The Machine zoekt hetzelfde product en dezelfde opties bij dezelfde winkel. Ligt de huidige prijs dicht bij wat je de vorige keer hebt betaald, dan opent hij de afrekenpagina van de winkel met dezelfde hoeveelheid. Je hoeft niet in te loggen bij Shop.

De winkel toont de uiteindelijke prijs, levering en betaalopties. Controleer alles en betaal daar. The Machine voert de betaling niet uit en ziet je kaartgegevens niet.

Is er geen exacte match of is afrekenen niet mogelijk, dan verandert de knop in **Openen in de winkel**, een link naar de productpagina in de winkel.

Shop ziet alleen productwoorden. The Machine laat namen, adressen, telefoonnummers en bestelnummers weg. De tekst van de producten zelf komt nooit terecht bij de agent die de to-do voorbereidt.

## Inloggen met Shop

Zoeken werkt ook zonder in te loggen. Als **Inloggen met Shop** beschikbaar en gekoppeld is, opent de afrekenpagina met je Shop-login. Je kiest zelf het bezorgadres en keurt eventuele betalingen met Shop Pay goed tijdens het afrekenen.
