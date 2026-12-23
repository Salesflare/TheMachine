---
title: De Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die zichzelf up-to-date houden.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 7ff4a3b1ce8b34b2
---
Je Machine maakt op basis van je berichten, meetings en beslissingen een overzicht van wie je kent en wat er speelt. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Mensen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon, organisatie, project of belofte heeft één teruglink, zowel op een computer als op een telefoon. Die brengt je terug naar het tabblad van waaruit je de pagina opende, zoals **Inbox**, **To-do's** of **Agenda**, of anders naar de bijbehorende lijst, zoals **‹ Personen**.

Met **‹ Inbox** ga je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. De knop Terug in je browser doet hetzelfde.

## Zoeken

Met het zoekveld bij Personen, Organisaties of Projecten doorzoek je je hele Graph. Wat op de pagina staat, verschijnt bovenaan. De rest staat onder **Elders in je Graph**.

Je kunt ook in je eigen taal beschrijven wie of wat je zoekt: *softwareoprichters in België met wie ik sinds de zomer niet heb gesproken*. Als er niets met die naam is, druk je op Enter of kies je **Mensen filteren op ‘…’**. Je Machine stelt dan de filters voor je in. Die verschijnen boven de lijst, net als andere filters, zodat je ziet wat hij ervan heeft gemaakt.

Als er niet op iets gefilterd kan worden of er niets in je Graph aan je zoekopdracht voldoet, krijg je dat in één regel te zien. De overige filters worden wel toegepast. Een nieuwe beschrijving vervangt de filters die je al had. Op **Team** en zonder model zoekt het veld alleen.

Je model krijgt je zin en de filterwaarden die je hebt ingesteld, zoals je branches, tags en borden. Het krijgt nooit de mensen, organisaties of projecten in de lijst.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een korte melding over wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 mensen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Een naam opent de pagina met **Recente wijzigingen** geopend. Een kleine stip markeert elke rij en elk bordtegel dat vandaag is gewijzigd. Alleen wijzigingen van je Machine zelf, vanaf middernacht, tellen mee.

## Filteren en sorteren

Met **Filteren** naast de tabbladen maak je de lijst kleiner. Elke lijst heeft eigen filters.

- Personen: functietitel, wat iemand voor je is, organisatie, branche, land, stad, contactfrequentie, laatste contact, eigenaar, tag en **Heeft een open project**.
- Organisaties: branche, specialisme, wat de organisatie voor je is, omvang, land, stad, laatste contact, eigenaar, tag en **Heeft een open project**.
- Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

Bij **Functie**, **Wat ze voor jou zijn** en **Stad** kun je meerdere woorden invullen, gescheiden door komma's, zoals *oprichter, CEO*. De branche van een persoon is die van de organisatie. Hetzelfde geldt voor het land en de stad als die van de persoon zelf onbekend zijn. Bij **Contact sinds** en **Geen contact sinds** vul je een datum in.

De filters die je hebt gekozen staan boven de lijst. Tik op een filter om het aan te passen, op **×** om het te verwijderen, of op **Wissen** om alles te wissen. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon openen filters als een paneel.

Met het menu voor de volgorde sorteer je de lijst. Personen en Organisaties sorteer je op contactfrequentie, nieuwste of oudste contact en naam. Organisaties kun je ook op omvang sorteren. Projecten sorteer je op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het menu voor de volgorde sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik onder Velden bij een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape maak je die ongedaan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je ze voor alle records van dat type. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten. Op een telefoon staan de tags van een persoon op diens pagina. Met **Filteren** kun je op tags zoeken.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met erbij waar die vandaan komt: uit diens Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een contact dat je goed kent), een Facebook-import, je notities of van jou. Met **Bewerken** stel je de verjaardag in of pas je die aan: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Wat je zelf invult, gaat boven elke andere bron en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die daarna niet opnieuw toe.

Als er nog geen verjaardag is, kun je die met **Verjaardag toevoegen** onder Velden toevoegen. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is privé en wordt nooit gedeeld met je team, ook niet bij een gedeeld record.

## Een spreadsheet importeren

Met **CSV importeren…** onder het menu voor de volgorde bij Personen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt op basis van de kopteksten en inhoud aan wat elke kolom is. Je kunt dit aanpassen. Als je model kan worden gebruikt, controleert het de kolommen ook en geeft het een korte uitleg als het ergens niet zeker van is. Het ziet alleen de kopteksten, enkele waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. Met **Nakijken** zie je ze voor en na: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat ("€12k" wordt 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Haal het vinkje bij een type of rij weg om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een record in je Graph of wordt overgeslagen, met een uitleg erbij. Een persoon wordt herkend aan het e-mailadres (anders aan naam en organisatie), een organisatie aan de website of naam en een project aan de naam.
4. Met **Importeren** voeg je nieuwe records toe en vul je overeenkomende records aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of met **Laatste import ongedaan maken** onder het menu voor de volgorde, maak je de laatste import ongedaan zolang die records sindsdien niet zijn gewijzigd. Als daarmee een latere correctie ongedaan zou worden gemaakt, krijg je te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar: **Eigenaar** onder Met jou op de pagina. Dat ben jij, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** in Filteren zie je alleen je eigen records. Elke wijziging staat in de tijdlijn.

## Team

Met **Team** naast **Mijn** zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde menu voor de volgorde. Met **Filteren** filter je op wie iets heeft gedeeld, een organisatie (Personen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk met klanten wordt gedeeld met de Machines van je teamgenoten, inclusief eigenaar, velden en tags. Hun werk verschijnt ook op jouw Machine. Bij elke thread staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een record voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt het maar één keer mee in de tijdlijn en de filters. Beweeg de aanwijzer over de ingekorte lijst met **via**, of tik erop, om te zien wie het bericht heeft gedeeld.
