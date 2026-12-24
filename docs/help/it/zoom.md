---
title: Zoom
area: connections
summary: I riepiloghi e le trascrizioni di AI Companion delle riunioni che ospiti e le tue Note personali. Legge soltanto.
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## Cosa legge

Il riepilogo di AI Companion di ogni riunione Zoom che ospiti e la relativa trascrizione, se disponibile: gli ultimi 7 giorni quando colleghi Zoom, poi le nuove riunioni man mano che arrivano. Legge anche il tuo nome e la tua email Zoom, per sapere a chi appartengono le riunioni.

Per i riepiloghi serve un piano Zoom a pagamento, AI Companion attivo durante la riunione e la crittografia end-to-end disattivata.

Per le riunioni ospitate da altre persone, Zoom conserva le tue note AI (Note personali) nel tuo account Zoom. La tua Machine le legge per le riunioni Zoom presenti nel tuo calendario, anche quando sono ospitate da un’altra azienda, dopo che hai autorizzato la lettura delle Note personali con l’accesso a Zoom.

Zoom ti invia anche un’email quando le note sono pronte. Se l’email viene verificata come proveniente da Zoom e contiene il riepilogo, la riunione lo mostra fino a quando non arriva la copia direttamente da Zoom. Se contiene solo un link, la riunione mostra **Note in Zoom**, che apre le note in Zoom.

## Cosa ne fa

Abbina ogni riepilogo alla riunione corrispondente nel tuo calendario. Il riepilogo appare nelle **Note** della riunione e la trascrizione nella **Trascrizione**, contrassegnata come **Da Zoom**, accanto a ciò che hai aggiunto. La tua Machine crea attività dai passaggi successivi che spettano a te. Non viene inviato nulla finché non lo invii tu.

## Cosa può fare

Legge soltanto le tue riunioni. Non crea, modifica né elimina mai nulla in Zoom. L’accesso a Zoom resta sulla tua Machine.

## Collega Zoom

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri Zoom, scegli lavoro o personale e premi **Collega Zoom**.
3. Accedi a Zoom e autorizza The Machine, creato da Salesflare.

Oppure, dalla dashboard: **Connessioni**, **Riunioni**, scegli Zoom e premi **Accedi con Zoom**. Al termine, tornerai alla dashboard.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Riunioni**, scegli Zoom e premi **Accedi con Zoom**.

Una connessione Maton esistente continua a funzionare. Apri quella connessione e premi **Accedi con Zoom**. Usa lo stesso account Zoom per conservare la cronologia e le impostazioni.

## Rimuovi la connessione

- Dalla dashboard: **Connessioni**, apri Zoom, **Dettagli**, poi **Disconnetti**. La lettura si interrompe. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Zoom nella pagina di configurazione.

## Disinstalla da Zoom

Accedi su marketplace.zoom.us, apri Manage, poi Added Apps e rimuovi The Machine. Non potrà più leggere nulla. I contenuti già importati restano sulla tua Machine finché non li elimini: consulta [Annulla ed elimina](cancel-and-delete.md).
