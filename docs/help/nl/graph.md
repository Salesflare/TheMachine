---
title: The Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die zichzelf up-to-date houden.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 9477221e7cf2bbb4
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Personen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon, organisatie, project of belofte heeft één teruglink, zowel op een computer als op een telefoon. Die link brengt je terug naar het tabblad vanwaar je de pagina opende, zoals **Inbox**, **To-do's** of **Agenda**, of naar de bijbehorende lijst, zoals **‹ Mensen**.

Met **‹ Inbox** ga je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. De terugknop van je browser doet hetzelfde.

## Zoeken

Het zoekveld bij Mensen, Organisaties of Projecten doorzoekt je hele Graph. Wat op de pagina staat, komt eerst; de rest vind je onder **Elders in je Graph**.

Je kunt ook in je eigen taal beschrijven wie of wat je zoekt: *softwareoprichters in België met wie ik sinds de zomer niet heb gesproken*. Als niets die naam heeft, druk je op Enter of kies je **Mensen filteren op ‘…’**. Je Machine stelt dan de filters voor je in. Die verschijnen boven de lijst, net als andere filters, zodat je ziet wat hij heeft begrepen.

Als er niet op gefilterd kan worden, of als niets in je Graph overeenkomt, krijg je dat in één regel te zien. De overige filters worden wel toegepast. Een nieuwe beschrijving vervangt de filters die je al had. Op **Team** en zonder model kun je met het veld alleen zoeken.

Je model krijgt je zin en de filterwaarden die je hebt ingesteld, zoals je branches, tags en borden. Het krijgt nooit de mensen, organisaties of projecten in de lijst te zien.

## Vandaag bijgewerkt

Boven aan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 mensen bijgewerkt**. Tik erop om te zien wie en wat er is gewijzigd. Een naam opent de pagina met **Recente wijzigingen** geopend. Een kleine stip markeert elke rij en tegel op het bord die vandaag is gewijzigd. Alleen wijzigingen van je Machine vanaf middernacht tellen mee.

## Filteren en sorteren

**Filteren**, naast de tabbladen, maakt de lijst kleiner. Elke lijst heeft eigen filters.

- Mensen: functie, wat ze voor jou zijn, organisatie, branche, land, stad, hoe goed je elkaar kent, laatste contact, eigenaar, tag en **Heeft een open project**.
- Organisaties: branche, specialisatie, wat ze voor jou zijn, grootte, land, stad, laatste contact, eigenaar, tag en **Heeft een open project**.
- Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

Bij **Functie**, **Wat ze voor jou zijn** en **Stad** kun je meerdere woorden invoeren, gescheiden door komma's, zoals *oprichter, CEO*. De branche van een persoon is die van de organisatie. Hetzelfde geldt voor het land en de stad, als die van de persoon zelf niet bekend zijn. Bij **Contact sinds** en **Geen contact sinds** voer je een datum in.

De filters die je hebt gekozen, verschijnen boven de lijst. Tik op een filter om het te wijzigen, op **×** om het te verwijderen of op **Wissen** om alles te wissen. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon worden filters als een paneel geopend.

Met het sorteermenu sorteer je de lijst. Mensen en Organisaties worden gesorteerd op hoe goed je elkaar kent, nieuwste of oudste contact en naam. Organisaties kun je ook op grootte sorteren. Projecten worden gesorteerd op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik bij Velden op een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape sluit je af zonder op te slaan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe voor alle records van dat type of verwijder je ze. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags zijn zichtbaar in de lijsten. Op een telefoon staan de tags van een persoon op diens pagina. Met **Filteren** kun je tags terugvinden.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een contact met wie je goed contact hebt), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Wat jij invult, gaat voor op alle andere bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, voeg je die toe met **Verjaardag toevoegen** onder Velden. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk en wordt nooit gedeeld met je team, ook niet bij een gedeeld record.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu bij Mensen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt op basis van de kopteksten en inhoud wat elke kolom bevat. Je kunt dit aanpassen. Als je model beschikbaar is, controleert het de kolommen ook en geeft het een korte uitleg als het ergens niet zeker van is. Het model ziet alleen de kopteksten, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. Bij **Nakijken** zie je de oorspronkelijke en aangepaste waarden naast elkaar: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat (‘€12k’ wordt 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Vink een soort aanpassing of rij uit om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een bestaand record in je Graph of wordt overgeslagen, met de reden erbij. Een persoon wordt herkend aan het e-mailadres, of anders aan de naam en organisatie. Een organisatie wordt herkend aan de website of naam. Een project wordt herkend aan de naam.
4. Met **Importeren** voeg je nieuwe records toe en vul je overeenkomende records aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of met **Laatste import ongedaan maken** onder het sorteermenu, maak je de laatste import ongedaan zolang die records sindsdien niet zijn gewijzigd. Als daarmee een latere correctie zou worden overschreven, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Je vindt **Eigenaar** onder Met jou op de pagina. Standaard ben jij de eigenaar, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** bij Filteren toon je alleen je eigen records. Elke wijziging verschijnt op de tijdlijn.

## Team

**Team**, naast Mijn, toont wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie het heeft gedeeld, een organisatie (Mensen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk met klanten wordt gedeeld met de Machines van je teamgenoten, inclusief eigenaar, velden en tags. Hun werk verschijnt ook op jouw Machine. Bij elke thread staat **Team** of **Alleen jij**. Zie [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een record voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt het maar één keer mee op de tijdlijn en in de filters. Beweeg de aanwijzer over de verkorte lijst met **via** of tik erop om te zien wie het bericht heeft gedeeld.
