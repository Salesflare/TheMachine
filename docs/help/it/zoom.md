---
title: Zoom
area: connections
summary: I riepiloghi e le trascrizioni di AI Companion delle riunioni che organizzi e le tue note personali. La tua Machine legge soltanto.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## Cosa legge

Il riepilogo di AI Companion di ogni riunione Zoom che organizzi e la trascrizione, se disponibile: gli ultimi 7 giorni al momento della connessione e poi le nuove riunioni man mano che arrivano. Legge anche il tuo nome e il tuo indirizzo email Zoom, per sapere a chi appartengono le riunioni.

Per i riepiloghi serve un piano Zoom a pagamento, AI Companion attivo durante la riunione e la crittografia end-to-end disattivata.

Per le riunioni organizzate da altre persone, Zoom salva le tue note AI (Note personali) nel tuo account Zoom. La tua Machine le legge per le riunioni Zoom presenti nel tuo calendario, anche quando sono organizzate da un’altra azienda, una volta che l’accesso a Zoom consente di leggere le Note personali.

Zoom ti invia anche un’email quando le note sono pronte. Se l’email viene verificata come proveniente davvero da Zoom e contiene il riepilogo, la riunione lo mostra finché non arriva la copia di Zoom. Se contiene solo un link, la riunione mostra **Note in Zoom**, che apre le note su Zoom.

## Cosa ne fa

Ogni riepilogo viene associato alla riunione corrispondente nel tuo calendario. Compare in **Note** nella riunione e la trascrizione in **Trascrizione**, con l’etichetta **Da Zoom**, accanto a tutto ciò che hai aggiunto. La tua Machine crea attività a partire dai passaggi successivi che ti riguardano. Non viene inviato nulla finché non lo invii tu.

## Cosa può fare

Legge soltanto le tue riunioni. Non crea, modifica né elimina mai contenuti su Zoom. Il tuo accesso a Zoom resta sulla tua Machine.

## Collegala

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup e vai su **Altre fonti**.
2. Apri Zoom, scegli lavoro o personale e premi **Collega Zoom**.
3. Accedi a Zoom e autorizza The Machine (creata da Salesflare).

Oppure, nella dashboard: **Connessioni**, **Riunioni**, scegli Zoom e premi **Accedi con Zoom**. Al termine, tornerai alla dashboard.

Sul tuo computer, dopo averla [abbinata al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Riunioni**, scegli Zoom e premi **Accedi con Zoom**.

Una connessione Maton esistente continuerà a funzionare. Apri la connessione e premi **Accedi con Zoom**. Usa lo stesso account Zoom per conservare la cronologia e le impostazioni.

## Rimuovila

- Nella dashboard: **Connessioni**, apri Zoom, **Dettagli**, poi **Disconnetti**. La lettura si interrompe. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Zoom nella pagina di configurazione.

## Disinstallala da Zoom

Accedi su marketplace.zoom.us, apri Manage, poi Added Apps e rimuovi The Machine. Non potrà più leggere nulla. I contenuti già importati resteranno sulla tua Machine finché non li elimini: vedi [Annullare ed eliminare](cancel-and-delete.md).
