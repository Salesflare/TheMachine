---
title: Google Search Console
area: connections
summary: Bekijk hoe je sites presteren in Google Search met Google Search Console. De koppeling leest alleen gegevens.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: a7ca5d96adecf19f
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
4. Kies je sites. Als Search Console een heel domein bevat, vallen de afzonderlijke adressen daar ook onder en staan ze niet in de lijst.

In een browser op de computer van de Machine gaat het vanzelf verder zodra je toegang hebt gegeven. Op je telefoon of een andere computer kom je in je browser op een pagina terecht die niet opent. Dat klopt: kopieer het adres van die pagina, ga terug naar het dashboard en klik op **Plakken**. Heb je de Google-pagina gesloten of ben je later teruggekomen? De installatie staat nog open: klik op **Google opnieuw openen**.

Krijg je de melding dat de Search Console API is uitgeschakeld in je Google Cloud-project? Klik daar op **Google Cloud openen**. Log in met het account waarmee je je Google-app hebt gemaakt, klik op **Inschakelen**, wacht een minuut en klik daarna op **Opnieuw proberen**. Als je Google-login later verloopt, vraagt Search Console in **Koppelingen** je om opnieuw in te loggen.

Wil je andere sites volgen? Open Search Console in **Koppelingen**, ga naar **Details** en klik op **Opnieuw koppelen**.

## De koppeling verwijderen

Ga in het dashboard naar **Koppelingen**, open Search Console en ga naar **Details**. Klik daarna op **Ontkoppelen**. De login wordt van je Machine verwijderd. Wat al is opgehaald, blijft staan.
