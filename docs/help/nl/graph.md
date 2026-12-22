---
title: De Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die zichzelf up-to-date houden.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 4a4a2a634b015461
---
Je Machine maakt op basis van je berichten, meetings en beslissingen een overzicht van wie je spreekt en wat er speelt. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Mensen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon, organisatie, project of belofte heeft één teruglink, zowel op een computer als op een telefoon. Die brengt je terug naar het tabblad vanwaar je de pagina opende, zoals **Inbox**, **To-do's** of **Agenda**, of anders naar de bijbehorende lijst, zoals **‹ Personen**.

**‹ Inbox** brengt je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. Met de terugknop van je browser gebeurt hetzelfde.

## Zoeken

Met het zoekveld bij Personen, Organisaties of Projecten doorzoek je je hele Graph. Wat op de pagina staat, komt eerst. De rest staat onder **Elders in je Graph**.

Je kunt ook in je eigen taal beschrijven wie of wat je zoekt: *software-oprichters in België met wie ik sinds de zomer niet heb gesproken*. Als niets die naam heeft, druk je op Enter of kies je **Personen filteren op ‘…’**. Je Machine stelt dan de filters voor je in. Ze verschijnen boven de lijst, net als elk ander filter, zodat je ziet wat hij heeft begrepen.

Als er niet op iets gefilterd kan worden, of als niets in je Graph overeenkomt, laat je Machine dat in één regel weten. De rest wordt wel toegepast. Een nieuwe beschrijving vervangt de filters die je al had. Bij **Team**, en zonder model, kun je in het veld alleen zoeken.

Je model ontvangt je zin en de filterwaarden die je hebt ingesteld, zoals je sectoren, tags en borden. Het ontvangt nooit de mensen, organisaties of projecten in de lijst.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 personen bijgewerkt**. Tik erop om te zien wie of wat er is gewijzigd. Als je een naam opent, staat **Recente wijzigingen** open. Een klein puntje markeert elke rij en elk bordtegel die vandaag is gewijzigd. Alleen wijzigingen van je Machine zelf sinds middernacht tellen mee.

## Filteren en sorteren

Met **Filteren** naast de tabbladen beperk je de lijst. Elke lijst heeft eigen filters.

- Personen: functie, wat iemand voor je is, organisatie, sector, land, stad, contactfrequentie, laatste contact, eigenaar, tag en **Heeft een open project**.
- Organisaties: sector, specialisatie, wat ze voor je zijn, grootte, land, stad, laatste contact, eigenaar, tag en **Heeft een open project**.
- Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

Bij **Functie**, **Wat ze voor jou zijn** en **Stad** kun je meerdere woorden invoeren, gescheiden door komma's, zoals *oprichter, CEO*. De sector van een persoon is die van diens organisatie. Hetzelfde geldt voor het land en de stad als die van de persoon zelf onbekend zijn. Bij **Contact sinds** en **Geen contact sinds** vul je een datum in.

De filters die je hebt gekozen, staan boven de lijst. Tik op een filter om het aan te passen, op **×** om het te verwijderen, of op **Wissen** om alles te wissen. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon openen filters in een schuifpaneel.

Met het sorteermenu sorteer je de lijst. Personen en Organisaties kun je sorteren op contactfrequentie, recentste of oudste contact en naam. Organisaties kun je ook op grootte sorteren. Projecten kun je sorteren op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik onder Velden bij een persoon, organisatie of project op een waarde om die aan te passen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape verlaat je het veld. Met **Verwijderen** maak je het leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe of verwijder je ze voor alle items van dat type. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan de tags van een persoon op diens pagina) en je kunt ze vinden met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: diens Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een nauw contact), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of corrigeer je die: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd weergegeven.

Wat jij invult, heeft voorrang op alle andere bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, kun je die met **Verjaardag toevoegen** onder Velden toevoegen. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk: die wordt nooit met je team gedeeld, ook niet bij een gedeeld item.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu bij Personen, Organisaties of Projecten voeg je een als CSV opgeslagen spreadsheet toe.

1. Controleer de kolommen. Je Machine raadt op basis van de koppen en inhoud aan wat elke kolom bevat. Je kunt dit aanpassen. Als je model beschikbaar is, controleert het de kolommen ook en geeft het een korte reden als het ergens niet zeker van is. Het ziet alleen de koppen, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. Bij **Nakijken** zie je ze als voor en na: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat ("€12k" is 12000), meerdere tags in één cel, een anders gespelde fase en dezelfde rij twee keer. Schakel een type of rij uit om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een item in je Graph of wordt overgeslagen, met uitleg. Een persoon wordt gekoppeld op basis van e-mailadres (anders op naam en organisatie), een organisatie op basis van website of naam en een project op basis van naam.
4. Met **Importeren** voeg je nieuwe items toe en vul je bestaande items aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of **Laatste import ongedaan maken** onder het sorteermenu, maak je de laatste import ongedaan zolang die items niet zijn gewijzigd. Als hiermee een latere correctie zou worden overschreven, legt je Machine uit waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Die staat onder Met jou op de pagina bij **Eigenaar**. Dat ben jij, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** in Filteren zie je alleen je eigen items. Elke wijziging staat in de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie het item heeft gedeeld, een organisatie (Personen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk voor klanten wordt gedeeld met de Machines van je teamgenoten, inclusief eigenaar, velden en tags. Wat zij delen, verschijnt ook op die van jou. Bij elke thread staat **Team** of **Alleen jij**. Zie [Team-Graph](team-graph.md).

Bij **Tijdlijn** van een item voegt **Team** gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, telt het in de tijdlijn en de filters maar één keer mee. Wijs de verkorte lijst met **via** aan of tik erop om te zien wie het bericht heeft gedeeld.
