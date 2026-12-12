---
title: Gezondheid van je Machine
area: connections
summary: Het eigen logboek van je Machine, zodat hij problemen zelf opmerkt. Hij leest alleen.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: c75c98082e880fb9
---
## Wat hij leest

Het eigen logboek van je Machine: mislukte runs, geweigerde overdrachten, Telegram-berichten die niet zijn verzonden en fouten van The Machine zelf. Een to-do laat je weten wanneer er iets moet worden opgelost.

Er kan een to-do verschijnen wanneer lokale gegevens bevestigen dat je bericht in de privéchat met de Telegram-bot onbeantwoord is gebleven. The Machine is misschien gestopt voordat hij een antwoord stuurde, of Telegram heeft het bericht mogelijk niet bezorgd. De to-do vermeldt de datum en tijd waarop je het bericht schreef. Open die chat en antwoord op je oorspronkelijke bericht. De tekst van je verzoek komt niet in de controle terecht.

Zolang een antwoord nog opnieuw kan worden geprobeerd of de bezorging ervan onzeker is, blijft de melding in Gezondheid van je Machine staan. Als later wordt bevestigd dat een antwoord is bezorgd, wordt de to-do vanzelf gesloten.

Op je eigen computer kan Gezondheid van je Machine ook de to-do **Rond de installatie van de laatste update af** tonen: voor een deel van een update is 's nachts een korte herstart nodig, maar dat is een paar nachten niet gelukt. Vraag ernaar in de chat en The Machine rondt het af. De to-do wordt vanzelf gesloten zodra dat onderdeel is geïnstalleerd.

## Fixes die door een update opzij zijn gezet

Wanneer The Machine wordt bijgewerkt en een van zijn eigen fixes niet meer past bij de nieuwe versie, zet de update die fix opzij en gaat verder. Zo blijft je Machine altijd up-to-date. Een to-do, **Doe een fix opnieuw die de update opzij zette**, vermeldt om welke fix het gaat.

Met **Opnieuw doen** maakt je Machine de fix opnieuw voor de nieuwe versie, net als bij elke eigen fix: je ziet de wijziging en tikt op **Fix samenvoegen**. Zodra de fix is samengevoegd, wordt de oude versie verwijderd. Je kunt ook de to-do sluiten.

## Je eigen bestanden die een update heeft bewaard

Als een nieuwe versie een bestand toevoegt met dezelfde naam als een bestand dat je zelf hebt toegevoegd, geeft de update jouw bestand een andere naam in plaats van het te overschrijven, en gaat verder. Een to-do vermeldt hoeveel bestanden zijn bewaard en geeft van elk de oude en nieuwe naam. Sluit de to-do nadat je ze hebt gecontroleerd.

## Wat hij kan doen

Hij controleert lokale gegevens. Hij verstuurt geen berichten opnieuw.

## Koppelen

- Op een gehoste Machine staat hij op je installatiepagina, onder **Meer bronnen**, als Gezondheid van je Machine. Eén per Machine.
- Op je eigen computer: **Koppelingen**, **Andere**, Gezondheid van je Machine. Of voer `assistant connect gateway` uit.

## Verwijderen

- In het dashboard: **Koppelingen**, open de koppeling en kies **Details** en daarna **Ontkoppelen**.
- Op een gehoste Machine kun je ook op **Verwijderen** naast de koppeling tikken op je installatiepagina.

Je hoeft verder nergens iets te verwijderen.
