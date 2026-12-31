---
title: Administratie
area: graph
summary: Wat je hebt besteld, wat je nog kunt retourneren, je abonnementen en contracten en al je aankopen, uit je e-mail.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: df2dc22d5b7c25f7
---
**Administratie** staat in de zijbalk zodra je een mailbox hebt gekoppeld. Deze pagina is privé: niets wordt gedeeld met een team of Fleet.

Je Machine zoekt bestellingen, facturen, ontvangstbewijzen, pakketten en garanties in je e-mail en zet bij elkaar wat bij elkaar hoort, op één regel. Je hoeft niets in te vullen.

Eén bestelling is één regel, wie er ook over schrijft: de marktplaats, de winkel die er verkoopt, de betaaldienst en het pakketbedrijf. Eerst staat de naam van de marktplaats, daarna die van de winkel.

Een pakketbedrijf vermeldt vaak alleen de winkel. Zo’n pakket hoort bij de bestelling waarvan het nummer in een van je e-mails naast het pakketnummer staat, of bij de enige bestelling van die winkel die ervoor in aanmerking komt. Als het bij twee bestellingen kan horen, blijft het apart staan. Zodra het is aangekomen of er een tijd niets over is geschreven, vind je het alleen nog op nummer of pakketbedrijf.

## Wat er op de pagina staat

Elke soort heeft een eigen tabblad. Een tabblad zonder inhoud zie je niet. Met de zoekbalk bovenaan doorzoek je al je aankopen.

- **Onderweg**: pakketten die er nog niet zijn, met de pakketten die je moet ophalen bovenaan. Je ziet de bezorgdag die de winkel heeft doorgegeven en een link om het pakket te volgen, als de vervoerder die heeft. Pakketten die er al hadden moeten zijn, staan apart onder **Had er nu moeten zijn**.
- **Retouren**: wat is aangekomen en nog retour kan, en tot welke dag. Wat het eerst verloopt staat bovenaan. Wat je hebt teruggestuurd of waarvoor je je geld terug hebt gekregen, staat er niet bij. Staat er in een e-mail alleen “30 dagen na bezorging”, dan wordt de datum berekend. Dat staat erbij.
Een garantie die in een e-mail wordt genoemd, vind je bij de aankoop als je die opent.
- **Abonnementen**: wat je steeds opnieuw betaalt, met de volgende afschrijving en de prijs. Wat het snelst aandacht nodig heeft staat bovenaan: een proefperiode die afloopt, een laatste dag om op te zeggen of een prijsverhoging.
- **Vouchers**: ook keuringen en certificaten. Je ziet cadeaubonnen en winkeltegoed met hun waarde, de volgende auto- of cv-ketelkeuring, vergunningen en certificaten. Wat het eerst verloopt staat bovenaan. Tik op **Ik heb het gebruikt** zodra je een voucher hebt besteed. Kortingscodes uit advertenties staan er niet bij.
- **Alle**: al je aankopen, met de nieuwste bovenaan. Zoek op product, winkel, bestelnummer of serienummer.

Tik op een regel om te zien wat erover bekend is en in welke e-mail dat staat. De bestanden ervan kun je daar ook openen.

Als een update The Machine iets nieuws leert, zoals over vouchers en keuringen, doorzoekt hij je eerder gelezen e-mails nog een keer, alleen daarvoor en wanneer je hem niet gebruikt.

In het begin leest je Machine het afgelopen jaar beetje bij beetje, eerst de laatste twee maanden. Hij begint na je eerste to-do's. Met Inbegrepen AI of je eigen ChatGPT-abonnement duurt dit een dag of twee. Met een Claude-abonnement of API-sleutel kan het tot twee weken duren. Op de pagina zie je hoever hij is en wanneer de rest klaar is.

Hij leest alleen zolang je nog niet meer dan de helft van je maandelijkse Inbegrepen AI hebt gebruikt. Daarna leest hij alleen nieuwe e-mail. De rest volgt zodra de nieuwe maand begint.

Met je eigen API-sleutel leest hij met een klein, goedkoop model. In totaal kost dat ongeveer een dollar. Als je provider geen model heeft dat goed genoeg is, wordt er niets gelezen totdat je op **Start met lezen** tikt. Op de pagina zie je eerst wat het kost, voor het afgelopen jaar en voor nieuwe e-mail daarna. Met een ander hoofdmodel vraagt hij het opnieuw.

Bestellingen die je eigen klanten bij jou plaatsen, staan er niet bij. Ook de facturen van klanten voor wie je de boekhouding doet, ontbreken. Een factuur aan een bedrijf dat je niet kent, telt alleen als die van jou zolang het om weinig van zulke bedrijven gaat.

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

De lijst bevat wat je Machine in je e-mail heeft gevonden en wat de routine **Abonnementen en proefperiodes** heeft gevonden, elk één keer en onder de naam die mensen ervoor gebruiken. Voor een regel moet er bewijs zijn dat het terugkomt: de e-mail zegt dat, of de betalingen komen regelmatig binnen. Een losse factuur staat onder **Andere rekeningen**. Een tegoedaanvulling of databundel voor een reis staat onder **Alle**.

Wat je niet kunt opzeggen, staat ook onder **Andere rekeningen**: belasting, sociale zekerheid en de wettelijk verplichte bijdrage aan de zorgverzekering. Daar staat ook wat een betaaldienst inhoudt op betalingen van je klanten, en een jaarfactuur waarop alleen de bedrijfsnaam staat. Een uitbetaling aan jou kost niets en staat niet op de pagina.

Als een product in e-mails onder twee namen voorkomt, de merknaam en het bedrijf erachter, staat het op één regel. Dat geldt ook voor een product waarvan de betaaldienst ontvangstbewijzen verstuurt naast die van het product zelf. Wat je ermee doet of eraan wijzigt, geldt voor beide namen. Iets waarvoor je via een appwinkel betaalt, krijgt een eigen naam, niet die van de appwinkel.

Na een update die alles opnieuw sorteert, staat er **Je abonnementen worden opnieuw gesorteerd** op de pagina. De totalen kunnen veranderen totdat die melding verdwijnt.

Een betaling telt alleen mee voor het bedrijf dat in de e-mail wordt genoemd, niet voor het portaal of de accountant die de e-mail heeft verstuurd. Een betaling die veel hoger is dan wat een regel gewoonlijk kost, wordt er niet bij opgeteld. Die staat onder **Alle** als **Niet zeker**.

Als het bedrag alleen in een bijgevoegde pdf staat, wordt het verwerkt zodra de pdf is uitgelezen. **Bedrag niet gevonden** betekent dat er niets leesbaars is gevonden. Open de e-mail om het bedrag te zien. Een factuur van 0.00 is bekend en blijft buiten de lijsten totdat er wel iets in rekening wordt gebracht.

Een regel zonder betaling in de afgelopen 13 maanden blijft alleen staan zolang er nog een datum aankomt, zoals het einde van een proefperiode of een verlenging, zolang een contract loopt of zolang het bedrijf facturen blijft sturen. Zonder zo’n datum staat de regel onder **Alle** en komt die vanzelf terug zodra er weer een betaling is. Een regel waarop je op **Houden** hebt getikt of die je hebt gewijzigd, blijft staan.

E-mails in spam of de prullenbak, en e-mails waarvan de afzender niet het genoemde bedrijf kan zijn, worden overgeslagen. Energie-, water-, internet- en telefooncontracten staan er ook in, met je verbruik als dat op de jaarfactuur staat.

Staat er in een e-mail alleen iets over de voorwaarden, zoals ‘12 maanden, opzegtermijn van twee maanden’, dan worden de einddatum en de laatste dag om op te zeggen berekend. Dat staat erbij. Bij verzekeringen en andere contracten die automatisch worden verlengd, schuiven de datums door naar de volgende looptijd.

Open een abonnement en tik op **Houden**, **Opzeggen** of **Al geannuleerd**. Dat is dezelfde keuze als bij de to-do van de routine: wat je hier houdt, wordt daar niet aan je gevraagd, totdat de prijs verandert.

Met **Opzeggen** open je de opzegpagina van het bedrijf of maak je een concept waarin je vraagt om opzegging. Dat wordt pas verstuurd als je het zelf verstuurt. Tik op **Al geannuleerd** zodra het is opgezegd.

Met **Al geannuleerd** verdwijnt de volgende afschrijving en telt de regel vanaf dat moment niet meer mee in de totalen. De regel blijft onder Abonnementen staan tot en met de dag waarvoor je hebt betaald, bijvoorbeeld ‘Eindigt op 4 jan.’ Daarna staat die onder **Alle**. Met **Ongedaan maken** op de regel zet je dit terug. Een openstaande to-do hierover wordt gesloten.

Wordt er daarna toch geld afgeschreven, dan staat de regel weer bovenaan: **In rekening gebracht nadat je hebt opgezegd**, met de betaling erbij. De laatste factuur voor de periode waarin je het nog gebruikte, telt niet mee.

Heb je een eigen bedrijf of meerdere bedrijven, dan is de lijst uitgesplitst naar wie betaalt: per bedrijf en **Privé**. Dat wordt bepaald aan de hand van de naam op de factuur, of anders van de mailbox waar de factuur binnenkwam. Open een regel en kies onder **Betaald door** een andere betaler om de aankoop te verplaatsen. Die leverancier blijft daarna bij die betaler staan.

Elke groep toont ongeveer wat die per maand en per jaar kost, in de valuta waarin je het meest koopt. Bij een grafiek gaat het om wat er is betaald: het gemiddelde van de volledige maanden sinds de eerste betaling en het totaal van het afgelopen jaar.

Rekeningen waarvan het bedrag wisselt, tellen mee op basis van het gemiddelde. Stuurt een bedrijf meerdere rekeningen per maand, dan zie je het totaal van de laatste volledige maand. Met twee klantnummers staan er twee regels. **Was** toont wat een regel kostte voordat de prijs steeg. Is de prijs met 5% of meer gestegen, dan wordt dat in kleur aangegeven.

Bedragen in andere valuta worden omgerekend met de dagkoersen van de Europese Centrale Bank. Een regel waarvan de looptijd, prijs of valuta onbekend is, telt niet mee in het totaal. Facturen die je naar klanten stuurt, staan niet in de lijst. Een factuur van het ene bedrijf van jou aan een ander bedrijf van jou geldt als kostenpost voor dat andere bedrijf.

**Per maand betaald** toont wat elk van de afgelopen twaalf maanden heeft gekost. Een factuur en het bijbehorende ontvangstbewijs tellen samen één keer mee. Een factuur die weken later wordt betaald, telt mee in de maand van de factuur, niet in de maand van de betaling. Tik op een balk om het bedrag te zien. De lopende maand heeft een gestreepte balk. Een groep waarvoor in minder dan zes maanden betalingen zijn gedaan, heeft geen grafiek.

Een abonnement dat is afgelopen, verdwijnt vanzelf uit de lijst. Dat geldt ook voor een abonnement waarvoor anderhalve periode lang niets is afgeschreven.

## Andere rekeningen

Wat een bedrijf je in rekening brengt zonder dat het om een abonnement gaat: een accountant, belastingen, sociale zekerheid, een freelancer of een school. Er is één regel per bedrijf, per betaler, met het totaal van de facturen van het afgelopen jaar, het aantal facturen en de datum van de laatste factuur. Open een regel om de facturen te zien. Facturen van een bedrijf dat onder **Abonnementen** staat, vind je daar in de regel die je opent.

Heb je een eigen bedrijf, kies dan in een geopende regel onder **Betaald door** een ander bedrijf om dat bedrijf met al zijn facturen te verplaatsen. Nieuwe facturen volgen daarna ook.

Het totaal van een groep bevat alleen bedragen die je Machine kent, omgerekend naar je eigen valuta. Je ziet ook hoeveel facturen niet zijn meegerekend. Wat je één keer hebt gekocht, zoals een hotelovernachting, taxirit of iets in een winkel, staat onder **Alle**. Een uitbetaling aan jou, een mislukte betaling of een rekeningoverzicht is geen factuur. Je hoeft hier niets bij te houden: je Machine heeft geen toegang tot je bank en laat dus niet zien wat nog betaald moet worden.

## Als er iets niet klopt

Klopt een naam, bedrag, datum, Werk of Privé niet, open dan de regel en tik op **…** en daarna op **Bewerken**. Wat je invult, blijft staan, ook als er nieuwe e-mail binnenkomt.

Tik op ✕ bij een regel, of open de regel en tik op **…** en daarna op **Verwijderen**. In de andere tabbladen verdwijnt de regel alleen uit die lijst. Onder **Alle** wordt de hele aankoop verwijderd. De regel blijft weg, ook als er nieuwe e-mail binnenkomt. Met **Ongedaan maken** zet je die terug.

**Niet zeker** laat zien wat je zelf kunt oplossen. Open de regel:

- Staat er in geen enkele e-mail dat het pakket is aangekomen? Vul dan de laatste dag in waarop je het nog kunt retourneren.
- Alleen een factuur, van een afzender die je nooit iets anders heeft gestuurd: tik op **Dit is van mij** of op **…** en daarna op **Verwijderen**.
- Een betaling die veel hoger is dan gebruikelijk voor dat bedrijf: hetzelfde.

Bij een bedrag zonder duidelijke valuta blijft het valutateken uit de e-mail staan, zoals $24.00, en telt het als Amerikaanse dollars. Uitzonderingen: uit andere bestellingen bij dezelfde winkel blijkt om welke dollar het gaat, of de winkel zit in je eigen land.

Geld in een andere valuta telt alleen mee als de e-mail dat bij het bedrag vermeldt. Een bedrag zonder valuta wordt als getal weergegeven en telt niet mee in de totalen, tenzij het adres van de winkel, de bankrekening waarop je moet betalen of andere e-mails van de winkel duidelijk maken om welke valuta het gaat.

## Pakketten met vertraging

Als een pakket drie dagen of langer later is dan de dag die de winkel heeft doorgegeven en de winkel sindsdien niets heeft gestuurd, krijg je één to-do om te vragen waar het pakket is. Die wordt automatisch gesloten zodra het pakket aankomt of de winkel iets stuurt.

Een factuur wordt nooit als betaald weergegeven zonder ontvangstbewijs of ander bewijs. Als je een e-mail verwijdert, wordt ook verwijderd wat daaruit afkomstig is.

Ook Vragen kan hier antwoorden op geven, bijvoorbeeld: “Waar heb ik mijn telefoon gekocht en wat kostte die?” Dat geldt ook voor Claude, ChatGPT en andere AI's die je hebt gekoppeld met **Berichten** ingeschakeld. Zie [Andere AI’s koppelen](ai-connections.md).
