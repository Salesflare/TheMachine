---
title: TickTick
area: connections
summary: Haal je taken uit TickTick binnen en houd ze synchroon met je to-do's.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: ddb0528a8896bef9
---
## TickTick koppelen

Kies **+ Toevoegen** bij **Koppelingen** en daarna **TickTick**. Kies **Inloggen met TickTick** als die optie beschikbaar is. Of open in TickTick **Instellingen**, kies **Account** en daarna **API-token**. Kopieer het token en plak het in The Machine. Kies **Nog een toevoegen** voor een ander account. The Machine weigert een login waarvan hij herkent dat die al gekoppeld is.

Als TickTick een vervaldatum instelt voor je login, vraagt de koppeling je een week voordat die verloopt om opnieuw te koppelen. Koppel opnieuw met hetzelfde TickTick-account. Als The Machine niet kan controleren of het om hetzelfde account gaat, houdt hij de oude login en vraagt hij je in plaats daarvan een ander account toe te voegen.

Als The Machine je zelfgebouwde TickTick-koppeling heeft overgenomen, leest hij nog steeds alleen taken. Schakel **Taken toevoegen en afronden** in of koppel opnieuw om wijzigingen terug te synchroniseren.

Als je TickTick ontkoppelt, verwijdert The Machine de opgeslagen login en vraagt hij TickTick die in te trekken. Een API-token dat je hebt geplakt, blijft geldig in TickTick totdat je het daar vervangt.

## Wat wordt opgehaald

The Machine leest open taken in je eigen projecten en Inbox, ook taken zonder datum. Gedeelde projecten, taken die aan iemand anders zijn toegewezen en notities worden niet opgehaald. De kopieën van The Machine worden niet opnieuw als to-do's toegevoegd.

Een taak met als deadline vandaag of in de afgelopen twee weken wordt een to-do. Dat geldt ook voor een taak die na de eerste controle voor het eerst wordt gevonden.

Als je een taak in TickTick afvinkt, wordt de gekoppelde to-do meestal binnen een minuut of twee afgerond, ook bij herhalende taken. Als je de datum van een herhalende taak verplaatst of overslaat zonder die af te vinken, wordt alleen de datum aangepast.

## Wat wordt teruggezet

Als **Taken toevoegen en afronden** is ingeschakeld, krijgen je andere to-do's kopieën in **Werk - The Machine** of **Persoonlijk - The Machine**. Een kopie bevat de titel, datum en, als die beschikbaar is, een link terug. The Machine verwijdert nooit iets in TickTick.

Gedaan, Niet nodig en opnieuw openen worden gesynchroniseerd als TickTick die acties ondersteunt. Een naamswijziging of datumwijziging in TickTick wordt ook aangepast bij de to-do. Als je een kopie uitstelt, wordt de deadline verplaatst. De startdatum, tijdzone en instelling voor de hele dag blijven ongewijzigd. Als de kopie wordt teruggezet, geldt de eerdere deadline weer, tenzij je die in TickTick hebt gewijzigd.

Als je je eigen taak in TickTick verwijdert, blijft de to-do hier staan en wordt de koppeling beëindigd. Als je een kopie verwijdert, kan de to-do op Niet nodig worden gezet wanneer The Machine de verwijdering kan bevestigen. Als hij niet kan zien of een taak is verwijderd of buiten beeld is verplaatst, laat hij de to-do ongewijzigd.

Een taak die naar een ander privéproject wordt verplaatst, behoudt de koppeling als The Machine de verplaatsing ziet. Als je een project archiveert, worden de koppelingen gepauzeerd totdat je het uit het archief haalt. Als een project gedeeld wordt, stopt The Machine met het volgen van de taken daarin.

## Wat The Machine niet kan doen in TickTick

The Machine kan kopieën ordenen in een project, maar TickTick laat hem niet toe ze in secties te zetten. Volledige controles vinden ongeveer elke vijf minuten plaats. Als een controle niet kan bevestigen wat er met een taak is gebeurd, laat The Machine de to-do ongewijzigd.

Bij een herhalende taak wacht The Machine met het afronden van die keer in TickTick totdat je Gedaan niet meer ongedaan kunt maken. Hij beëindigt de reeks niet. TickTick laat The Machine een afgeronde keer niet ongedaan maken. Als een afgeronde keer bij meerdere reeksen kan horen, laat The Machine de to-do ongewijzigd, tenzij de vorige deadline uitsluitsel geeft.

De browserextensie The Machine: Tasks voegt geen knoppen toe aan TickTick.
