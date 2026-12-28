---
title: Machine-status
area: connections
summary: Het eigen logboek van je Machine, zodat hij problemen zelf opmerkt. Je Machine leest het alleen.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: fedb39372df30011
---
## Wat hij leest

Het eigen logboek van je Machine: mislukte runs, geweigerde overdrachten, Telegram-berichten die niet zijn verstuurd en fouten van The Machine zelf. Een to-do laat je weten wanneer er iets moet worden opgelost.

Er kan een to-do verschijnen wanneer lokale gegevens bevestigen dat je bericht in de privéchat met de Telegram-bot onbeantwoord is gebleven. The Machine is misschien gestopt voordat hij een antwoord verstuurde, of Telegram heeft het niet afgeleverd. De to-do vermeldt de datum en tijd waarop je het bericht schreef. Open die chat en antwoord op je oorspronkelijke bericht. De tekst van je verzoek wordt niet meegenomen in de controle.

Zolang een antwoord opnieuw kan worden verstuurd of het onzeker is of het is afgeleverd, blijft de melding in Machine-status staan. Als later wordt bevestigd dat het antwoord is afgeleverd, wordt de to-do vanzelf gesloten.

Op je eigen computer kan Machine-status ook **Rond de installatie van de laatste update af** tonen: voor een deel van een update is 's nachts een korte herstart nodig, maar dat is een paar nachten niet gelukt. Vraag ernaar in de chat en The Machine maakt het af. De to-do wordt vanzelf gesloten zodra dat onderdeel is geïnstalleerd.

Als de nachtelijke update mislukt of je Machine al meer dan een week niet is bijgewerkt (de computer staat elke nacht uit of in slaapstand, er wordt elke nacht iets uitgevoerd, of de update is uitgeschakeld), krijg je één to-do met de reden: **De update heeft aandacht nodig**. Die wordt vanzelf gesloten zodra de update is geïnstalleerd.

Voor de meeste mislukte updates hoef je niets te doen: de volgende nacht wordt het opnieuw geprobeerd. Als je iets kunt doen, zoals Node.js bijwerken of de computer opnieuw opstarten, staat dat in de to-do. Je kunt er ook naar vragen in de chat. The Machine zoekt het dan uit.

## Fixes die een update opzij heeft gezet

Als The Machine een update uitvoert en een van zijn eigen fixes niet meer bij de nieuwe versie past, zet de update die fix opzij en gaat verder. Zo blijft je Machine nooit op een oude versie staan. De to-do **Doe een fix opnieuw die de update opzij zette** vermeldt om welke fix het gaat.

Met **Opnieuw doen** maakt je Machine de fix opnieuw voor de nieuwe versie, zoals bij elke eigen fix: je ziet de wijziging en tikt op **Fix mergen**. Zodra de fix is samengevoegd, wordt de oude versie verwijderd. Je kunt de to-do ook sluiten.

## Je eigen bestanden die een update heeft bewaard

Als een nieuwe versie een bestand bevat met dezelfde naam als een bestand dat je zelf hebt toegevoegd, geeft de update jouw bestand een andere naam in plaats van het te overschrijven, en gaat verder. Een to-do vermeldt hoeveel bestanden zijn bewaard en geeft van elk de oude en nieuwe naam. Sluit de to-do nadat je ze hebt gecontroleerd.

## Wat het kan doen

Het controleert lokale gegevens. Het verstuurt geen berichten opnieuw.

## Koppelen

- Op een gehoste Machine staat het op je installatiepagina, onder **Meer bronnen**, als Machine-status. Eén per Machine.
- Op je eigen computer: **Koppelingen**, **Andere**, Machine-status. Of voer `assistant connect gateway` uit.

## Verwijderen

- In het dashboard: **Koppelingen**, open de koppeling en kies **Details**, daarna **Ontkoppelen**.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast kiezen op je installatiepagina.

Je hoeft het nergens anders te verwijderen.
