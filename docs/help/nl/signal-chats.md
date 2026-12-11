---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen, gelezen via een gekoppeld apparaat van je telefoon. Berichten worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 6906f86b0c6fbbfd
---
## Wat The Machine leest

Je chats en groepen, via een gekoppeld apparaat van je telefoon, zoals Signal Desktop. Signal stuurt geen oudere berichten naar een nieuw gekoppeld apparaat, dus The Machine leest berichten vanaf het moment dat je het apparaat koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast het tijdstip van berichten die je verstuurt. Eén vinkje betekent verstuurd, twee vinkjes betekenen afgeleverd en twee ingevulde vinkjes betekenen gelezen. In een groep kunnen deze ontvangstbevestigingen alleen van één groepslid komen. Signal deelt leesbevestigingen alleen als beide personen die hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Een foto verstuurd"), nooit met hun inhoud. Media die je maar één keer kunt bekijken, wordt helemaal niet bewaard. Bewerkingen en verwijderingen volgen wat er op je telefoon gebeurt. Verdwijnende berichten worden van je Machine verwijderd zodra de timer afloopt.

Verhalen, reacties, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat The Machine kan versturen

Verstuur een tekst in een bestaande chat. Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders daarna iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met een korte pauze ertussen.

Als een to-do via e-mail binnenkwam, maar je met die persoon op Signal praat, zeg dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en schakelt het concept over naar Signal, zodat je het kunt controleren en versturen. Hij begint nooit een nieuwe chat.

## Signal koppelen

1. Open **Koppelingen** in het dashboard, kies **Chat** en selecteer Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten**, **Nieuw apparaat koppelen** en scan de code.

Je hebt een tweede scherm nodig om de code te scannen: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` in een terminal uitvoeren en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als Signal niet meer werkt

The Machine gebruikt signal-cli, een niet-officiële Signal-client. Je Machine downloadt een vastgezette versie en controleert de checksum voordat hij die uitvoert. Signal kan op elk moment stoppen met het accepteren ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd of Signal heeft de koppeling beëindigd. Druk op **Opnieuw koppelen** in **Koppelingen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Signal verwijderen

Open **Koppelingen**, selecteer Signal-chats en kies **Details** en vervolgens **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder het apparaat daarna ook op je telefoon: open Signal, Instellingen, **Gekoppelde apparaten**, tik op The Machine en ontkoppel het.
