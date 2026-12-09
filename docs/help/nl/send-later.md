---
title: Later versturen
area: cards
summary: Klik naast **Nu versturen** op **Later versturen** om een e-mail of bericht in te plannen. Je keurt het nu goed en kiest wanneer het wordt verstuurd. Reageert de ander eerst, dan wacht het bericht weer op jou.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: d4634c11f9165ca8
---
## Een bericht inplannen

Klik in het venster waarin je een bericht controleert naast **Nu versturen** op **Later versturen**. Kies **Over 2 uur**, **Morgen**, **maandag** of **Kies een datum**, en klik op **Tijd opslaan**. Het bericht wordt op dat tijdstip precies verstuurd zoals je het hebt gezien, in je eigen tijdzone. Klik in een antwoordvenster op de pijl naast **Versturen**.

Dit werkt voor e-mail, Slack, WhatsApp, Telegram, Signal, Teams en Intercom. Het werkt niet voor LinkedIn en X, omdat je Machine vlak voor het versturen niet kan controleren of er een nieuw bericht is. Ook werkt het niet voor een antwoord in een document.

Ook bij **Nieuwe e-mail** kun je dit gebruiken. Als je meerdere berichten tegelijk controleert, worden ze allemaal op het gekozen tijdstip verstuurd.

## In de tussentijd

De to-do staat onder **Komt later terug** en op de dag waarop het bericht wordt verstuurd in de [Agenda](calendar.md), met het bericht en het tijdstip waarop het wordt verstuurd: "Wordt verstuurd do 26 nov., 09:30". Met **Nu versturen** verstuur je het meteen, met **Tijd wijzigen** kies je een ander tijdstip en met **Annuleren** maak je er weer een concept van. In de chat zie je hetzelfde.

Bewerk je het concept, rond je de to-do af, markeer je die als niet nodig of zet je die terug, dan wordt het bericht niet verstuurd. Je moet het opnieuw goedkeuren.

## Als de ander eerder iets stuurt

Stuurt de ander een bericht voordat het geplande bericht wordt verstuurd, dan verstuurt je Machine het niet. De to-do komt terug met het bericht van de ander, bijvoorbeeld: "Niet verstuurd: Sam Lee heeft eerder iets gestuurd." Je krijgt dan dezelfde melding als bij een gesnoozede to-do. Voor e-mail telt elk adres dat je Machine van die persoon kent, in elke mailbox die je hebt gekoppeld. Ook een antwoord van iemand anders in het gesprek telt mee.

Een automatisch antwoord, zoals een afwezigheidsbericht, houdt het versturen niet tegen. Een bericht van jezelf ook niet.

Vlak voordat het bericht wordt verstuurd, leest je Machine het gesprek opnieuw. Lukt dat niet, dan staat er bij de to-do: "Kon nog niet controleren of er een nieuw bericht is." Je Machine probeert het een uur lang opnieuw. Daarna vraagt hij het aan jou in plaats van het bericht te versturen.

Op WhatsApp controleert je Machine de berichten die je eigen gekoppelde WhatsApp tot dan toe heeft ontvangen.

## Als The Machine uitstaat

Staat je Machine op dat tijdstip uit of in de slaapstand, of ben je uitgelogd, dan wordt het bericht verstuurd zodra je Machine weer beschikbaar is, tot maximaal een uur later. Daarna komt de to-do terug met "Niet verstuurd: het was meer dan een uur te laat." Jij beslist dan wat je doet.

Als je naar een andere computer overstapt, moet je geplande berichten daar opnieuw goedkeuren. Lees meer over [Overstappen](moving.md).

## Wie berichten kan inplannen

Alleen jij kunt berichten inplannen, via het dashboard of de app. Je Machine, de chat, een AI die je hebt gekoppeld en andere Machines kunnen geen berichten inplannen. In [Activiteit](activity.md) zie je wanneer een bericht is ingepland, gewijzigd, geannuleerd, verstuurd of niet verstuurd.
