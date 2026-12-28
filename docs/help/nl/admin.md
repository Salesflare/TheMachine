---
title: Administratie
area: graph
summary: Wat je hebt besteld, wat nog terug kan, wat onder garantie valt, je abonnementen en contracten en al je aankopen, uit je e-mail.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/near.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: f7fa58c381e90dcb
---
**Administratie** is een experiment. Als die is ingeschakeld voor je Machine, staat het in de zijbalk. Alles blijft privé: er wordt niets gedeeld met een team of een Fleet.

Je Machine zoekt bestellingen, facturen, ontvangstbewijzen, pakketten en garanties in je e-mail en zet bij elkaar wat bij elkaar hoort, op één regel. Je hoeft niets in te vullen.

Eén bestelling is één regel, wie er ook over schrijft: de marktplaats, de winkel die er verkoopt, de betaaldienst en het pakketbedrijf. Eerst staat de naam van de marktplaats, daarna die van de winkel.

## Wat er op de pagina staat

Elke soort heeft een eigen tabblad. Een tabblad zonder inhoud zie je niet. Met de zoekbalk bovenaan doorzoek je al je aankopen.

- **Onderweg**: pakketten die er nog niet zijn, met de pakketten die je moet ophalen bovenaan. Je ziet de bezorgdag die de winkel heeft doorgegeven en een link om het pakket te volgen, als de vervoerder die heeft. Pakketten die er al hadden moeten zijn, staan apart onder **Had er nu moeten zijn**.
- **Retouren en garantie**: tot wanneer je een aankoop kunt retourneren. Wat het eerst verloopt staat bovenaan. Staat er in een e-mail alleen ‘30 dagen na bezorging’, dan wordt de datum berekend en staat dat erbij.
Daaronder zie je wat onder de garantie valt en tot wanneer, met de garantie en factuur binnen één tik.
- **Abonnementen**: wat je steeds opnieuw betaalt, met de volgende afschrijving en de prijs. Wat het snelst aandacht nodig heeft staat bovenaan: een proefperiode die afloopt, een laatste dag om op te zeggen of een prijsverhoging.
- **Vouchers**: ook keuringen en certificaten. Je ziet cadeaubonnen en winkeltegoed met hun waarde, de volgende auto- of cv-ketelkeuring, vergunningen en certificaten. Wat het eerst verloopt staat bovenaan. Tik op **Ik heb het gebruikt** zodra je een voucher hebt besteed. Kortingscodes uit advertenties staan er niet bij.
- **Alle**: al je aankopen, met de nieuwste bovenaan. Zoek op product, winkel, bestelnummer of serienummer.

Tik op een regel om te zien wat erover bekend is en in welke e-mail dat staat. De bestanden ervan kun je daar ook openen.

Als een update The Machine iets nieuws leert, zoals over vouchers en keuringen, doorzoekt hij je eerder gelezen e-mails nog een keer, alleen daarvoor en wanneer je hem niet gebruikt.

Je Machine leest eerst beetje bij beetje het afgelopen jaar, te beginnen met de laatste twee maanden. Met je eigen ChatGPT-abonnement duurt dat een dag of twee, met Included AI een paar weken. Op de pagina zie je hoe ver hij is en wanneer de rest klaar is.

## Als een pakket is aangekomen

Je Machine markeert een pakket als aangekomen wanneer de winkel of het pakketbedrijf dat meldt, of wanneer je het pakket terugstuurt. Veel winkels en vervoerders laten dat niet weten. Tik dan op het vinkje bij de regel: **Het is aangekomen**. De datum waarop je het pakket verwachtte, geldt als bezorgdatum. Een retour- of garantietermijn die vanaf de bezorging ingaat, begint dan ook. Met **Alles als aangekomen markeren** doe je dit voor alle pakketten die er nu hadden moeten zijn.

Een week na de verwachte bezorgdag verhuist een pakket naar **Waarschijnlijk bezorgd**, lager op hetzelfde tabblad en voor een maand, als niemand iets over problemen heeft gemeld. Tik op het vinkje als het is aangekomen, of op **Nog onderweg** als dat niet zo is. Het pakket komt dan weer bovenaan te staan, voor nog een maand. Een nieuwe e-mail over het pakket zet het ook weer bovenaan. Een beschadigd of zoekgeraakt pakket, of een pakket dat naar de winkel is teruggestuurd, blijft staan tot er een vervangend pakket is verstuurd of je je geld terugkrijgt, met een maximum van vier maanden.

## Zelf iets toevoegen

Met **Een aankoop toevoegen** naast de zoekbalk voeg je iets toe waarover geen e-mail is, zoals een aankoop in een winkel om de hoek of een papieren ontvangstbewijs. Vul de gegevens in of kies een foto of pdf van het ontvangstbewijs. Je Machine leest het en vult het formulier in. Controleer de gegevens en sla ze op. Het ontvangstbewijs blijft bij de aankoop staan.

Open een aankoop om gegevens toe te voegen die niet in een e-mail staan:

- **Garantie of serienummer toevoegen**: de laatste dag van de garantie, het serienummer en de garantie of het ontvangstbewijs als pdf of foto. Het bestand blijft bij de aankoop staan.
- **Aan een aankoop toevoegen**: een pakket of garantie die op zichzelf staat, koppel je aan wat je rond die tijd hebt gekocht.
- **Loshalen**: een e-mail over iets anders krijgt een eigen regel.
- **Dezelfde bestelling?**: als een marktplaats en een winkel misschien over dezelfde bestelling schrijven, maar dat niet zeker is, vraagt de regel het aan je. Open de regel om de andere te zien en geef aan of het dezelfde bestelling is.

Met **Ongedaan maken** maak je die wijzigingen weer ongedaan.

## Handleidingen

Open een aankoop en tik op **Vind de handleiding**. Je Machine zoekt één keer op internet, alleen met de naam van het product, en voegt een link naar de handleiding toe als hij die op de website van de fabrikant vindt. De link blijft bij de aankoop staan. Als hij het niet zeker weet, laat hij dat weten. Hij zoekt nooit automatisch naar handleidingen en biedt deze optie alleen aan voor producten waarvan de modelnaam in de e-mail staat.

## Abonnementen

In de lijst staan wat je Machine in je e-mail heeft gevonden en wat de routine **Abonnementen en proefperiodes** heeft gevonden, zonder dubbele vermeldingen. Ook energie-, water-, internet- en telefooncontracten staan erin, met je verbruik als dat op de jaarrekening staat.

Staat er in een e-mail alleen iets over de voorwaarden, zoals ‘12 maanden, opzegtermijn van twee maanden’, dan worden de einddatum en de laatste dag om op te zeggen berekend. Dat staat erbij. Bij verzekeringen en andere contracten die automatisch worden verlengd, schuiven de datums door naar de volgende looptijd.

Open een abonnement en kies **Houden** of **Opzeggen**. Dat is dezelfde keuze als bij de to-do van de routine: wat je hier houdt, wordt daar niet opnieuw gevraagd, totdat de prijs verandert. **Opzeggen** opent de opzegpagina van de aanbieder of maakt een concept waarin je vraagt om opzegging. Dat wordt pas verstuurd als je het verstuurt.

Heb je een eigen bedrijf of meerdere bedrijven, dan is de lijst uitgesplitst naar wie betaalt: per bedrijf en **Privé**. Dat wordt bepaald aan de hand van de naam op de factuur, of anders van de mailbox waar de factuur binnenkwam. Open een regel en kies onder **Betaald door** een andere betaler om de aankoop te verplaatsen. Die leverancier blijft daarna bij die betaler staan.

Bij elke groep staat ongeveer wat die per jaar kost. Alleen terugkerende kosten met een bekende prijs tellen mee. Wisselende rekeningen tellen niet mee, net als regels waarvan de periode of prijs onzeker is. Bij het totaal staat hoeveel regels zijn uitgesloten. Facturen die je naar klanten stuurt staan niet in de lijst.

Een abonnement dat is afgelopen of waarvoor geen afschrijvingen meer zijn, verdwijnt vanzelf uit de lijst.

## Wat eraan komt

Boven je to-do’s staat één regel die aangeeft wat binnenkort afloopt: de laatste dag om iets te retourneren (drie dagen van tevoren), een voucher of de laatste dag om op te zeggen (twee weken van tevoren), of een keuring (een maand van tevoren). De einddatum van een garantie wordt alleen getoond zolang er een open to-do over dat product is. Er staan maximaal twee regels per dag, en elke regel verschijnt maar één keer. Het zijn geen to-do’s en er wordt nooit een melding verstuurd. Tik op een regel om die hier te openen, of op ✕ om hem te sluiten.

## Als er iets niet klopt

Staat er een naam, bedrag, datum of **Werk** of **Privé** verkeerd, open dan de regel en tik op **Corrigeren**. Wat je invult blijft staan, ook als er later meer e-mail binnenkomt.

Tik op ✕ bij een regel, of open de regel en tik op **Niet juist**. In de andere tabbladen verdwijnt de regel alleen uit dat tabblad. Onder **Alle** wordt de hele aankoop verwijderd. Hij blijft weg, ook als er later meer e-mail binnenkomt. Met **Ongedaan maken** zet je hem terug.

**Niet zeker** laat zien wat je zelf kunt oplossen. Open de regel:

- Staat er in geen enkele e-mail dat het pakket is aangekomen? Vul dan de laatste dag in waarop je het nog kunt retourneren.
- Er is alleen een factuur, van een afzender die je nooit iets anders heeft gestuurd: tik op **Dit is van mij** of **Niet juist**.

Als een bedrag geen duidelijke valuta heeft, blijft het valutateken uit de e-mail staan, zoals $24.00, tenzij andere bestellingen bij die winkel of het land van de winkel duidelijk maken om welke dollar het gaat.

## Pakketten met vertraging

Als een pakket drie dagen of langer later is dan de dag die de winkel heeft doorgegeven en de winkel sindsdien niets heeft gestuurd, krijg je één to-do om te vragen waar het pakket is. Die wordt automatisch gesloten zodra het pakket aankomt of de winkel iets stuurt.

Een factuur wordt nooit als betaald weergegeven zonder ontvangstbewijs of ander bewijs. Als je een e-mail verwijdert, wordt ook verwijderd wat daaruit afkomstig is.

Ask kan ook vragen hierover beantwoorden, zoals ‘Waar heb ik mijn telefoon gekocht en wat heeft die gekost?’
