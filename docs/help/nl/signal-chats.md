---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen, gelezen via een gekoppeld apparaat van je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 11a6e47b7b35e32c
---
## Wat The Machine leest

Je chats en groepen, via een gekoppeld apparaat van je telefoon, net als in Signal Desktop. Signal stuurt geen oudere berichten naar een nieuw gekoppeld apparaat. The Machine leest dus alleen berichten vanaf het moment dat je het apparaat koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast het tijdstip van berichten die je verstuurt. Eén vinkje betekent dat het bericht is verstuurd, twee dat het is afgeleverd en twee ingevulde vinkjes dat het is gelezen. In een groep kunnen deze ontvangstbevestigingen alleen van één lid komen. Signal deelt leesbevestigingen alleen als jullie die allebei hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto verstuurd"), nooit met hun inhoud. Media die je maar één keer kunt bekijken, wordt helemaal niet bewaard. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Berichten die verdwijnen, worden van je Machine verwijderd zodra hun timer afloopt.

Iemand die in een groep wordt genoemd, wordt weergegeven als "@" en diens naam, of als diens nummer als er geen naam voor die persoon in de chat staat.

Verhalen, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat The Machine kan versturen

Verstuur een tekstbericht in een bestaande chat. Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept voor een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met een korte pauze ertussen.

Als een to-do via e-mail binnenkwam, maar je met die persoon op Signal praat, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en zet het concept om naar Signal, zodat je het kunt controleren en versturen. The Machine begint nooit een nieuwe chat.

Reacties verschijnen bij het bericht. Beweeg de aanwijzer erover of houd het ingedrukt om vanuit je gekoppelde Signal-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere om de reactie te vervangen.

## Koppelen

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies Signal-chats.
2. Open Signal op je telefoon, ga naar Instellingen, tik op **Gekoppelde apparaten**, kies **Nieuw apparaat koppelen** en scan de code.

Je hebt een tweede scherm nodig om de code te scannen: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar verschijnt.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als de verbinding wegvalt

The Machine gebruikt signal-cli, een niet-officiële Signal-client. Je Machine downloadt een vastgezette release en controleert de checksum voordat hij die uitvoert. Signal kan het gebruik ervan op elk moment blokkeren.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd, of Signal heeft de verbinding beëindigd. Tik op **Opnieuw koppelen** in **Koppelingen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van je Machine niet meer. Werk The Machine bij.

## Verwijderen

Ga naar **Koppelingen**, open Signal-chats en tik op **Details** en daarna op **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder de koppeling daarna ook op je telefoon: open Signal, ga naar Instellingen, tik op **Gekoppelde apparaten**, tik op The Machine en ontkoppel hem.
