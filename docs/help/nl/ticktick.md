---
title: TickTick
area: connections
summary: Importeer je TickTick-taken en houd ze synchroon met je to-do's.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## TickTick koppelen

Kies in **Koppelingen** **+ Toevoegen** en daarna **TickTick**. Kies **Inloggen met TickTick** als die optie beschikbaar is. Of open in TickTick **Instellingen**, daarna **Account** en vervolgens **API Token**. Kopieer het token en plak het in The Machine. Kies **Nog een toevoegen** voor een ander account. The Machine weigert een login die hij herkent als al gekoppeld.

Als TickTick een vervaldatum aan je login geeft, vraagt de koppeling je een week voordat die verloopt opnieuw te koppelen. Koppel opnieuw met hetzelfde TickTick-account. Kan The Machine niet controleren of het om hetzelfde account gaat, dan houdt hij de oude login en vraagt hij je in plaats daarvan een ander account toe te voegen.

Als The Machine je zelfgebouwde TickTick-koppeling heeft overgenomen, leest hij nog steeds alleen taken. Zet **Taken toevoegen en afronden** aan of koppel opnieuw om wijzigingen terug te synchroniseren.

Als je TickTick ontkoppelt, verwijdert The Machine de opgeslagen login en vraagt hij TickTick die in te trekken. Een API-token dat je hebt geplakt, blijft in TickTick geldig totdat je het daar vervangt.

## Wat wordt opgehaald

The Machine leest open taken in je eigen projecten en Inbox, ook taken zonder datum. Gedeelde projecten, taken die aan iemand anders zijn toegewezen en notities worden niet opgehaald. Kopieën van The Machine komen niet terug als nieuwe to-do's.

Een taak met een deadline vandaag of in de afgelopen twee weken wordt een to-do. Dat geldt ook voor een taak die na de eerste controle voor het eerst wordt gevonden.

Als je een taak in TickTick afvinkt, wordt de gekoppelde to-do meestal binnen een minuut of twee gesloten, ook bij herhalende taken. Als je de datum van een herhalende taak verplaatst of overslaat zonder die af te vinken, verandert alleen de datum.

## Wat wordt teruggezet

Als **Taken toevoegen en afronden** aanstaat, worden kopieën van je andere to-do's toegevoegd aan **Werk - The Machine** of **Persoonlijk - The Machine**. Een kopie bevat de titel, datum en, indien beschikbaar, een link terug. The Machine verwijdert nooit iets in TickTick.

Gedaan, Niet nodig en opnieuw openen worden gesynchroniseerd als TickTick dat ondersteunt. Een naamswijziging of datumwijziging in TickTick wordt teruggezet naar de to-do. Als je een kopie uitstelt, verschuift de deadline. De startdatum, tijdzone en instelling voor de hele dag blijven ongewijzigd. Als de kopie terugkomt, krijgt die ook de vorige deadline terug, tenzij je die in TickTick hebt gewijzigd.

Als je je eigen taak in TickTick verwijdert, blijft de to-do hier staan en wordt de koppeling beëindigd. Als je een kopie verwijdert, kan de to-do de status Niet nodig krijgen wanneer The Machine de verwijdering kan bevestigen. Kan hij niet bepalen of een taak is verwijderd of buiten beeld is verplaatst, dan laat hij de to-do ongewijzigd.

Een taak die naar een ander privéproject wordt verplaatst, behoudt de koppeling als The Machine de verplaatsing ziet. Als je een project archiveert, worden de koppelingen gepauzeerd totdat je het project uit het archief haalt. The Machine stopt met het volgen van taken in een project dat gedeeld wordt.

## Wat The Machine niet kan doen in TickTick

The Machine kan kopieën in een project ordenen, maar TickTick staat niet toe dat hij ze in secties plaatst. Volledige controles vinden ongeveer elke vijf minuten plaats. Kan een controle niet bevestigen wat er met een taak is gebeurd, dan laat The Machine de to-do ongewijzigd.

Bij een herhalende taak wacht The Machine tot je Gedaan niet meer ongedaan kunt maken voordat hij die herhaling in TickTick afrondt. Hij beëindigt de reeks niet. TickTick staat niet toe dat The Machine een afgeronde herhaling ongedaan maakt. Als een afgeronde herhaling bij meerdere reeksen kan horen, laat The Machine de to-do ongewijzigd, tenzij de vorige deadline uitsluitsel geeft.

De browserextensie van The Machine: Tasks voegt geen knoppen toe aan TickTick.
