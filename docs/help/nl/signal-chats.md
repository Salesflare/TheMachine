---
title: Signal-chats
area: connections
summary: Je Signal-chats en groepen, gelezen via een gekoppeld apparaat van je telefoon. Berichten worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: eaba119bc76f2a75
---
## Wat er wordt gelezen

Je chats en groepen, via een gekoppeld apparaat van je telefoon, net als in Signal Desktop. Signal stuurt geen oudere berichten naar een nieuw gekoppeld apparaat, dus je Machine leest berichten vanaf het moment dat je hem koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast de tijd bij berichten die je verstuurt. Eén vinkje betekent dat het bericht is verstuurd, twee betekenen dat het is afgeleverd en twee ingevulde vinkjes betekenen dat het is gelezen. In een groep kunnen deze ontvangstbevestigingen afkomstig zijn van maar één lid. Signal deelt leesbevestigingen alleen als beide personen die hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto gestuurd"), nooit met hun inhoud. Media die je maar één keer kunt bekijken, wordt helemaal niet bewaard. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Verdwijnende berichten verdwijnen van je Machine zodra de timer afloopt.

Iemand die in een groep wordt genoemd, wordt weergegeven als "@" met diens naam, of met diens nummer als diegene in de chat geen naam heeft.

Stories, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat er kan worden verstuurd

Stuur een tekstbericht in een bestaande chat. Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept voor een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met een korte pauze ertussen.

Als een to-do via e-mail binnenkwam, maar je met die persoon via Signal praat, zeg dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en schakelt het concept over naar Signal, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

Reacties worden bij het bericht weergegeven. Beweeg de aanwijzer eroverheen of houd het ingedrukt om met je gekoppelde Signal-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om hem te vervangen.

## Koppelen

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies Signal-chats.
2. Open op je telefoon in Signal **Gekoppelde apparaten**, **Nieuw apparaat koppelen** en scan de code.

Hiervoor heb je een tweede scherm nodig: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat op zichzelf. Ze verlaten je Machine nooit.

## Als de verbinding wordt verbroken

The Machine gebruikt signal-cli, een onofficiële Signal-client. Je Machine downloadt een vastgezette release en controleert de checksum voordat hij die uitvoert. Signal kan die op elk moment niet meer accepteren.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd of Signal heeft de verbinding beëindigd. Tik in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Open **Koppelingen**, kies Signal-chats en tik op **Details** en daarna op **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder de koppeling ook op je telefoon: open Signal, ga naar **Instellingen** en **Gekoppelde apparaten**, tik op The Machine en ontkoppel hem.
