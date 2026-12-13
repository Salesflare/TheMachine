---
title: De Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die vanzelf worden bijgewerkt.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: a77335451c4a0391
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Personen](people.md): iedereen met wie je contact hebt, met een overzicht en tijdlijn voor elke persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon heeft op zowel een computer als een telefoon één teruglink: **‹ Inbox** als je de pagina hebt geopend vanuit een Inbox-conversatie, of **‹ Mensen** om naar de lijst met mensen te gaan.

Met **‹ Inbox** ga je terug naar hetzelfde filter, dezelfde geopende conversatie en dezelfde plek in de lijst. De terugknop van je browser doet hetzelfde. Andere Graph-records kunnen ook teruglinken naar het tabblad waaruit je ze hebt geopend, zoals **‹ To-do's** of **‹ Agenda**.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, bijvoorbeeld **Vandaag 4 mensen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Tik op een naam om de pagina van die persoon te openen, met **Recente wijzigingen** open. Een stip markeert elke rij en tegel op het bord die vandaag is gewijzigd. Alleen wijzigingen van je Machine sinds middernacht tellen mee.

## Filteren en sorteren

Met **Filteren**, naast de tabbladen, maak je de lijst kleiner. Elke lijst heeft eigen filters. Mensen: hoe hecht het contact is, laatste contact, organisatie, eigenaar, tag en **Heeft een open project**. Organisaties: branche, specialisme, grootte, land, laatste contact, eigenaar, tag en **Heeft een open project**. Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

De filters die je hebt gekozen, staan boven de lijst, samen met **Wissen**. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon openen de filters in een paneel.

Met het sorteermenu sorteer je de lijst. Mensen en Organisaties sorteer je op hoe hecht het contact is, nieuwste of oudste contact en naam. Organisaties kun je ook sorteren op grootte. Projecten sorteer je op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik onder Velden bij een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape sluit je af zonder op te slaan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe voor alle records van dat type of verwijder je ze. Met **Nieuw veld** voeg je een veld toe: tekst, een getal, een datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan de tags van een persoon op diens pagina) en je kunt ze vinden met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een nauw contact), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Je eigen invoer heeft voorrang op alle bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, kun je die met **Verjaardag toevoegen** onder Velden toevoegen. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is privé: die wordt nooit met je team gedeeld, ook niet bij een gedeeld record.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu bij Mensen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt op basis van de kolomnamen en inhoud wat elke kolom bevat. Je kunt dit aanpassen. Als je model kan draaien, controleert het de kolommen ook en geeft het een korte uitleg als het ergens niet zeker van is. Het ziet alleen de kolomnamen, enkele waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. **Nakijken** toont de oude en nieuwe waarden: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domeinnaam, datums en waarden in elk formaat ("€12k" is 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Haal het vinkje bij een type of rij weg om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een bestaand record in je Graph of wordt overgeslagen, met uitleg erbij. Een persoon wordt herkend aan het e-mailadres (of anders aan naam en organisatie), een organisatie aan de website of naam en een project aan de naam.
4. Met **Importeren** voeg je nieuwe records toe en vul je bestaande records aan. Een lege cel brengt geen wijzigingen aan.

Met **Ongedaan maken** meteen daarna, of **Laatste import ongedaan maken** onder het sorteermenu, draai je de laatste import terug zolang de records sindsdien niet zijn gewijzigd. Als een latere correctie daardoor zou worden overschreven, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Je vindt **Eigenaar** onder Bij jou op de pagina. Jij bent de eigenaar, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** in Filteren toon je alleen je eigen records. Elke wijziging staat in de tijdlijn.

## Team

Met **Team**, naast Mijn, zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie iets heeft gedeeld, een organisatie (Mensen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk voor klanten wordt gedeeld met de Machines van je teamgenoten, inclusief de eigenaar, velden en tags. Hun werk verschijnt ook op die van jou. Bij elke thread staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).
