---
title: Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die vanzelf up-to-date blijven.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: d6cc83122e111b92
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Personen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn per persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijnen en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

Op de pagina van een persoon, organisatie, project of belofte staat één teruglink, zowel op een computer als op een telefoon. Die brengt je terug naar het tabblad waar je de pagina vandaan hebt geopend, zoals **Inbox**, **To-do's** of **Agenda**, of anders naar de lijst, zoals **‹ Mensen**.

**‹ Inbox** brengt je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. Met de terugknop van je browser gebeurt hetzelfde.

## Zoeken

Het zoekveld bij Mensen, Organisaties of Projecten doorzoekt je hele Graph. De resultaten van de pagina zelf staan bovenaan, de rest onder **Elders in je Graph**.

Je kunt ook in je eigen taal beschrijven wie of wat je zoekt: *softwareoprichters in België met wie ik sinds de zomer niet heb gesproken*. Als niets die naam heeft, druk je op Enter of kies je **Mensen filteren op ‘…’**. Je Machine stelt dan de filters voor je in. Die verschijnen boven de lijst, net als andere filters, zodat je ziet wat hij heeft begrepen.

Als er niet op gefilterd kan worden, of als niets in je Graph overeenkomt, staat dat in één regel. De rest wordt wel toegepast. Een nieuwe beschrijving vervangt de filters die je al had. Bij **Team** kun je met dit veld alleen zoeken, zonder model.

Je model krijgt je zin en de filterwaarden die je hebt ingesteld, zoals je branches, tags en borden. Het krijgt nooit de mensen, organisaties of projecten uit de lijst.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 mensen bijgewerkt**. Tik erop om te zien wie en wat er is gewijzigd. Als je een naam opent, verschijnt de pagina met **Recente wijzigingen** open. Een stip markeert elke rij en bordtegel die vandaag is gewijzigd. Alleen wijzigingen van je eigen Machine sinds middernacht tellen mee.

## Filteren en sorteren

Met **Filteren** naast de tabbladen beperk je de lijst. Elke lijst heeft eigen filters.

- Mensen: functie, wat ze voor jou zijn, organisatie, branche, land, stad, nabijheid, laatste contact, eigenaar, tag en **Heeft een open project**.
- Organisaties: branche, specialisme, wat ze voor jou zijn, grootte, land, stad, laatste contact, eigenaar, tag en **Heeft een open project**.
- Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

Bij **Functie**, **Wat ze voor jou zijn** en **Stad** kun je meerdere woorden met komma's invullen, zoals *oprichter, CEO*. De branche van een persoon is die van diens organisatie. Hetzelfde geldt voor het land en de stad als die van de persoon zelf niet bekend zijn. Bij **Contact sinds** en **Geen contact sinds** vul je een datum in.

De filters die je hebt gekozen, staan boven de lijst. Tik op een filter om het te wijzigen, op **×** om het te verwijderen of op **Wissen** om alles te wissen. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon worden filters in een paneel geopend.

Met het sorteermenu sorteer je de lijst. Mensen en Organisaties sorteer je op nabijheid, nieuwste of oudste contact en naam. Organisaties kun je ook op grootte sorteren. Projecten sorteer je op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het tabblad dat je hebt geopend op als spreadsheet.

## Velden en tags

Klik onder Velden bij een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape maak je die ongedaan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je ze voor alle records van dat type. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan de tags van een persoon op diens pagina) en je vindt ze met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een nauw contact), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: de maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd weergegeven.

Wat je zelf invult, heeft voorrang op alle bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, kun je die met **Verjaardag toevoegen** onder Velden toevoegen. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk: die wordt nooit met je team gedeeld, ook niet bij een gedeeld record.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu bij Mensen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt aan de hand van de kopteksten en inhoud welke kolom wat is. Je kunt dit aanpassen. Als je model beschikbaar is, controleert het de kolommen ook en geeft het een korte reden als het twijfelt. Het ziet alleen de kopteksten, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. **Nakijken** toont ze als voor en na: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat ("€12k" is 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Haal het vinkje bij een type of rij weg om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een bestaand record in je Graph of wordt overgeslagen, met uitleg waarom. Een persoon wordt gekoppeld op basis van e-mailadres (of anders naam en organisatie), een organisatie op basis van website of naam en een project op basis van naam.
4. Met **Importeren** voeg je de nieuwe records toe en vul je de overeenkomende records aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of **Laatste import ongedaan maken** onder het sorteermenu, maak je de laatste import ongedaan zolang die records sindsdien niet zijn gewijzigd. Als daarbij een latere correctie zou worden overschreven, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Die staat onder Bij jou op de pagina bij **Eigenaar**. Dat ben jij, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** bij Filteren toon je alleen je eigen records. Elke wijziging verschijnt in de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de resultaten op wie iets heeft gedeeld, een organisatie (bij Mensen) of de status (bij Projecten). Wat je daar toevoegt, is van jou.

Klantwerk wordt gedeeld met de Machines van je teamgenoten, inclusief de eigenaar, velden en tags. Wat zij delen, verschijnt ook in jouw Machine. Bij elke thread staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).

Op de **Tijdlijn** van een record voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt het in de tijdlijn en de filters maar één keer mee. Beweeg de muis over de ingekorte lijst met **via** of tik erop om te zien wie het bericht heeft gedeeld.
