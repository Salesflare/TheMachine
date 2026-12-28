---
title: Later versturen
area: cards
summary: Druk naast **Nu versturen** op **Later versturen** om een e-mail of bericht in te plannen. Je keurt het nu goed en kiest wanneer het wordt verstuurd. Schrijft de ander eerst, dan wacht het bericht opnieuw op jou.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: 3e17c1f6bcb517e7
---
## Een bericht inplannen

Druk in het venster waarin je een bericht bekijkt naast **Nu versturen** op **Later versturen**. Kies **Over 2 uur**, **Morgen**, **maandag** of **Kies een datum** en druk op **Tijd opslaan**. Het bericht wordt precies zoals je het zag verstuurd, op dat tijdstip in je eigen tijdzone. Druk in een antwoordvenster op de pijl naast Versturen.

Een ingepland antwoord in een [gesprek van een to-do](cards.md) telt pas mee voor die to-do wanneer het antwoord wordt verstuurd.

Dit werkt voor e-mail, Slack, WhatsApp, Telegram, Signal, iMessage, Teams en Intercom. Het werkt niet voor LinkedIn en X, omdat je Machine vlak voor het versturen geen nieuwe berichten kan controleren. Ook werkt het niet voor een antwoord in een document.

Ook in **Nieuwe e-mail** kun je dit doen. Meerdere berichten die je samen bekijkt, worden allemaal verstuurd op het tijdstip dat je kiest.

## Terwijl het wacht

De to-do staat onder **Komt later terug** en op de bijbehorende dag in de [Agenda](calendar.md), met het bericht en het tijdstip waarop het wordt verstuurd: "Wordt verstuurd do 26 nov, 09:30". Met **Nu versturen** verstuur je het meteen, met **Tijd wijzigen** kies je een ander tijdstip en met **Annuleren** maak je er weer een concept van. In de chat zie je hetzelfde.

Bewerk je het concept, rond je de to-do af, wijs je die af of haal je die terug, dan wordt het bericht niet verstuurd. Je moet dan opnieuw akkoord geven. Wordt de to-do eerst op een andere manier afgesloten, bijvoorbeeld doordat een teamgenoot hem in Intercom overneemt of je hem afvinkt in een to-do-app, dan staat in de chat dat het bericht niet is verstuurd.

Een to-do met twee concepten kan het ene bericht versturen en het andere bewaren voor later. Als je Machine nog controleert of een eerdere poging is verstuurd, staat er bij **Later versturen** dat er niets wordt ingepland.

## Als de ander eerst schrijft

Schrijft de ander voordat het bericht wordt verstuurd, dan verstuurt je Machine het niet. De to-do komt terug met het bericht van de ander, bijvoorbeeld "Niet verstuurd: Sam Lee heeft eerst geschreven." Je krijgt dan dezelfde melding als bij een gesnoozede to-do. Voor e-mail telt een bericht vanaf elk adres dat je Machine van die persoon kent, in elke mailbox die je hebt gekoppeld. Ook een antwoord van iemand anders in het gesprek telt mee.

Een automatisch antwoord, zoals een afwezigheidsmelding, houdt het versturen niet tegen. Een bericht van jezelf ook niet.

Vlak voordat het bericht wordt verstuurd, leest je Machine het gesprek opnieuw. Als dat niet lukt, staat er bij de to-do "Kan nog niet controleren op nieuwe berichten." Je Machine probeert het een uur lang opnieuw. Daarna vraagt hij het aan jou in plaats van het bericht te versturen.

Op WhatsApp controleert hij de berichten die jouw eigen gekoppelde WhatsApp tot nu toe heeft ontvangen. Een mailbox waarvoor **Mail lezen** uitstaat, wordt niet gecontroleerd: berichten die je daarvoor inplant, worden op het gekozen tijdstip verstuurd.

## Als The Machine uitstaat

Staat je Machine op dat tijdstip uit, in de slaapstand of ben je afgemeld, dan wordt het bericht verstuurd zodra je Machine weer beschikbaar is, tot maximaal een uur later. Daarna komt de to-do terug met "Niet verstuurd: het bericht was meer dan een uur te laat." en kun je zelf beslissen.

Als je naar een andere computer overstapt, vragen ingeplande berichten daar opnieuw om je goedkeuring. Zie [Overstappen](moving.md).

## Wie berichten kan inplannen

Alleen jij, via het dashboard of de app. Je Machine, de chat, een AI die je hebt gekoppeld en andere Machines kunnen geen berichten inplannen. In [Activiteit](activity.md) zie je wanneer een bericht is ingepland, gewijzigd, geannuleerd, verstuurd of niet verstuurd.
