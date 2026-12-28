---
title: Administratie
area: graph
summary: Wat je hebt besteld, wat je nog kunt retourneren en tot wanneer, wat onder garantie valt en al je aankopen, op basis van je e-mail.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: 3d5a9fae82eca10d
---
**Administratie** is een experiment. Als die is ingeschakeld voor je Machine, staat het in de zijbalk. Alles blijft privé: er wordt niets gedeeld met een team of een Fleet.

Je Machine zoekt bestellingen, facturen, ontvangstbewijzen, pakketten en garanties in je e-mail en zet bij elkaar wat bij elkaar hoort, op één regel. Je hoeft niets in te vullen.

## Wat er op de pagina staat

- **Onderweg**: pakketten die nog niet zijn aangekomen, met bovenaan de pakketten die je kunt ophalen. Je ziet ook de bezorgdag die de winkel heeft doorgegeven en een link om het pakket te volgen, als de vervoerder die aanbiedt. Een pakket waar een maand lang geen e-mail over is geweest, verdwijnt uit deze lijst.
- **Kan nog terug**: tot welke dag je een aankoop kunt retourneren, met de aankoop die het eerst verloopt bovenaan. Staat er in een e-mail alleen ‘30 dagen na bezorging’, dan wordt de datum berekend en staat dat erbij.
- **Onder garantie**: tot wanneer de garantie loopt, met de garantie en factuur binnen één tik.
- **Alle aankopen**: de nieuwste eerst. Zoek op product, winkel, bestelnummer of serienummer.

Tik op een regel om te zien wat erover bekend is en in welke e-mail dat staat. De bestanden ervan kun je daar ook openen.

Je Machine leest eerst beetje bij beetje het afgelopen jaar, te beginnen met de laatste twee maanden. Dat duurt een paar weken. Op de pagina zie je hoever hij is.

## Als er iets niet klopt

Tik op ✕ bij een regel, of open de regel en tik op **Niet juist**. In de eerste drie lijsten wordt de aankoop alleen uit die lijst verwijderd. In **Alle aankopen** wordt de hele aankoop verwijderd. De aankoop blijft verborgen, ook als er nieuwe e-mails binnenkomen. Met **Ongedaan maken** zet je hem terug.

**Niet zeker** laat zien wat je zelf kunt oplossen. Open de regel:

- Er is geen e-mail waarin staat dat het pakket is aangekomen: vul de laatste dag in waarop je het kunt retourneren.
- Er is alleen een factuur, van een afzender die je nooit iets anders heeft gestuurd: tik op **Dit is van mij** of **Niet juist**.

Als een bedrag geen duidelijke valuta heeft, blijft het valutateken uit de e-mail staan, zoals $24.00, tenzij andere bestellingen bij die winkel of het land van de winkel duidelijk maken om welke dollar het gaat.

## Pakketten met vertraging

Als een pakket drie dagen of langer later is dan de dag die de winkel heeft doorgegeven en de winkel sindsdien niets heeft gestuurd, krijg je één to-do om te vragen waar het pakket is. Die wordt automatisch gesloten zodra het pakket aankomt of de winkel iets stuurt.

Een factuur wordt nooit als betaald weergegeven zonder ontvangstbewijs of ander bewijs. Als je een e-mail verwijdert, wordt ook verwijderd wat daaruit afkomstig is.

Ask kan ook vragen hierover beantwoorden, zoals ‘Waar heb ik mijn telefoon gekocht en wat heeft die gekost?’
