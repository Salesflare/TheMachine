---
title: Google Calendar
area: connections
summary: Je meetings, zodat je goed voorbereid bent en ze kunt opvolgen. Er verandert niets tenzij je tikt.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## Wat de app leest

Je afspraken van de afgelopen 7 dagen tot en met de komende 30 dagen, inclusief terugkerende afspraken. Ze staan op het tabblad [Agenda](calendar.md) en helpen bij to-do's over een meeting. Bestanden die aan een uitnodiging zijn toegevoegd, worden alleen bewaard als titel en link.

## Wat de app kan doen

Op zichzelf niets. De app reageert nooit op een uitnodiging en nodigt alleen mensen uit die je zelf opgeeft.

Als de login agenda's mag wijzigen, kun je zonder gasten een afspraak toevoegen, wijzigen of verwijderen in je eigen agenda of in een gedeelde agenda die je mag bewerken. Je bevestigt elke wijziging zelf door erop te tikken, in [Agenda](calendar.md) of bij een to-do die deze optie biedt. Een login via **Google koppelen** kan alleen lezen.

Op je eigen computer kan een to-do ook een wijziging voorstellen in een andere agenda in dat Google-account, die niet bij **Koppelingen** staat. De naam van de agenda en het account worden vermeld. Er verandert niets totdat je tikt. Als je zelf om de wijziging vraagt, kan je Machine die ook rechtstreeks uitvoeren.

In je eigen agenda kun je ook mensen uitnodigen via het formulier in [Agenda](calendar.md). Op de knop staat hoeveel mensen een uitnodiging krijgen. Google verstuurt de uitnodigingen zodra je erop tikt. Een to-do nodigt nooit iemand uit.

## Koppelen

Op een gehoste Machine wordt de agenda samen met Gmail gekoppeld: tik op je installatiepagina onder **Mail en agenda** op **Google koppelen**.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, kies **Agenda**, selecteer Google Calendar en tik op **Inloggen met Google**. De agenda wordt samen met Gmail gekoppeld.

Met je eigen app: voer `assistant connect calendar` uit of open daar **Je eigen app gebruiken**. Je wordt gevraagd welke agenda de app moet lezen.

## Verwijderen

- Op een gehoste Machine: tik op **Ontkoppelen** naast het adres op je installatiepagina. Hiermee verwijder je Gmail en Agenda voor dat adres.
- Op je eigen computer: open **Koppelingen**, kies de agenda en tik op **Details** en vervolgens op **Ontkoppelen**.

## Verwijderen bij Google

Open in je Google-account Beveiliging, ga naar Je koppelingen met apps en services van derden en verwijder de app. Zie [Gmail](gmail.md).
