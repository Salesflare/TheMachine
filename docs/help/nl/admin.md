---
title: Administratie
area: graph
summary: Wat je hebt besteld, wat nog terug kan, wat onder garantie valt, je abonnementen en contracten en al je aankopen, uit je e-mail.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: e7044095bec12566
---
**Administratie** is een experiment. Als die is ingeschakeld voor je Machine, staat het in de zijbalk. Alles blijft privé: er wordt niets gedeeld met een team of een Fleet.

Je Machine zoekt bestellingen, facturen, ontvangstbewijzen, pakketten en garanties in je e-mail en zet bij elkaar wat bij elkaar hoort, op één regel. Je hoeft niets in te vullen.

## Wat er op de pagina staat

- **Onderweg**: pakketten die nog niet zijn aangekomen, met bovenaan de pakketten die je kunt ophalen. Je ziet ook de bezorgdag die de winkel heeft doorgegeven en een link om het pakket te volgen, als de vervoerder die aanbiedt. Een pakket waar een maand lang geen e-mail over is geweest, verdwijnt uit deze lijst.
- **Kan nog terug**: tot en met welke dag je een aankoop kunt retourneren, met de aankoop waarvan de retourtermijn het eerst afloopt bovenaan. Staat er in een e-mail alleen ‘30 dagen na bezorging’, dan wordt de datum berekend en staat dat erbij.
- **Onder garantie**: tot wanneer de garantie loopt, met de garantie en factuur binnen één tik.
- **Abonnementen en contracten**: wat je steeds opnieuw betaalt, met de volgende afschrijving, de prijs en de totale kosten per jaar. Wat het snelst aandacht nodig heeft, staat bovenaan: een proefperiode die afloopt, de laatste dag om op te zeggen of een prijsverhoging.
- **Alle aankopen**: de nieuwste eerst. Zoek op product, winkel, bestelnummer of serienummer.

Tik op een regel om te zien wat erover bekend is en in welke e-mail dat staat. De bestanden ervan kun je daar ook openen.

Je Machine leest eerst beetje bij beetje het afgelopen jaar, te beginnen met de laatste twee maanden. Met je eigen ChatGPT-abonnement duurt dat een dag of twee, met Included AI een paar weken. Op de pagina zie je hoe ver hij is en wanneer de rest klaar is.

## Abonnementen

In de lijst staan wat je Machine in je e-mail heeft gevonden en wat de routine **Abonnementen en proefperiodes** heeft gevonden, zonder dubbele vermeldingen. Ook energie-, water-, internet- en telefooncontracten staan erin, met je verbruik als dat op de jaarrekening staat.

Open een abonnement en kies **Houden** of **Opzeggen**. Dat is dezelfde keuze als bij de to-do van de routine: wat je hier houdt, wordt daar niet opnieuw gevraagd, totdat de prijs verandert. **Opzeggen** opent de opzegpagina van de aanbieder of maakt een concept waarin je vraagt om opzegging. Dat wordt pas verstuurd als je het verstuurt.

Een abonnement dat is afgelopen of waarvoor geen afschrijvingen meer zijn, verdwijnt vanzelf uit de lijst.

## Als er iets niet klopt

Druk op ✕ bij een regel, of open de regel en kies **Niet juist**. In de lijsten hierboven haalt dat de regel alleen uit die lijst, niet uit **Alle aankopen**. Onder **Alle aankopen** verwijdert het de hele aankoop. De aankoop blijft verwijderd, ook als er nieuwe e-mail binnenkomt. Met **Ongedaan maken** zet je die terug.

**Niet zeker** laat zien wat je zelf kunt oplossen. Open de regel:

- Staat er in geen enkele e-mail dat het pakket is aangekomen? Vul dan de laatste dag in waarop je het nog kunt retourneren.
- Er is alleen een factuur, van een afzender die je nooit iets anders heeft gestuurd: tik op **Dit is van mij** of **Niet juist**.

Als een bedrag geen duidelijke valuta heeft, blijft het valutateken uit de e-mail staan, zoals $24.00, tenzij andere bestellingen bij die winkel of het land van de winkel duidelijk maken om welke dollar het gaat.

## Pakketten met vertraging

Als een pakket drie dagen of langer later is dan de dag die de winkel heeft doorgegeven en de winkel sindsdien niets heeft gestuurd, krijg je één to-do om te vragen waar het pakket is. Die wordt automatisch gesloten zodra het pakket aankomt of de winkel iets stuurt.

Een factuur wordt nooit als betaald weergegeven zonder ontvangstbewijs of ander bewijs. Als je een e-mail verwijdert, wordt ook verwijderd wat daaruit afkomstig is.

Ask kan ook vragen hierover beantwoorden, zoals ‘Waar heb ik mijn telefoon gekocht en wat heeft die gekost?’
