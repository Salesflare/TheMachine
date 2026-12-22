---
title: Graph
area: graph
summary: De mensen, organisaties en projecten in je berichten, die zichzelf up-to-date houden.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07c7a3fd396c86a1
---
Je Machine brengt in kaart met wie je contact hebt en wat er speelt, op basis van je berichten, meetings en beslissingen. Je hoeft niets in te stellen en alles blijft op je Machine.

- [Mensen](people.md): iedereen met wie je contact hebt, met een samenvatting en tijdlijn per persoon.
- [Organisaties](organizations.md): de bedrijven waar ze werken, met hun mensen en projecten.
- [Projecten](projects.md): wat er speelt, op borden met fases, zoals deals in een CRM.

Je eigen wijzigingen zijn meteen zichtbaar. Nieuwe mensen, nieuwe berichten op hun tijdlijn en opgezochte gegevens verschijnen binnen 30 minuten.

## Terug naar waar je was

De pagina van een persoon, organisatie, project of belofte heeft één teruglink, zowel op een computer als op een telefoon. Die brengt je terug naar het tabblad van waaruit je de pagina opende, zoals **Inbox**, **To-do's** of **Agenda**, of naar de bijbehorende lijst, zoals **‹ Personen**.

**‹ Inbox** brengt je terug naar hetzelfde filter, hetzelfde geopende gesprek en dezelfde plek in de lijst. De knop Terug van je browser doet hetzelfde.

## Zoeken

Met het zoekveld bij Personen, Organisaties of Projecten doorzoek je je hele Graph. Eerst zie je wat er op de pagina staat, en daaronder **Elders in je Graph**.

## Vandaag bijgewerkt

Bovenaan elke lijst staat een subtiele regel met wat je Machine vandaag heeft bijgewerkt, zoals **Vandaag 4 personen bijgewerkt**. Klik of tik erop om te zien wie en wat er is gewijzigd. Als je een naam opent, zie je de pagina met **Recente wijzigingen** geopend. Een klein stipje markeert elke rij en elk bordtegel die vandaag is gewijzigd. Alleen wijzigingen van je Machine zelf tellen mee, vanaf middernacht.

## Filteren en sorteren

Met **Filteren** naast de tabbladen beperk je de lijst. Elke lijst heeft eigen filters. Personen: contactfrequentie, laatste contact, organisatie, eigenaar, tag en **Heeft een open project**. Organisaties: branche, specialisme, grootte, land, laatste contact, eigenaar, tag en **Heeft een open project**. Projecten: eigenaar, bord, fase, tag, organisatie, waarde, verwachte afsluitdatum en **Geen antwoord in 10+ dagen**.

De gekozen filters staan boven de lijst, met **Wissen**. Bij Projecten gebruiken de lijst en het bord hetzelfde filter. Op een telefoon openen de filters in een paneel.

Met het sorteermenu sorteer je de lijst. Personen en Organisaties sorteer je op contactfrequentie, nieuwste of oudste contact en naam. Organisaties kun je ook op grootte sorteren. Projecten sorteer je op laatste activiteit, naam, fase, **Waarde** en **Afsluitdatum**. Met **CSV downloaden** onder het sorteermenu sla je het huidige tabblad op als spreadsheet.

## Velden en tags

Klik onder Velden op een persoon, organisatie of project op een waarde om die te wijzigen. Met **Opslaan** of Enter bewaar je de wijziging. Met **Annuleren** of Escape laat je die ongedaan. Met **Verwijderen** maak je het veld leeg.

Met **Velden beheren** (of **Veld toevoegen** als er nog geen velden zijn) voeg je velden toe voor of verwijder je ze bij alle items van dat type. Met **Nieuw veld** voeg je een veld toe: tekst, getal, datum of een keuze uit een lijst.

Met **+ Tag** voeg je een tag toe, zoals VIP of partner. Met **×** verwijder je die. Tags staan in de lijsten (op een telefoon staan iemands tags op diens pagina) en je vindt ze met **Filteren**.

## Verjaardag

De verjaardag van iemand staat onder Contact, met erbij waar die vandaan komt: het Google-contact, een verjaardag in Google Agenda (de routine Verjaardagen slaat die op voor een contact met wie je veel contact hebt), een Facebook-import, je notities of jijzelf. Met **Bewerken** stel je de verjaardag in of pas je die aan: een maand en dag, en het jaar als je dat weet (dan wordt ook de leeftijd getoond).

Wat je zelf invult, gaat voor op elke andere bron en blijft staan. Met **Verwijderen** haal je de verjaardag weg. Een contact of import voegt die daarna niet opnieuw toe.

Als er nog geen verjaardag is, voeg je die met **Verjaardag toevoegen** toe onder Velden. De routine Verjaardagen gebruikt dezelfde verjaardag als op de pagina. Een verjaardag is persoonlijk: die wordt nooit gedeeld met je team, ook niet bij een gedeeld item.

## Een spreadsheet importeren

Met **CSV importeren…** onder het sorteermenu van Personen, Organisaties of Projecten voeg je een spreadsheet toe die als CSV is opgeslagen.

1. Controleer de kolommen. Je Machine raadt op basis van de kolomkoppen en de inhoud aan welk type bij elke kolom hoort. Je kunt dit aanpassen. Als je model kan worden uitgevoerd, controleert het de kolommen ook en geeft het een korte reden als het ergens niet zeker van is. Het model ziet alleen de kolomkoppen, een paar waarden per kolom en de cellen die de regels niet konden lezen.
2. Controleer de aanpassingen. Met **Nakijken** zie je ze naast elkaar, vóór en na: extra spaties, namen in hoofdletters, telefoonnummers in internationale notatie, typefouten in e-mailadressen (gmial.com), websites als domein, datums en waarden in elk formaat ("€12k" is 12000), meerdere tags in één cel, een anders gespelde fase en dubbele rijen. Vink een type of rij uit om die ongewijzigd te laten.
3. Controleer het voorbeeld. Per rij zie je of die nieuw is, overeenkomt met een item in je Graph of wordt overgeslagen, met de reden erbij. Een persoon wordt herkend aan het e-mailadres (of anders aan naam en organisatie), een organisatie aan de website of naam en een project aan de naam.
4. Met **Importeren** voeg je nieuwe items toe en werk je bestaande items bij. Een lege cel verandert niets.

Met **Ongedaan maken** direct na de import, of met **Laatste import ongedaan maken** onder het sorteermenu, draai je de laatste import terug zolang die items sindsdien niet zijn gewijzigd. Als daardoor een latere correctie zou worden overschreven, wordt in plaats daarvan uitgelegd waarom dat niet kan. Het bestand blijft op je Machine.

## Eigenaar

In een Werk-Fleet heeft elke persoon, organisatie en elk project een eigenaar: **Eigenaar** onder Met jou op de pagina. Jij bent de eigenaar, tenzij je iemand uit je Werk-Fleet kiest. Met **Eigenaar** in Filteren zie je alleen je eigen items. Elke wijziging staat op de tijdlijn.

## Team

Met **Team** naast Mijn zie je wat je teamgenoten delen, met dezelfde tabbladen en hetzelfde sorteermenu. Met **Filteren** beperk je de lijst op wie iets heeft gedeeld, een organisatie (Personen) of status (Projecten). Wat je daar toevoegt, is van jou.

Werk voor klanten wordt gedeeld met de Machines van je teamgenoten, inclusief eigenaar, velden en tags. Wat zij delen, zie je ook op jouw Machine. Bij elke thread staat **Team** of **Alleen jij**. Zie [Team-Graph](team-graph.md).

Met **Team** op de **Tijdlijn** van een item voeg je gedeelde berichten toe aan je eigen berichten. Als meerdere Machines hetzelfde bericht hebben, tellen de tijdlijn en de filters het maar één keer. Wijs de ingekorte lijst met **via** aan of tik erop om te zien wie het bericht heeft gedeeld.
