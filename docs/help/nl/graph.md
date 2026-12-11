---
title: The Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die automatisch worden bijgewerkt.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07715408eb296907
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Personen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn per persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten in hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

Op een computer heeft een pagina die je ergens anders vandaan hebt geopend, zoals een naam in een Inbox-gesprek, linksboven **‹ Inbox** (of **‹ To-do's**, **‹ Agenda**). Daarmee ga je terug naar dezelfde plek: met hetzelfde filter, het gesprek nog open en de lijst waar je gebleven was. De terugknop van je browser en de terugknop op je muis doen hetzelfde.

Een pagina die je vanuit de Graph zelf opent, laat in plaats daarvan het pad binnen de Graph zien. Op een telefoon gebruik je **‹ Mensen** of de terugknop van je telefoon.

## Vandaag bijgewerkt

Boven elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 mensen bijgewerkt**. Tik erop om te zien wie en wat er is veranderd. Als je een naam opent, zie je de pagina met **Recente wijzigingen** geopend. Een klein stipje markeert elke rij en tegel op het bord die vandaag is gewijzigd. Alleen wijzigingen van je Machine zelf tellen mee, vanaf middernacht.

## Filteren en sorteren

Met **Filteren** naast de tabbladen beperk je de lijst. Elke lijst heeft eigen filters. Mensen: band, laatste contact, organisatie, eigenaar, tag en **Heeft een open project**. Organisaties: branche, specialisatie, grootte, land, laatste contact, eigenaar, tag en **Heeft een open project**. Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

De filters die je hebt gekozen, staan boven de lijst, samen met **Wissen**. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon worden de filters in een paneel geopend.

Met het sorteermenu sorteer je de lijst. Mensen en Organisaties kun je sorteren op band, nieuwste of oudste contact en naam. Organisaties ook op grootte. Projecten kun je sorteren op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je de huidige tab op als spreadsheet.

## Velden en tags

Klik onder Velden bij een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter sla je de wijziging op. Met **Annuleren** of Escape maak je de wijziging ongedaan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe aan of verwijder je ze van alle items van dat type. Met **Nieuw veld** voeg je een tekstveld, getalveld, datumveld of keuzelijst toe.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan iemands tags op de pagina van die persoon) en je vindt ze met **Filteren**.

## Verjaardag

De verjaardag van een persoon staat onder Contact, met de bron erbij: het Google-contact, een verjaardag in Google Calendar (de routine Verjaardagen slaat die op voor een nauw contact), een Facebook-import, je notities of jij. Met **Bewerken** stel je de verjaardag in of verbeter je die: een maand en dag, en het jaar als je dat weet. Dan wordt ook de leeftijd getoond.

Wat jij invult, gaat voor op alle andere bronnen en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die niet opnieuw toe.

Als er nog geen verjaardag is, voeg je die met **Verjaardag toevoegen** toe onder Velden. De routine Verjaardagen leest dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk en wordt nooit met je team gedeeld, ook niet bij een gedeeld item.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu bij Mensen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine schat op basis van de kolomkoppen en inhoud in welke kolom wat staat. Je kunt dit aanpassen. Als je model kan draaien, controleert het de kolommen ook en geeft het een korte uitleg als het ergens niet zeker van is. Het ziet alleen de kolomkoppen, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de correcties. Bij **Nakijken** zie je de oude en nieuwe waarde: extra spaties, namen in hoofdletters, telefoonnummers in internationaal formaat, typefouten in e-mailadressen (gmial.com), websites als domeinnaam, datums en waarden in allerlei formaten ("€12k" wordt 12000), meerdere tags in één cel, een anders gespelde fase en dezelfde rij twee keer. Haal het vinkje bij een type correctie of rij weg om die ongewijzigd te laten.
3. Controleer het voorbeeld. Elke rij is nieuw, komt overeen met een item in je Graph of wordt overgeslagen, met uitleg erbij. Een persoon wordt gekoppeld op basis van e-mailadres (anders op naam en organisatie), een organisatie op basis van website of naam en een project op basis van naam.
4. Met **Importeren** voeg je nieuwe items toe en vul je bestaande items aan. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of **Laatste import ongedaan maken** onder het sorteermenu, maak je de laatste import ongedaan zolang die items niet zijn gewijzigd. Als daarmee een latere correctie ongedaan zou worden gemaakt, krijg je in plaats daarvan te zien waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar. Die staat onder **Bij jou** op de pagina bij **Eigenaar**. Jij bent de eigenaar, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** onder Filteren toon je alleen je eigen items. Elke wijziging staat in de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie iets heeft gedeeld, een organisatie (Mensen) of status (Projecten). Wat je daar toevoegt, is van jou.

Klantwerk wordt gedeeld met de Machines van je teamgenoten, inclusief de eigenaar, velden en tags. Wat zij delen, staat ook in jouw Machine. Bij elke thread staat **Team** of **Alleen jij**. Bekijk [Team-Graph](team-graph.md).
