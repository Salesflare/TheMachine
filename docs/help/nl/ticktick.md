---
title: TickTick
area: connections
summary: Importeer je TickTick-taken en houd ze synchroon met je to-do's.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## TickTick koppelen

Kies in **Koppelingen** **+ Toevoegen** en daarna **TickTick**. Kies **Inloggen met TickTick** als die optie beschikbaar is. Of open in TickTick **Instellingen**, kies **Account** en daarna **API-token**. Kopieer de token en plak die in The Machine. Kies **Nog een toevoegen** voor een ander account. The Machine weigert een login die hij herkent als al gekoppeld.

Als TickTick je login een vervaldatum geeft, vraagt de koppeling je om opnieuw te koppelen, een week voordat de login verloopt. Koppel opnieuw met hetzelfde TickTick-account. Als The Machine niet kan verifiëren dat het om hetzelfde account gaat, houdt hij de oude login en vraagt hij je om in plaats daarvan een ander account toe te voegen.

Als The Machine je zelfgebouwde TickTick-koppeling heeft overgenomen, leest hij nog steeds alleen taken. Zet **Taken toevoegen en afronden** aan of koppel opnieuw om wijzigingen terug te synchroniseren.

Als je TickTick ontkoppelt, verwijdert The Machine de opgeslagen login en vraagt hij TickTick om die in te trekken. Een API-token die je hebt geplakt, blijft geldig in TickTick totdat je die daar vervangt.

## Wat wordt opgehaald

The Machine leest openstaande taken in je eigen projecten en Inbox, ook taken zonder datum. Gedeelde projecten, taken die aan iemand anders zijn toegewezen en notities worden niet opgehaald. Kopieën die The Machine maakt, komen niet als nieuwe to-do's terug.

Een taak met deadline vandaag of in de afgelopen twee weken wordt een to-do. Dat geldt ook voor een taak die na de eerste controle voor het eerst wordt gevonden. TickTick laat The Machine niet weten wanneer een taak is aangemaakt. Daarom kan hij niet zien welke taken zonder datum al nieuw waren voordat je verbinding maakte.

## Wat wordt teruggesynchroniseerd

Als **Taken toevoegen en afronden** aanstaat, krijgen je andere to-do's kopieën in **Werk - The Machine** of **Persoonlijk - The Machine**. Een kopie bevat de titel, datum en, indien beschikbaar, een link terug. The Machine verwijdert nooit iets in TickTick.

Gedaan, Niet nodig en opnieuw openen worden gesynchroniseerd als TickTick die acties ondersteunt. Een wijziging van de titel of datum in TickTick wordt overgenomen in de to-do. Als je een kopie uitstelt, verschuift de deadline. De startdatum, tijdzone en instelling voor de hele dag blijven ongewijzigd. Als de kopie terugkomt, krijgt die ook de vorige deadline terug, tenzij je die in TickTick hebt gewijzigd.

Als je je eigen taak in TickTick verwijdert, blijft de to-do hier staan en wordt de koppeling beëindigd. Als je een kopie verwijdert, kan de to-do de status Niet nodig krijgen wanneer The Machine de verwijdering kan bevestigen. Als hij niet kan zien of een taak is verwijderd of buiten beeld is verplaatst, laat hij de to-do ongewijzigd.

Een taak die naar een ander privéproject wordt verplaatst, behoudt de koppeling als The Machine de verplaatsing ziet. Als je een project archiveert, worden de koppelingen gepauzeerd totdat je het project uit het archief haalt. The Machine volgt geen taken meer in een project dat gedeeld wordt.

## Wat The Machine niet kan doen in TickTick

The Machine kan kopieën in een project ordenen, maar TickTick laat hem niet toe ze in secties te plaatsen. Er wordt ongeveer elke vijf minuten gecontroleerd. Als een controle maar een deel van de geschiedenis oplevert, raadt The Machine niet welke taken zijn voltooid of verwijderd.

Bij een herhalende taak wacht The Machine met het voltooien van die herhaling in TickTick totdat je Gedaan niet meer ongedaan kunt maken. Hij beëindigt de reeks niet. TickTick laat The Machine een voltooide herhaling niet ongedaan maken en kan die niet altijd aan de volgende herhaling koppelen.

De browserextensie The Machine: Tasks voegt geen knoppen toe aan TickTick.
