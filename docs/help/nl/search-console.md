---
title: Google Search Console
area: connections
summary: Bekijk hoe je sites presteren in Google Zoeken met Google Search Console. De koppeling leest alleen gegevens.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## Wat wordt ingelezen

Per site die je volgt: klikken, vertoningen, klikfrequentie en gemiddelde positie per dag. Bij het koppelen krijg je de laatste 30 dagen te zien, daarna komt er elke dag een nieuwe dag bij. Google heeft twee of drie dagen nodig om de cijfers voor een dag definitief te maken. De nieuwste cijfers zijn dus een paar dagen oud.

Elke nieuwe dag wordt ook een overzicht van de afgelopen 28 dagen bijgewerkt: hoe die periode zich verhoudt tot de 28 dagen ervoor, je populairste zoekopdrachten en pagina's, en de zoekopdrachten en pagina's met duidelijk meer of minder klikken. Google laat zeldzame zoekopdrachten weg, waardoor het totaal lager uitvalt dan het werkelijke totaal.

Vraag in de chat naar deze cijfers of bekijk ze in Zoeken. Ze maken nooit to-do's aan.

## Wat je ermee kunt

Je kunt niets doen in Search Console. De koppeling leest alleen gegevens en wijzigt nooit je sites, sitemaps of gebruikers.

## Waar de koppeling om vraagt

Toestemming om Search Console-gegevens te bekijken met het Google-account dat je kiest. Dit is een aparte login. Wat dat account hier al doet, zoals e-mail en agenda, blijft ongewijzigd.

De koppeling werkt op een Machine op je eigen computer, zodra Gmail of Google Calendar daar met je eigen Google-app is gekoppeld. Machines die we hosten bieden deze koppeling nog niet aan.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Statistieken** en Google Search Console. Op je eigen computer doet `assistant connect search_console` hetzelfde.
2. Laat **Werk** staan (of kies **Privé**) en druk op **Koppelen**.
3. Kies het Google-account waarmee je Search Console opent en geef toegang op de pagina van Google.
4. Kies je sites. Als Search Console een heel domein bevat, vallen de afzonderlijke adressen daaronder en worden ze niet weergegeven.

Als je de melding krijgt dat de Search Console API is uitgeschakeld in je Google Cloud-project, druk je daar op **Google Cloud openen**. Log in met het account waarmee je Google-app is gemaakt, druk op **Inschakelen**, wacht een minuut en druk daarna op **Opnieuw proberen**. Als Google de login later beëindigt, vraagt Search Console in **Koppelingen** je opnieuw in te loggen.

Als je andere sites wilt volgen, open je Search Console in **Koppelingen**, ga je naar **Details** en druk je op **Opnieuw koppelen**.

## De koppeling verwijderen

Ga in het dashboard naar **Koppelingen**, open Search Console, ga naar **Details** en druk op **Ontkoppelen**. De login wordt van je Machine verwijderd. De gegevens die al zijn ingelezen, blijven staan.
