---
title: De Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die vanzelf up-to-date blijven.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: bb3d6a1e45eff3a8
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Mensen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fasen, zoals deals in een CRM.

Wijzigingen die je zelf aanbrengt, zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon, organisatie, project of belofte heeft één teruglink, zowel op een computer als op een telefoon. Die brengt je terug naar het tabblad van waaruit je de pagina opende, zoals **Inbox**, **To-do's** of **Kalender**, of naar de bijbehorende lijst, zoals **‹ Personen**.

**‹ Inbox** brengt je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. De terugknop van je browser doet hetzelfde.

## Zoeken

Met het zoekveld bij Personen, Organisaties of Projecten zoek je in je hele Graph. De resultaten op de pagina staan bovenaan, de rest staat onder **Elders in je Graph**.

Je kunt ook in je eigen woorden beschrijven wie of wat je zoekt: *softwareoprichters in België met wie ik sinds de zomer geen contact heb gehad*. Als er niets met die naam bestaat, druk je op Enter of **Mensen filteren op ‘…’**. Je Machine stelt dan de filters voor je in. Die verschijnen boven de lijst, net als andere filters, zodat je ziet wat hij heeft begrepen.

Als er niet op iets gefilterd kan worden, of als niets in je Graph overeenkomt, krijg je dat in één regel te horen. De rest van de filters wordt wel toegepast. Een nieuwe beschrijving vervangt de filters die je al had. Op **Team** en zonder model kun je in het veld alleen zoeken.

Je model krijgt je zin en de filterwaarden die je hebt ingesteld, zoals je branches, tags en borden. Het krijgt nooit de mensen, organisaties of projecten uit de lijst.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 mensen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Een naam opent de pagina met **Recente wijzigingen** geopend. Een kleine stip geeft aan welke rij en welk borditem hij vandaag heeft gewijzigd. Alleen wijzigingen van je Machine sinds middernacht tellen mee.

## Filteren en sorteren

Met **Filteren** naast de tabbladen maak je de lijst kleiner. Elke lijst heeft eigen filters.

- Mensen: functie, wat ze voor jou zijn, organisatie, branche, land, stad, hoe goed je elkaar kent, laatste contact, eigenaar, tag en **Heeft een open project**.
- Organisaties: branche, specialisme, wat ze voor jou zijn, grootte, land, stad, laatste contact, eigenaar, tag en **Heeft een open project**.
- Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

Bij **Functie**, **Wat ze voor jou zijn** en **Stad** kun je meerdere woorden invoeren, gescheiden door komma's, zoals *oprichter, CEO*. De branche van een persoon is die van diens organisatie. Hetzelfde geldt voor het land en de stad als die van de persoon zelf onbekend zijn. Bij **Contact sinds** en **Geen contact sinds** vul je een datum in.

De gekozen filters staan boven de lijst. Tik op een filter om het aan te passen, op **×** om het te verwijderen of op **Wissen** om alle filters te wissen. Bij Projecten geldt één filter voor zowel de lijst als het bord. Op een telefoon openen filters in een paneel.

Met het sorteermenu sorteer je de lijst. Mensen en Organisaties sorteer je op hoe goed je elkaar kent, meest of minst recente contact en naam. Organisaties kun je ook op grootte sorteren. Projecten sorteer je op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik bij Velden op een persoon, organisatie of project op een waarde om die aan te passen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape laat je die staan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je ze voor alle items van dat type. Met **Nieuw veld** voeg je een tekstveld, getal, datum of keuze uit een lijst toe.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan de tags van een persoon op diens pagina) en je vindt ze met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: hun Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een contact met wie je veel contact hebt), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd weergegeven.

Wat jij invult, gaat voor op alle andere bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, kun je die met **Verjaardag toevoegen** onder Velden toevoegen. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is privé en wordt nooit met je team gedeeld, ook niet bij een gedeeld item.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu van Personen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt aan de hand van de kolomkoppen en de inhoud wat elke kolom bevat. Je kunt dit aanpassen. Als je model beschikbaar is, controleert het de kolommen ook en geeft het een korte reden als het twijfelt. Het ziet alleen de kolomkoppen, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. **Nakijken** toont de oorspronkelijke en aangepaste waarden: extra spaties, namen in hoofdletters, telefoonnummers in internationale notatie, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat ("€12k" wordt 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Haal het vinkje bij een soort aanpassing of rij weg om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een item in je Graph of wordt overgeslagen, met een uitleg erbij. Een persoon wordt gematcht op e-mailadres (of anders op naam en organisatie), een organisatie op website of naam en een project op naam.
4. Met **Importeren** voeg je de nieuwe items toe en vul je de overeenkomsten aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import of **Laatste import ongedaan maken** onder het sorteermenu draai je de laatste import terug, zolang die items sindsdien niet zijn gewijzigd. Als een latere correctie daardoor overschreven zou worden, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Je ziet **Eigenaar** onder Met jou op de pagina. Jij bent de eigenaar, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** bij Filteren toon je alleen je eigen items. Elke wijziging verschijnt op de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie het item heeft gedeeld, een organisatie (Mensen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk met klanten wordt gedeeld met de Machines van je teamgenoten, inclusief de eigenaar, velden en tags. Items van je teamgenoten verschijnen ook op jouw Machine. Bij elke thread staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een item voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt het in de tijdlijn en de filters maar één keer mee. Beweeg de muis over de verkorte lijst met **via** of tik erop om te zien wie het bericht heeft gedeeld.
