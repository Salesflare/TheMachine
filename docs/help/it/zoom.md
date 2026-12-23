---
title: Zoom
area: connections
summary: I riepiloghi e le trascrizioni di AI Companion delle riunioni che organizzi e le tue Note personali. Legge soltanto.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## Cosa legge

Il riepilogo di AI Companion di ogni riunione Zoom che organizzi e la relativa trascrizione, se disponibile: quelle degli ultimi 7 giorni al momento della connessione e poi le nuove man mano che arrivano. Legge anche il tuo nome e la tua email su Zoom, per sapere a chi appartengono le riunioni.

Per i riepiloghi serve un piano Zoom a pagamento, AI Companion attivo durante la riunione e la crittografia end-to-end disattivata.

Se la riunione è organizzata da un’altra persona, Zoom conserva le tue note IA (My Notes) nel tuo account Zoom. La tua Machine le legge per le riunioni Zoom presenti nel tuo calendario, anche quando sono organizzate da un’altra azienda, una volta che l’accesso a Zoom consente di leggere My Notes.

Zoom ti invia anche un’email quando le note sono pronte. Se l’email viene verificata come proveniente davvero da Zoom e contiene il riepilogo, la riunione lo mostra finché non arriva la copia di Zoom. Se contiene solo un link, la riunione mostra **Note in Zoom**, che apre le note su Zoom.

## Cosa ne fa

Ogni riepilogo viene associato alla riunione corrispondente nel tuo calendario. Compare in **Note** e la trascrizione in **Trascrizione**, con l’etichetta **Da Zoom**, accanto a tutto quello che hai aggiunto. La tua Machine crea attività dai passaggi successivi che ti riguardano. Non viene inviato nulla finché non lo invii tu.

## Cosa può fare

Legge soltanto e solo le tue riunioni. Non crea, modifica o elimina mai nulla su Zoom. L’accesso a Zoom resta sulla tua Machine.

## Connetti

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri Zoom, scegli lavoro o personale e premi **Connetti a Zoom**.
3. Accedi a Zoom e autorizza The Machine (creata da Salesflare).

Oppure, nella dashboard: **Connessioni**, **Riunioni**, scegli Zoom e premi **Accedi con Zoom**. Al termine, torni alla dashboard.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Riunioni**, scegli Zoom e premi **Accedi con Zoom**.

Una connessione Maton esistente continua a funzionare. Apri la connessione e premi **Accedi con Zoom**. Usa lo stesso account Zoom per conservare la cronologia e le impostazioni.

## Rimuovi

- Nella dashboard: **Connessioni**, apri Zoom, **Dettagli**, poi **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Zoom nella pagina di configurazione.

## Disinstalla da Zoom

Accedi su marketplace.zoom.us, apri Manage, poi Added Apps e rimuovi The Machine. Non potrà più leggere nulla. I dati già importati restano sulla tua Machine finché non li elimini: consulta [Annullare ed eliminare](cancel-and-delete.md).
