---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen, gelezen via je telefoon als gekoppeld apparaat. Berichten worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## Wat er wordt gelezen

Je chats en groepen, via je Machine als gekoppeld apparaat van je telefoon, net als bij Signal Desktop. Signal stuurt een nieuw gekoppeld apparaat geen oudere berichten, dus je Machine leest berichten vanaf het moment dat je hem koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast het tijdstip van berichten die je verstuurt. Eén vinkje betekent dat het bericht is verstuurd, twee betekenen dat het is afgeleverd en twee ingevulde vinkjes betekenen dat het is gelezen. In een groep kunnen deze ontvangstbevestigingen alleen van één lid komen. Signal deelt leesbevestigingen alleen als beide personen die hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden alleen als zodanig weergegeven ("Een foto verstuurd"), nooit met de inhoud erbij. Media die je maar één keer kunt bekijken, wordt helemaal niet bewaard. Bewerkingen en verwijderingen volgen wat er op je telefoon gebeurt. Verdwijnende berichten worden van je Machine verwijderd zodra de timer afloopt.

Stories, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat er kan worden verstuurd

Verstuur een tekstbericht in een bestaande chat. Als je iets in de chat typt, wordt je bericht zonder citaat verstuurd. Een concept voor een to-do citeert het oorspronkelijke bericht alleen als iemand anders sinds dat bericht iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met telkens een korte pauze.

Als een to-do via e-mail is binnengekomen, maar je met die persoon op Signal praat, vermeld dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en schakelt het concept over naar Signal, zodat je het kunt bekijken en versturen. Hij begint nooit een nieuwe chat.

Reacties verschijnen bij het bericht. Beweeg de aanwijzer over het bericht of houd het ingedrukt om vanuit je gekoppelde Signal-account te reageren. Kies dezelfde emoji opnieuw om je reactie te verwijderen, of kies een andere emoji om die te vervangen.

## Koppelen

1. Open in het dashboard **Koppelingen**, kies **Chat** en selecteer Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten** en **Nieuw apparaat koppelen**, en scan de code.

Je hebt hiervoor een tweede scherm nodig: Signal koppelt een apparaat alleen via een QR-code. Of voer `assistant connect signal` uit in een terminal en scan de code die daar verschijnt.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als de verbinding wegvalt

Hiervoor wordt signal-cli gebruikt, een onofficiële Signal-client. Je Machine downloadt een vastgezette versie en controleert de checksum voordat hij die uitvoert. Signal kan die op elk moment niet meer accepteren.

- **Signal heeft deze Machine ontkoppeld**: je hebt hem op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van je Machine niet meer. Werk The Machine bij.

## Verwijderen

Open **Koppelingen**, kies Signal-chats, **Details** en daarna **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder de koppeling ook op je telefoon: open Signal, Instellingen, **Gekoppelde apparaten**, tik op Machine en ontkoppel hem.
