---
title: Gezondheid van je Machine
area: connections
summary: Het eigen logboek van je Machine, zodat hij problemen zelf opmerkt. Hij kan alleen lezen.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: b4accfe20895b234
---
## Wat het leest

Het eigen logboek van je Machine: mislukte runs, geweigerde overdrachten, Telegram-berichten die niet zijn verstuurd en fouten van The Machine zelf. Een to-do laat je weten wanneer er iets moet worden opgelost.

Er kan een to-do verschijnen wanneer lokale gegevens bevestigen dat je bericht in de privéchat met de Telegram-bot onbeantwoord is gebleven. The Machine is misschien gestopt voordat hij antwoordde, of Telegram heeft het bericht mogelijk niet afgeleverd. De to-do vermeldt de datum en tijd waarop je het bericht schreef. Open die chat en reageer op je oorspronkelijke bericht. De tekst van je verzoek wordt niet meegenomen in de controle.

Zolang een antwoord opnieuw kan worden geprobeerd of het niet zeker is of het is afgeleverd, blijft de melding in Gezondheid van je Machine staan. Als later wordt bevestigd dat een antwoord is afgeleverd, wordt de to-do automatisch gesloten.

Op je eigen computer kan Gezondheid van je Machine ook de to-do **Rond de installatie van de laatste update af** tonen: een onderdeel van een update heeft 's nachts een korte herstart nodig, maar dat is een paar nachten niet gelukt. Vraag ernaar in de chat van je Machine en The Machine rondt het af. De to-do wordt automatisch gesloten zodra dat onderdeel is geïnstalleerd.

Als de nachtelijke update mislukt, of als je Machine al meer dan een week niet is bijgewerkt (de computer staat elke nacht uit of in de slaapstand, er draait elke nacht iets of de update is uitgeschakeld), krijg je één to-do: **De update heeft aandacht nodig**, met de reden. Je versie blijft werken. Vraag ernaar in de chat van je Machine en The Machine zoekt het uit. De to-do wordt automatisch gesloten zodra de update is geïnstalleerd.

## Fixes die een update opzijzette

Als een fix van The Machine niet meer past bij een nieuwe versie, zet de update die fix opzij en gaat hij verder. Zo blijft je Machine altijd op de nieuwste versie. Een to-do, **Doe een fix opnieuw die de update opzij zette**, vermeldt om welke fix het gaat.

Met **Opnieuw doen** maakt je Machine de fix opnieuw voor de nieuwe versie, net als bij elke fix van hemzelf: je ziet de wijziging en tikt op **Fix samenvoegen**. Zodra de fix is samengevoegd, wordt de oude kopie verwijderd. Je kunt ook de to-do sluiten.

## Je eigen bestanden die een update heeft bewaard

Als een nieuwe versie een bestand bevat met dezelfde naam als een bestand dat je zelf hebt toegevoegd, geeft de update jouw bestand een andere naam in plaats van het te overschrijven. Daarna gaat de update verder. Een to-do vermeldt hoeveel bestanden zijn bewaard en toont van elk bestand de oude en nieuwe naam. Sluit de to-do nadat je ze hebt gecontroleerd.

## Wat het kan doen

De functie controleert lokale gegevens. Berichten worden niet opnieuw verstuurd.

## Koppelen

- Op een gehoste Machine vind je de functie op je installatiepagina, onder **Meer bronnen**, als Gezondheid van je Machine. Eén per Machine.
- Op je eigen computer: **Koppelingen**, **Andere**, Gezondheid van je Machine. Je kunt ook `assistant connect gateway` uitvoeren.

## Verwijderen

- In het dashboard: **Koppelingen**, open de functie en kies **Details** en daarna **Ontkoppelen**.
- Op een gehoste Machine kun je de functie ook verwijderen met **Verwijderen** ernaast op je installatiepagina.

Je hoeft de functie nergens anders te verwijderen.
