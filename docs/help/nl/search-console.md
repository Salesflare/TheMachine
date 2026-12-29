---
title: Google Search Console
area: connections
summary: Bekijk hoe je sites presteren in Google Search met Google Search Console. De koppeling leest alleen gegevens.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: b710bafa4e20806c
---
## Wat de koppeling leest

Voor elke site die je volgt: klikken, vertoningen, klikfrequentie en gemiddelde positie per dag. Bij het koppelen haalt de koppeling de afgelopen 30 dagen op en daarna elke nieuwe dag. Google heeft twee of drie dagen nodig om de gegevens van een dag te verwerken, dus de nieuwste cijfers zijn een paar dagen oud.

Elke nieuwe dag wordt ook een overzicht van de afgelopen 28 dagen vernieuwd: hoe die dagen zich verhouden tot de 28 dagen daarvoor, je populairste zoekopdrachten en pagina's, en de zoekopdrachten en pagina's met duidelijk meer of minder klikken. Google laat zeldzame zoekopdrachten weg, dus het totaal van de zoekopdrachten is lager dan het werkelijke totaal.

Vraag in de chat naar deze cijfers of bekijk ze in Search. Ze worden nooit to-do's.

## Wat de koppeling kan doen

Niets in Search Console. De koppeling leest alleen gegevens en wijzigt nooit je sites, sitemaps of gebruikers.

## Welke toegang de koppeling nodig heeft

Toestemming om Search Console-gegevens te bekijken in het Google-account dat je kiest. Dit is een aparte login. Wat dat account hier al doet, zoals mail en agenda gebruiken, blijft hetzelfde.

De koppeling werkt op een Machine op je eigen computer zodra Gmail of Google Calendar daar is gekoppeld met je eigen Google-app. Machines die we hosten bieden deze koppeling nog niet aan.

## De koppeling maken

1. Ga in het dashboard naar **Koppelingen**, **Statistieken**, Google Search Console. Op je eigen computer doet `assistant connect search_console` hetzelfde.
2. Laat **Werk** staan (of kies **Privé**) en klik op **Koppelen**.
3. Kies het Google-account waarmee je Search Console opent, klik op **Google openen** en geef daar toegang.
4. Vink zoveel sites aan als je wilt en klik op **Volgen**. Sites met klikken in de afgelopen 28 dagen zijn al aangevinkt.

Een **Domeineigenschap** omvat een heel domein met alle bijbehorende adressen. Een **URL-prefix** omvat alleen URL's die met dat exacte adres beginnen. Een adres binnen een domein in je lijst staat eronder en is niet aangevinkt: de cijfers van het domein tellen de bezoeken eraan al mee. Vink het ook aan om de cijfers ervan apart te bekijken. Elk heeft eigen cijfers, dus tel ze niet bij elkaar op.

Doe dit in de app van The Machine, op je telefoon of computer. Zodra je toegang hebt gegeven, gaat de installatie vanzelf verder. Dat geldt ook voor een browser op de computer waarop je Machine draait.

Kies in een andere browser **Openen in de app van The Machine**. De installatie gaat daar verder en de pagina die je hebt verlaten wordt vanzelf geopend. Staat de app niet op dit apparaat? Kies dan **Download de app** of **In plaats daarvan een adres plakken**. Geef toegang, kopieer daarna het adres van de pagina die niet opengaat en plak het in het dashboard.

Heb je de pagina van Google gesloten of ben je later teruggekomen? De installatie staat nog open. Kies **Google opnieuw openen**.

Krijg je de melding dat de Search Console API is uitgeschakeld in je Google Cloud-project? Klik daar op **Google Cloud openen**. Log in met het account waarmee je je Google-app hebt gemaakt, klik op **Inschakelen**, wacht een minuut en klik daarna op **Opnieuw proberen**. Als je Google-login later verloopt, vraagt Search Console in **Koppelingen** je om opnieuw in te loggen.

## Je sites wijzigen

Open Search Console bij **Koppelingen**, **Details** en klik naast **Websites** op **Wijzigen**. Je hoeft niet opnieuw in te loggen. Voor een site die je uitvinkt, worden geen nieuwe gegevens meer opgehaald. Wat er al staat, blijft staan. **Opnieuw koppelen** is alleen bedoeld om opnieuw in te loggen.

## De koppeling verwijderen

Ga in het dashboard naar **Koppelingen**, open Search Console en ga naar **Details**. Klik daarna op **Ontkoppelen**. De login wordt van je Machine verwijderd. Wat al is opgehaald, blijft staan.
