---
title: iMessage
area: connections
summary: Je iMessage- en sms-chats uit Berichten op je Mac. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 052aa10ada899f8e
---
## Wat er wordt gelezen

Je chats en groepen in Berichten op je Mac, zowel iMessage als sms. Berichten bewaart ze op de Mac, dus de Mac leest ze daar alleen. De app begint met de week voordat je de Mac koppelt en leest daarna nieuwe berichten zodra ze binnenkomen.

Elke conversatie wordt met naam weergegeven: de eigen naam van een groep of de namen van de leden, de naam van iemand uit Contacten, of anders het nummer of adres. Groepen en privéchats zijn als zodanig gelabeld.

In de [Inbox](inbox.md) laten vinkjes naast de tijd zien wanneer een bericht dat je hebt verstuurd is afgeleverd en gelezen.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto verstuurd"), nooit met de inhoud. Bestanden verlaten je Mac niet. Tapbacks worden weergegeven bij het bericht waarop ze staan. Eenmalige codes komen nooit binnen. Berichten worden nooit als gelezen gemarkeerd.

## Wat er kan worden verstuurd

Je kunt een tekst versturen in een bestaande conversatie via Berichten op je Mac. Elk bericht wacht op je goedkeuring, met dezelfde annuleerperiode als bij je andere chats. Er wordt nooit een nieuwe conversatie gestart en er kunnen geen Tapbacks worden verstuurd.

De eerste keer vraagt macOS of The Machine Berichten mag bedienen. Selecteer **OK**.

iMessage is Persoonlijk totdat je het op de kaart omzet naar Werk. Een chat over werk blijft Werk zodra je Machine heeft bepaald waar de chat over gaat.

## Koppelen

Open in **Koppelingen** **Chat** en selecteer daarna **iMessage (Mac)**.

### De desktop-app

Voor een gehoste Machine, of een Machine die op Linux of Windows draait.

1. Installeer [de desktop-app van The Machine](desktop-app.md) op je Mac en log in bij je Machine.
2. Open **Instellingen** en schakel **iMessage** in.
3. Geef de app Volledige schijftoegang, zoals aangegeven.

De app leest elke 30 seconden nieuwe berichten zolang je Mac aanstaat. De desktop-app uit de Mac App Store kan Berichten niet lezen. Gebruik de app van de website.

### Een Machine op deze Mac

Als je Machine zelf op je Mac draait, staat daar bij **iMessage (Mac)** **Deze Mac**. Geef het programma waarmee je Machine draait Volledige schijftoegang en selecteer daarna **Instellen**. Of voer `assistant connect imessage` uit in een terminal.

## Volledige schijftoegang

macOS beveiligt Berichten met Volledige schijftoegang. Open Systeeminstellingen, **Privacy en beveiliging**, **Volledige schijftoegang** en schakel The Machine in (of het programma waarmee je Machine draait). Ga daarna terug naar de app of selecteer opnieuw **Instellen**.

## Vervangt je eigen koppeling

Als je zelf een iMessage-koppeling hebt gemaakt, neemt deze koppeling het over. Wat je eigen koppeling heeft opgehaald, blijft behouden en er komt niets dubbel binnen: deze koppeling begint bij het nieuwste bericht.

## Je Mac is niet verbonden

Als je Mac in de sluimerstand staat, uitstaat of als de app is gesloten, staat er **Je Mac is niet verbonden** op de kaart. Er gaat niets verloren: zodra je Mac weer beschikbaar is, leest de app de berichten die ondertussen zijn binnengekomen. Een antwoord dat je goedkeurt terwijl je Mac niet beschikbaar is, wordt niet verstuurd. Verstuur het opnieuw zodra je Mac weer beschikbaar is.

## Verwijderen

Ga naar **Koppelingen**, open iMessage en selecteer **Details** en daarna **Ontkoppelen**. Schakel vervolgens **iMessage** uit in **Instellingen** van de desktop-app.
