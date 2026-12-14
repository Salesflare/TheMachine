---
title: The Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die vanzelf worden bijgewerkt.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 00ee684c14d5ed2f
---
Je Machine maakt op basis van je berichten, meetings en beslissingen een overzicht van met wie je contact hebt en wat er speelt. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Personen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn per persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Wijzigingen die je zelf aanbrengt, zijn meteen zichtbaar. Nieuwe personen, nieuwe berichten in hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

Op de pagina van een persoon staat op computer en telefoon één teruglink: **‹ Inbox** als je de pagina hebt geopend vanuit een gesprek in Inbox, of **‹ Personen** om naar de lijst met personen te gaan.

Met **‹ Inbox** ga je terug naar hetzelfde filter, het geopende gesprek en dezelfde plek in de lijst. Met de terugknop van je browser doe je hetzelfde. Andere records in Graph kunnen ook teruglinken naar het tabblad waaruit je ze hebt geopend, zoals **‹ To-do's** of **‹ Agenda**.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 personen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Als je op een naam tikt, wordt de pagina geopend met **Recente wijzigingen** open. Een klein puntje markeert elke rij en elke tegel op een bord die vandaag is gewijzigd. Alleen eigen wijzigingen van je Machine vanaf middernacht tellen mee.

## Filteren en sorteren

Met **Filteren** naast de tabbladen beperk je de lijst. Elke lijst heeft eigen filters. Personen: nabijheid, laatste contact, organisatie, eigenaar, tag en **Heeft een open project**. Organisaties: branche, specialisatie, grootte, land, laatste contact, eigenaar, tag en **Heeft een open project**. Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

De filters die je hebt gekozen, staan boven de lijst, met **Wissen**. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon openen de filters in een paneel.

Met het sorteermenu sorteer je de lijst. Personen en Organisaties worden gesorteerd op nabijheid, nieuwste of oudste contact en naam. Organisaties kun je ook sorteren op grootte. Projecten worden gesorteerd op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het tabblad dat je bekijkt op als spreadsheet.

## Velden en tags

Klik onder Velden op een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape maak je die ongedaan. Met **Verwijderen** wis je de waarde.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je ze voor alle records van dat type. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan de tags van een persoon op diens pagina) en je vindt ze met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een nauw contact), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: de maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Wat je zelf invult, gaat voor op alle andere bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, kun je die met **Verjaardag toevoegen** onder Velden toevoegen. De routine Verjaardagen gebruikt dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk: die wordt nooit met je team gedeeld, ook niet op een gedeeld record.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu van Personen, Organisaties of Projecten voeg je een spreadsheet toe die is opgeslagen als CSV.

1. Controleer de kolommen. Je Machine doet op basis van de koppen en de inhoud een inschatting van de kolomindeling. Je kunt die aanpassen. Als je model kan draaien, controleert het de kolommen ook en geeft het een korte reden als het ergens niet zeker van is. Het ziet alleen de koppen, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. Met **Nakijken** zie je ze voor en na de wijziging: extra spaties, namen in hoofdletters, telefoonnummers in internationale notatie, typefouten in e-mailadressen (gmial.com), websites teruggebracht tot hun domeinnaam, datums en waarden in verschillende notaties ("€12k" wordt 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Vink een type of rij uit om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een record in je Graph of wordt overgeslagen, met uitleg erbij. Een persoon wordt herkend aan het e-mailadres (of anders aan de naam en organisatie), een organisatie aan de website of naam en een project aan de naam.
4. Met **Importeren** voeg je nieuwe records toe en vul je bestaande records aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of **Laatste import ongedaan maken** onder het sorteermenu, maak je de laatste import ongedaan zolang die records sindsdien niet zijn gewijzigd. Als daarmee een latere correctie zou worden overschreven, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Die staat onder Met jou op de pagina: **Eigenaar**. Dat ben jij, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** in Filteren toon je alleen je eigen records. Elke wijziging staat in de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie iets heeft gedeeld, een organisatie (Personen) of status (Projecten). Wat je daar toevoegt, is van jou.

Klantwerk wordt gedeeld met de Machines van je teamgenoten, inclusief de eigenaar, velden en tags. Wat zij delen, verschijnt ook bij jou. Bij elk gesprek staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een record voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt de tijdlijn het maar één keer mee, ook bij de filters. Beweeg de muis over de ingekorte lijst met **via** of tik erop om te zien wie het bericht heeft gedeeld.
