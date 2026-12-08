---
title: Zoom
area: connections
summary: I riepiloghi e le trascrizioni di AI Companion delle riunioni che organizzi, più le tue note personali. Legge soltanto.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## Cosa legge

Il riepilogo di AI Companion di ogni riunione Zoom che organizzi e la trascrizione, se disponibile: quelle degli ultimi 7 giorni quando colleghi Zoom e poi quelle nuove man mano che arrivano. Legge anche il tuo nome e il tuo indirizzo email su Zoom, per sapere a chi appartengono le riunioni.

Per i riepiloghi serve un piano Zoom a pagamento, AI Companion attivato durante la riunione e l’assenza di crittografia end-to-end.

Per le riunioni organizzate da altre persone, Zoom conserva le tue note AI (My Notes) nel tuo account Zoom. La tua Machine le legge per le riunioni Zoom presenti nel tuo calendario, anche quando sono organizzate da un’altra azienda, dopo che hai autorizzato la lettura di My Notes accedendo a Zoom.

Zoom ti invia anche un’email quando le note sono pronte. Se l’email viene verificata come autentica e contiene il riepilogo, la riunione lo mostra finché non arriva la copia direttamente da Zoom. Se contiene solo un link, la riunione mostra **Note in Zoom**, che apre le note in Zoom.

## Cosa ne fa

Ogni riepilogo viene associato alla riunione corrispondente nel tuo calendario. Compare in **Note** e la trascrizione in **Trascrizione**, con l’indicazione **Da Zoom**, accanto a tutto ciò che hai aggiunto. La tua Machine crea attività dai prossimi passi che spettano a te. Non invia nulla finché non lo invii tu.

## Cosa può fare

Legge soltanto e solo le riunioni che organizzi. Non crea, modifica né elimina mai nulla in Zoom. La sessione di Zoom resta sulla tua Machine.

## Collegalo

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup e vai su **Altre fonti**.
2. Apri Zoom, scegli l’account di lavoro o quello personale e premi **Connetti Zoom**.
3. Accedi a Zoom e autorizza The Machine (creata da Salesflare).

Oppure dalla dashboard: **Connessioni**, **Riunioni**, seleziona Zoom e premi **Accedi con Zoom**. Al termine tornerai alla dashboard.

Sul tuo computer, dopo aver [abbinato la Machine al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Riunioni**, seleziona Zoom e premi **Accedi con Zoom**.

## Rimuovilo

- Dalla dashboard: apri **Connessioni**, seleziona Zoom, vai su **Dettagli** e poi su **Disconnetti**. La Machine smette di leggere i dati. Quelli già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Zoom nella pagina di configurazione.

## Disinstalla da Zoom

Accedi a marketplace.zoom.us, apri Manage, poi Added Apps e rimuovi The Machine. Non potrà più leggere nulla. I dati già importati restano sulla tua Machine finché non li elimini: consulta [Annulla ed elimina](cancel-and-delete.md).
