---
title: iMessage
area: connections
summary: Je iMessage- en sms-chats uit Berichten op je Mac. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## Wat The Machine leest

Je chats en groepen in Berichten op je Mac, zowel iMessage als sms. Berichten bewaart ze op de Mac. The Machine leest ze daar alleen uit. Hij begint met de week voordat je de Mac koppelt en leest daarna nieuwe berichten zodra ze binnenkomen.

Bij elk gesprek staat een naam: de eigen naam van een groep of die van de leden, de naam van iemand uit je Contacten, of anders het telefoonnummer of adres. Groepschats en privéchats worden als zodanig aangeduid.

In de [Inbox](inbox.md) laten vinkjes naast het tijdstip zien wanneer een bericht dat je hebt verstuurd is afgeleverd en gelezen.

Foto’s, spraakberichten en bestanden worden alleen aangeduid met wat ze zijn ("Foto verstuurd"), nooit met de inhoud. Er verlaat geen bestand je Mac. Tapbacks verschijnen bij het bericht waarop ze staan. Eenmalige codes worden niet binnengehaald. Niets wordt als gelezen gemarkeerd.

## Wat je kunt versturen

Verstuur een tekst in een bestaand gesprek via Berichten op je Mac. Elk bericht wacht op jouw goedkeuring en heeft dezelfde annuleerperiode als je andere chats. The Machine begint nooit een nieuw gesprek en kan geen tapbacks versturen.

De eerste keer vraagt macOS of The Machine Berichten mag bedienen. Selecteer **OK**.

iMessage staat op Persoonlijk totdat je dit op de kaart omzet naar Werk. Een chat over werk telt nog steeds als Werk zodra je Machine heeft vastgesteld waar de chat over gaat.

## Koppelen

Selecteer **Koppelingen** > **+ Toevoegen** > **iMessage (Mac)**.

### De desktop-app

Voor een gehoste Machine of een Machine die op Linux of Windows draait.

1. Installeer de [desktop-app van The Machine](desktop-app.md) op je Mac en log in op je Machine.
2. Open **Instellingen** en schakel **iMessage** in.
3. Geef de app volledige schijftoegang, zoals aangegeven.

De app leest elke 30 seconden nieuwe berichten zolang je Mac aanstaat. De desktop-app uit de Mac App Store kan Berichten niet lezen. Gebruik de app van de website.

### Een Machine op deze Mac

Als je Machine zelf op je Mac draait, staat **Deze Mac** bij **+ Toevoegen**. Geef het programma waarmee je Machine draait volledige schijftoegang en selecteer **Instellen**. Of voer `assistant connect imessage` uit in een terminal.

## Volledige schijftoegang

macOS beveiligt Berichten met volledige schijftoegang. Open Systeeminstellingen en kies **Privacy en beveiliging** > **Volledige schijftoegang**. Schakel The Machine (of het programma waarmee je Machine draait) in. Ga daarna terug naar de app of selecteer opnieuw **Instellen**.

## Je eigen connector vervangen

Als je zelf een iMessage-connector hebt gebouwd, neemt deze connector het over. De gegevens die je eigen connector heeft opgehaald, blijven staan en niets wordt dubbel opgehaald: deze connector begint met het nieuwste bericht.

## Je Mac is niet verbonden

Als je Mac in de sluimerstand staat, uitstaat of als de app gesloten is, staat op de kaart **Je Mac is niet verbonden**. Er gaat niets verloren: zodra je Mac weer beschikbaar is, leest de app de berichten die intussen zijn binnengekomen. Een antwoord dat je goedkeurt terwijl je Mac niet beschikbaar is, wordt niet verstuurd. Verstuur het opnieuw zodra je Mac weer beschikbaar is.

## Verwijderen

Ga naar **Koppelingen**, open iMessage en kies **Details** > **Ontkoppelen**. Schakel daarna **iMessage** uit bij **Instellingen** in de desktop-app.
