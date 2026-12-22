---
title: De Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die zichzelf up-to-date houden.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 80625f5749ca55d8
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Mensen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn per persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon heeft op zowel een computer als een telefoon één teruglink: **‹ Inbox** als je de pagina opende vanuit een gesprek in Inbox, of **‹ Personen** om naar de lijst met personen te gaan.

Met **‹ Inbox** ga je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. De terugknop van je browser doet hetzelfde. Een organisatie, project of belofte linkt terug naar het tabblad waar je het hebt geopend, zoals **‹ To-do's** of **‹ Agenda**, of anders naar de bijbehorende lijst.

## Zoeken

Het zoekveld bij Personen, Organisaties of Projecten doorzoekt je hele Graph. Wat op de pagina staat, verschijnt eerst; de rest staat onder **Elders in je Graph**.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 personen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Als je een naam opent, zie je de pagina met **Recente wijzigingen** geopend. Een klein puntje markeert elke rij en elk bordtegel die vandaag is gewijzigd. Alleen wijzigingen van je eigen Machine sinds middernacht tellen mee.

## Filteren en sorteren

Met **Filteren**, naast de tabbladen, beperk je de lijst. Elke lijst heeft eigen filters. Personen: hoe goed je iemand kent, laatste contact, organisatie, eigenaar, tag en **Heeft een open project**. Organisaties: branche, specialisme, grootte, land, laatste contact, eigenaar, tag en **Heeft een open project**. Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

De filters die je hebt gekozen staan boven de lijst, met **Wissen**. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon openen filters als een paneel.

Met het sorteermenu sorteer je de lijst. Personen en Organisaties worden gesorteerd op hoe goed je iemand kent, nieuwste of oudste contact en naam. Organisaties kun je ook op grootte sorteren. Projecten worden gesorteerd op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik onder Velden op een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging; met **Annuleren** of Escape laat je die ongedaan; met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (**Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je die voor alle records van dat type. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan de tags van een persoon op diens pagina) en je vindt ze met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een contact dat je goed kent), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Wat jij invult, gaat voor op alle andere bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, voeg je die toe met **Verjaardag toevoegen** onder Velden. De routine Verjaardagen leest dezelfde verjaardag die op de pagina staat. Een verjaardag is persoonlijk: die wordt nooit gedeeld met je team, ook niet op een gedeeld record.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu van Personen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt op basis van de koppen en inhoud welke gegevens in welke kolom staan. Je kunt dit aanpassen. Als je model kan worden uitgevoerd, controleert het de kolommen ook en geeft het een korte reden als het twijfelt. Het ziet alleen de koppen, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. Bij **Nakijken** zie je ze naast elkaar, voor en na: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domeinnaam, datums en waarden in elk formaat ("€12k" wordt 12000), meerdere tags in één cel, een anders gespelde fase en dezelfde rij die twee keer voorkomt. Haal het vinkje bij een soort aanpassing of rij weg om die zo te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een bestaand record in je Graph of wordt overgeslagen, met een uitleg erbij. Een persoon wordt herkend aan het e-mailadres (anders aan de naam en organisatie), een organisatie aan de website of naam en een project aan de naam.
4. Met **Importeren** voeg je de nieuwe records toe en vul je de bestaande aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import of **Laatste import ongedaan maken** onder het sorteermenu maak je de laatste import ongedaan, zolang die records sindsdien niet zijn gewijzigd. Als daarmee een latere correctie zou worden overschreven, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Die staat onder Met jou op de pagina bij **Eigenaar**. Dat ben jij, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** bij Filteren zie je alleen jouw records. Elke wijziging staat in de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie iets heeft gedeeld, een organisatie (Personen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk voor klanten wordt gedeeld met de Machines van je teamgenoten, inclusief eigenaar, velden en tags. Wat zij delen, verschijnt ook op die van jou. Bij elk gesprek staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een record voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt de tijdlijn het één keer mee, ook in de filters. Beweeg de muis over de verkorte lijst bij **via** of tik erop om te zien wie het bericht heeft gedeeld.
