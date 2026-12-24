---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen worden gelezen via een gekoppeld apparaat op je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## Wat wordt gelezen

Je chats en groepen, via een gekoppeld apparaat op je telefoon, zoals Signal Desktop. Signal geeft een nieuw gekoppeld apparaat geen oudere berichten, dus het leest berichten vanaf het moment dat je het koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast het tijdstip bij berichten die je verstuurt. Eén vinkje betekent verzonden, twee betekenen afgeleverd en twee ingevulde vinkjes betekenen gelezen. In een groep kunnen deze leesbevestigingen alleen van één lid komen. Signal deelt leesbevestigingen alleen als beide mensen die hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto verstuurd"), nooit met de inhoud erbij. Media die je maar één keer kunt bekijken, bewaart helemaal geen inhoud. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Berichten die verdwijnen, worden van je Machine verwijderd zodra hun timer afloopt.

Iemand die in een groep wordt genoemd, wordt weergegeven als "@" en diens naam, of als diens nummer als die persoon in de chat geen naam heeft.

Stories, oproepen en Notitie aan mezelf worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat je kunt versturen

Stuur een tekstbericht in een bestaande chat. Als je iets in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept voor een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met een korte pauze ertussen.

Als een to-do via e-mail binnenkomt, maar je met die persoon via Signal praat, vermeld dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en zet het concept om naar Signal, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

Reacties worden bij het bericht weergegeven. Beweeg de muisaanwijzer erover of houd het ingedrukt om vanuit je gekoppelde Signal-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten**, **Nieuw apparaat koppelen** en scan de code.

Je hebt voor het scannen een tweede scherm nodig: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als de verbinding wegvalt

Deze functie gebruikt signal-cli, een onofficiële Signal-client. Je Machine downloadt een vastgezette release en controleert de checksum voordat hij die uitvoert. Signal kan op elk moment stoppen met het accepteren ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Ga naar **Koppelingen**, open Signal-chats en kies **Details** en daarna **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder de koppeling daarna ook op je telefoon: open Signal, Instellingen, **Gekoppelde apparaten**, tik op The Machine en ontkoppel hem.
