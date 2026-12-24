---
title: Google Agenda
area: connections
summary: Je meetings, zodat je goed voorbereid bent en opvolgt. Er verandert niets tenzij je ergens op tikt.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## Wat er wordt gelezen

Je afspraken van 7 dagen terug tot 30 dagen vooruit, inclusief terugkerende afspraken. Ze staan op het tabblad [Agenda](calendar.md) en helpen bij to-do's voor een meeting. Bestanden bij een uitnodiging worden alleen bewaard als titel en link.

## Wat ermee kan

Niets uit zichzelf. Er wordt nooit op een uitnodiging gereageerd en er worden alleen mensen uitgenodigd die je zelf opgeeft.

Als de login agenda's mag bewerken, kun je op je eigen agenda of een gedeelde agenda die je mag bewerken een afspraak zonder gasten toevoegen, wijzigen of verwijderen. Elke wijziging gebeurt alleen als je erop tikt: in [Agenda](calendar.md) of bij een to-do die deze optie biedt. Een login via **Google koppelen** geeft alleen leesrechten.

Op je eigen agenda kun je ook mensen uitnodigen via het formulier in [Agenda](calendar.md). Op de knop staat hoeveel mensen een uitnodiging krijgen. Google verstuurt de uitnodigingen zodra je erop tikt. Via een to-do wordt nooit iemand uitgenodigd.

## Koppelen

Op een gehoste Machine wordt de koppeling samen met Gmail ingesteld: ga op je installatiepagina naar **Mail en agenda** en tik op **Google koppelen**.

Op je eigen computer, nadat je hem [aan je account hebt gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Agenda**, kies Google Agenda en tik op **Inloggen met Google**. De koppeling wordt samen met Gmail ingesteld.

Met je eigen app: voer `assistant connect calendar` uit of open daar **Je eigen app gebruiken**. Je wordt gevraagd welke agenda je wilt lezen.

## Verwijderen

- Op een gehoste Machine: tik op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Agenda worden dan voor dat adres verwijderd.
- Op je eigen computer: open **Koppelingen**, kies de agenda en tik op **Details** en daarna op **Ontkoppelen**.

## Verwijderen via Google

Open in je Google-account Beveiliging en daarna Je verbindingen met apps en services van derden. Verwijder de app. Zie [Gmail](gmail.md).
