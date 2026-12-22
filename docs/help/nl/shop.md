---
title: Winkelen vanuit een to-do
area: cards
summary: Zoek producten of bestel iets opnieuw dat je eerder hebt gekocht. Bekijk alles en betaal bij de winkel.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## Een product kiezen

Tik op **Doe het** bij een to-do om iets te kopen. The Machine zoekt in Shop met de productgegevens, voorkeuren, het budget en het verzendland die hij kent. Vindt hij minstens twee goede opties, dan toont hij een korte lijst met afbeeldingen, winkels en prijzen. Zo niet, dan laat hij dat weten en blijft de lijst leeg.

Tik bij een product op **Kiezen** om af te rekenen. Controleer daar de eindprijs en de bezorging. De lijst geeft geen garantie dat een artikel op een bepaalde datum aankomt. Bij het gekozen product blijft een link **Afrekenen** staan, zodat je er later naar terug kunt gaan.

## Iets opnieuw kopen

Tik bij een to-do uit [Opnieuw bestellen](routines.md#templates) op **Afrekenen in de winkel**. The Machine zoekt hetzelfde product en dezelfde opties bij dezelfde winkel. Ligt de huidige prijs dicht bij wat je de vorige keer hebt betaald, dan opent hij de afrekening van de winkel met dezelfde hoeveelheid. Je hebt geen Shop-login nodig.

De winkel toont de eindprijs, bezorging en betaalopties. Bekijk alles en betaal daar. The Machine voert de betaling niet uit en ziet je kaartgegevens niet.

Is er geen exacte match of kun je niet afrekenen, dan verandert de knop in **Openen in de winkel**, een link naar de productpagina van de winkel.

Shop ziet alleen producttermen. The Machine laat namen, adressen, telefoonnummers en ordernummers weg. De producttekst zelf wordt nooit doorgestuurd naar de agent die de to-do voorbereidt.

## Inloggen met Shop

Zoeken kan zonder in te loggen. Als **Inloggen met Shop** beschikbaar en gekoppeld is, wordt de afrekening geopend met je Shop-login. Je kiest zelf het bezorgadres en keurt eventuele betalingen met Shop Pay goed tijdens het afrekenen.
