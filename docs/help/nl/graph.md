---
title: De Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die zichzelf bijwerken.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 20f15968a3d7574b
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Mensen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn voor elke persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon, organisatie, project of belofte heeft één teruglink, zowel op een computer als op een telefoon. Die brengt je terug naar het tabblad van waaruit je de pagina opende, zoals **Inbox**, **To-do's** of **Agenda**, of naar de lijst, zoals **‹ Personen**.

Met **‹ Inbox** ga je terug naar hetzelfde filter, dezelfde geopende conversatie en dezelfde plek in de lijst. De terugknop van je browser doet hetzelfde.

## Zoeken

Het zoekveld bij Personen, Organisaties of Projecten doorzoekt je hele Graph. Wat op de pagina staat, komt eerst. De rest staat onder **Elders in je Graph**.

Je kunt ook in je eigen woorden beschrijven wie of wat je zoekt: *softwareoprichters in België met wie ik sinds de zomer niet heb gesproken*. Als er niets met die naam wordt gevonden, druk je op Enter of op **Personen filteren op ‘…’**. Je Machine stelt dan de filters voor je in. Ze verschijnen boven de lijst, net als elk ander filter, zodat je ziet wat hij heeft begrepen.

Als er niet op gefilterd kan worden of niets in je Graph overeenkomt, krijg je dat in één regel te zien. De rest wordt wel toegepast. Een nieuwe beschrijving vervangt de filters die je al had. Op **Team**, en zonder model, kun je met het veld alleen zoeken.

Je model krijgt je zin en de filterwaarden die je hebt ingesteld, zoals je branches, tags en borden. Het krijgt nooit de mensen, organisaties of projecten in de lijst.

## Vandaag bijgewerkt

Boven aan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 personen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Als je op een naam tikt, wordt hun pagina geopend met **Recente wijzigingen** open. Een kleine stip markeert elke rij en elk bordtegel dat vandaag is gewijzigd. Alleen wijzigingen die je Machine zelf sinds middernacht heeft aangebracht, tellen mee.

## Filteren en sorteren

**Filteren**, naast de tabbladen, maakt de lijst kleiner. Elke lijst heeft eigen filters.

- Personen: functie, wat ze voor jou zijn, organisatie, branche, land, stad, contactfrequentie, laatste contact, eigenaar, tag en **Heeft een open project**.
- Organisaties: branche, specialisatie, wat ze voor jou zijn, grootte, land, stad, laatste contact, eigenaar, tag en **Heeft een open project**.
- Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

Bij **Functie**, **Wat ze voor jou zijn** en **Stad** kun je meerdere woorden invoeren, gescheiden door komma's, zoals *oprichter, CEO*. De branche van een persoon is die van de organisatie. Hetzelfde geldt voor het land en de stad als die van de persoon zelf onbekend zijn. Bij **Contact sinds** en **Geen contact sinds** vul je een datum in.

De filters die je hebt gekozen, staan boven de lijst. Tik op een filter om het aan te passen, op **×** om het te verwijderen of op **Wissen** om alles te wissen. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon worden filters in een venster geopend.

Met het sorteermenu sorteer je de lijst. Personen en Organisaties kun je sorteren op contactfrequentie, nieuwste of oudste contact en naam. Organisaties kun je ook sorteren op grootte. Projecten kun je sorteren op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden**, onder het sorteermenu, sla je het tabblad dat je bekijkt op als spreadsheet.

## Velden en tags

Klik onder Velden bij een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape sluit je af zonder wijzigingen. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je ze voor alle items van dat type. Met **Nieuw veld** voeg je een tekstveld, getalveld, datumveld of keuzelijst toe.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten. Op een telefoon staan de tags van een persoon op diens pagina. Met **Filteren** kun je tags zoeken.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een contact met wie je veel contact hebt), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: de maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Wat jij hebt ingevoerd, heeft voorrang op elke andere bron en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als twee bronnen verschillende dagen aangeven, kunnen beide met hun bron worden getoond. Druk op de juiste dag. Als er geen verjaardag is, voeg je die met **Verjaardag toevoegen** toe onder Velden. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk en wordt nooit met je team gedeeld, ook niet bij een gedeeld item.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu bij Personen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt aan de hand van de koppen en inhoud welke kolom wat is. Je kunt dit aanpassen. Als je model beschikbaar is, controleert het de kolommen ook en geeft het een korte reden als het ergens niet zeker van is. Het model ziet alleen de koppen, enkele waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. **Nakijken** toont ze als voor en na: extra spaties, namen in hoofdletters, telefoonnummers in internationale notatie, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat ("€12k" is 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Vink een type aanpassing of een rij uit om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een item dat al in je Graph staat, of wordt overgeslagen. Je ziet ook waarom. Een persoon wordt gekoppeld op basis van e-mailadres (of anders naam en organisatie), een organisatie op basis van website of naam en een project op basis van naam.
4. Met **Importeren** voeg je nieuwe items toe en vul je de bestaande items aan. Een lege cel verandert niets.

Met **Ongedaan maken** meteen na het importeren, of met **Laatste import ongedaan maken** onder het sorteermenu, maak je de laatste import ongedaan zolang die items sindsdien niet zijn gewijzigd. Als een latere correctie anders zou worden overschreven, krijg je te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Je vindt **Eigenaar** onder Bij jou op de pagina. Jij bent de eigenaar, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** bij Filteren toon je alleen je eigen items. Elke wijziging staat in de tijdlijn.

## Team

**Team**, naast Mijn, toont wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie iets heeft gedeeld, op organisatie (Personen) of op status (Projecten). Wat je daar toevoegt, is van jou.

Werk voor klanten wordt gedeeld met de Machines van je teamgenoten, inclusief eigenaar, velden en tags. Wat zij delen, verschijnt ook op die van jou. Bij elke thread staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een item voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt het in de tijdlijn en de filters maar één keer mee. Beweeg de cursor over de verkorte lijst met **via**, of tik erop, om te zien wie het bericht heeft gedeeld.
