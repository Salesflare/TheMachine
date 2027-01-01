---
title: Google Search Console
area: connections
summary: Bekijk hoe je sites presteren in Google Search met Google Search Console. De koppeling leest alleen gegevens.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: bb720ee1c56fd8ce
---
## Wat de koppeling leest

Voor elke site die je volgt: klikken, vertoningen, klikfrequentie en gemiddelde positie per dag. Bij het koppelen haalt de koppeling de afgelopen 30 dagen op en daarna elke nieuwe dag. Google heeft twee of drie dagen nodig om de gegevens van een dag te verwerken, dus de nieuwste cijfers zijn een paar dagen oud.

Elke nieuwe dag wordt ook een overzicht van de afgelopen 28 dagen vernieuwd: hoe die dagen zich verhouden tot de 28 dagen daarvoor, je populairste zoekopdrachten en pagina's, en de zoekopdrachten en pagina's met duidelijk meer of minder klikken. Google laat zeldzame zoekopdrachten weg, dus het totaal van de zoekopdrachten is lager dan het werkelijke totaal.

Vraag in de chat naar deze cijfers of bekijk ze in Search. Ze worden nooit to-do's.

## Wat de koppeling kan doen

Niets in Search Console. De koppeling leest alleen gegevens en wijzigt nooit je sites, sitemaps of gebruikers.

## Welke toegang de koppeling nodig heeft

Toestemming om Search Console-gegevens te bekijken in het Google-account dat je kiest. Dit is een aparte login. Wat dat account hier al doet, zoals mail en agenda gebruiken, blijft hetzelfde.

Dat is **Inloggen met Google**. Dit werkt op Machines die we hosten en op je eigen computer zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer). Daarna keer je vanzelf terug. Op een computer die niet is gekoppeld, gebruik je je eigen Google-app.

## De koppeling maken

1. Ga in het dashboard naar **Koppelingen**, **Statistieken** en Google Search Console.
2. Klik op **Inloggen met Google**, kies het Google-account waarmee je Search Console opent en geef toegang.
3. Vink de sites aan die je wilt volgen, zoveel als je wilt, en klik op **Volgen**. Sites waarop je de afgelopen 28 dagen hebt geklikt, zijn al aangevinkt. Als er maar één site is, wordt die meteen gevolgd.

Een **Domeineigenschap** omvat een heel domein met alle bijbehorende adressen. Een **URL-prefix** omvat alleen URL's die met dat exacte adres beginnen. Een adres binnen een domein in je lijst staat eronder en is niet aangevinkt: de cijfers van het domein tellen de bezoeken eraan al mee. Vink het ook aan om de cijfers ervan apart te bekijken. Elk heeft eigen cijfers, dus tel ze niet bij elkaar op.

De lijst met sites verschijnt vanzelf zodra je bent ingelogd. Heb je die gesloten? In Search Console onder **Koppelingen** vind je **Sites kiezen**. Er worden pas gegevens opgehaald nadat je sites hebt gekozen.

Heb je eerder gekoppeld via je eigen Google-app? Dat blijft werken. Met **Opnieuw koppelen** stap je over op **Inloggen met Google**. Je sites en cijfers blijven hetzelfde als je hetzelfde Google-account kiest.

## Met je eigen Google-app

Alleen op een computer die niet aan een account is gekoppeld. `assistant connect search_console` werkt hiervoor ook. Laat **Werk** staan (of kies **Privé**), klik op **Koppelen**, kies het Google-account, klik op **Google openen** en geef daar toegang.

Voer deze stappen uit in de app van The Machine, op je telefoon of computer. Zodra je toegang hebt toegestaan, gaat de installatie vanzelf verder. Dat geldt ook voor een browser op de computer van The Machine zelf.

Klik in een andere browser op **Openen in de app van The Machine**. De installatie gaat daar verder en de pagina die je hebt verlaten opent vanzelf weer. Heb je de app niet, rond de stappen dan in de browser af: geef toegang, kopieer daarna het adres van de pagina die niet opent en plak het in het dashboard. Opent de app niet, dan toont de pagina deze stappen vanzelf.

Heb je de pagina van Google gesloten of ben je later teruggekomen? De installatie staat nog open. Kies **Google opnieuw openen**.

Krijg je de melding dat de Search Console API is uitgeschakeld in je Google Cloud-project? Klik daar op **Google Cloud openen**. Log in met het account waarmee je je Google-app hebt gemaakt, klik op **Inschakelen**, wacht een minuut en klik daarna op **Opnieuw proberen**. Als je Google-login later verloopt, vraagt Search Console in **Koppelingen** je om opnieuw in te loggen.

Is je site nieuw in Search Console? Het kan een paar dagen duren voordat Google cijfers heeft. Op de kaart staat dat, en de cijfers verschijnen vanzelf.

## Je sites wijzigen

Open Search Console bij **Koppelingen**, **Details** en klik naast **Websites** op **Wijzigen**. Je hoeft niet opnieuw in te loggen. Voor een site die je uitvinkt, worden geen nieuwe gegevens meer opgehaald. Wat er al staat, blijft staan. **Opnieuw koppelen** is alleen bedoeld om opnieuw in te loggen.

## De koppeling verwijderen

Ga in het dashboard naar **Koppelingen**, open Search Console en ga naar **Details**. Klik daarna op **Ontkoppelen**. De login wordt van je Machine verwijderd. Wat al is opgehaald, blijft staan.
