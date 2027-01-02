---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen, gelezen als gekoppeld apparaat van je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 3c3e5e29b3450924
---
## Wat The Machine leest

Je chats en groepen, als gekoppeld apparaat van je telefoon, net als Signal Desktop. Signal geeft een nieuw gekoppeld apparaat geen oudere berichten, dus The Machine leest berichten vanaf het moment dat je hem koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast het tijdstip van berichten die je verstuurt. Eén vinkje betekent verstuurd, twee betekenen afgeleverd en twee ingekleurde vinkjes betekenen gelezen. In een groep kunnen deze ontvangstbevestigingen alleen van één lid komen. Signal deelt leesbevestigingen alleen als jullie die allebei hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto verstuurd"), nooit met hun inhoud. Media die je maar één keer kunt bekijken, bevat helemaal geen inhoud. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Verdwijnende berichten worden van je Machine verwijderd zodra de timer is afgelopen.

Een chat krijgt de naam van de persoon of groep. Als Signal de naam later ontdekt, krijgen oudere berichten die naam ook.

Iemand die in een groep wordt vermeld, wordt weergegeven als "@" met diens naam, of met het nummer als de chat geen naam voor die persoon heeft.

Stories, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat The Machine kan versturen

Verstuur een tekstbericht in een bestaande chat. Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met een korte pauze ertussen.

Als een to-do via e-mail is binnengekomen, maar je met die persoon chat via Signal, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar Signal, zodat je het kunt bekijken en versturen. Er wordt nooit een nieuwe chat gestart.

Reacties worden bij het bericht weergegeven. Beweeg de muisaanwijzer erover of houd het bericht ingedrukt om vanuit je gekoppelde Signal-account te reageren. Kies daar **Reactie verwijderen** om je reactie ongedaan te maken, of kies een andere reactie om deze te vervangen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten**, **Nieuw apparaat koppelen** en scan de code.

Je hebt een tweede scherm nodig om de code te scannen: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als het niet meer werkt

The Machine gebruikt signal-cli, een niet-officiële Signal-client. Je Machine downloadt een vastgezette versie en controleert de checksum voordat hij die uitvoert. Signal kan op elk moment stoppen met de ondersteuning ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt hem op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Ga naar **Koppelingen**, open Signal-chats, kies **Details** en daarna **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder hem daarna ook op je telefoon: open Signal, Instellingen, **Gekoppelde apparaten**, tik op The Machine en ontkoppel hem.
