---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen worden gelezen via een gekoppeld apparaat op je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## Wat wordt gelezen

Je chats en groepen, als gekoppeld apparaat van je telefoon, net als Signal Desktop. Signal stuurt geen oudere berichten naar een nieuw gekoppeld apparaat, dus het leest berichten vanaf het moment dat je het koppelt. Een nieuw bericht verschijnt binnen ongeveer 15 seconden op je Machine.

Foto's, spraakberichten en bestanden worden alleen aangeduid met wat ze zijn ("Heeft een foto verstuurd"), nooit met hun inhoud. Media die je maar één keer kunt bekijken, bevat helemaal geen inhoud. Bewerkingen en verwijderingen komen overeen met wat er op je telefoon is gebeurd, en verdwijnende berichten verdwijnen van je Machine zodra de timer afloopt.

Verhalen, reacties, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat het kan versturen

Een tekstbericht naar een bestaande chat, maar pas nadat je het hebt goedgekeurd in de to-do. Een antwoord bevat een citaat van het bericht waarop je reageert als dat handig is. Berichten worden één voor één verstuurd, met een pauze ertussen.

Als een to-do via e-mail is binnengekomen, maar je met die persoon praat via Signal, zeg dat dan in de chat van de to-do. The Machine zoekt de bestaande chat met die persoon en zet het concept om naar Signal, zodat je het kunt bekijken en versturen. Er wordt nooit een nieuwe chat gestart.

## Koppelen

1. Open in het dashboard **Koppelingen**, ga naar **Chat** en kies Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten** en **Nieuw apparaat koppelen**, en scan de code.

Scannen kan alleen met een tweede scherm: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als het niet meer werkt

The Machine gebruikt signal-cli, een onofficiële Signal-client. Je Machine downloadt een vastgezette release en controleert de checksum voordat hij die uitvoert. Signal kan op elk moment stoppen met ondersteuning ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Ga naar **Koppelingen**, open Signal-chats, kies **Details** en daarna **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder de koppeling daarna ook op je telefoon: open Signal, ga naar Instellingen en **Gekoppelde apparaten**, tik op The Machine en verbreek de koppeling.
