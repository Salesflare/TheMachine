---
title: Todoist
area: connections
summary: I compiti di Todoist che ti servono ora diventano attività, e le tue attività compaiono anche in Todoist. Se segni un’attività come completata da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76846a55ac5e2b7
---
## Cosa legge

I tuoi compiti in Todoist. Un compito diventa un’attività quando ti serve ora:

- Scade oggi o è scaduto nelle ultime due settimane.
- È stato aggiunto nell’ultima settimana.

Il resto dell’elenco rimane sullo sfondo: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza creare attività. Un compito diventa un’attività quando arriva la scadenza.

Il titolo e la scadenza restano quelli che hai scelto. La Machine completa il resto, come per qualsiasi attività che aggiungi.

I progetti condivisi restano esclusi, così come i compiti aggiunti da altre persone o assegnati a te.

## Completati da entrambe le parti

- Completato in Todoist: l’attività corrispondente si chiude da sola. **Annulla** la riapre. Se completi lì un compito ricorrente, la sua attività si chiude per quella volta; se lo sposti a un altro giorno, si sposta anche la sua attività.
- Riaperto in Todoist: l’attività corrispondente si riapre.
- Nuovo titolo o nuova scadenza in Todoist: l’attività corrispondente si aggiorna.
- Eliminato in Todoist: l’attività corrispondente resta qui, ma non è più collegata al compito.

## Le tue attività in Todoist

Le nuove attività nell’area della connessione (Lavoro o Personale) compaiono anche in Todoist, in un progetto chiamato **The Machine**, con l’etichetta **machine** e la relativa scadenza. Nel piano gratuito di Todoist, se non c’è spazio per un altro progetto, finiscono nella Posta in arrivo. Lo stesso succede quando condividi quel progetto. Ognuna rimanda alla relativa attività e alla chat.

I messaggi dell’attività restano qui. Le attività di cui non si conosce con certezza l’area restano escluse.

- **Fatto** o **Non serve** qui: il compito corrispondente risulta completato anche in Todoist, anche se è uno dei tuoi compiti. **Annulla** lo riapre anche lì. In Todoist non viene eliminato nulla.
- Hai eliminato la copia in Todoist: l’attività corrispondente si chiude come **Non serve**, con **Annulla**.
- Hai spostato un compito in un progetto condiviso o lo hai assegnato a un’altra persona: la tua Machine smette di modificarlo.
- Completato in Todoist: l’attività corrispondente si chiude qui, come per i tuoi compiti.

Per interrompere la sincronizzazione, disattiva **Può fare cose** in **Dettagli**. I tuoi compiti continuano ad arrivare. Se la riattivi, solo le attività che decidi da quel momento in poi verranno inviate a Todoist. Se in un’area hai due connessioni a Todoist, le copie vengono inviate alla prima.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Todoist. Se usi il tuo computer, prima collegala al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornata in The Machine, la connessione verifica subito l’accesso e mostra il tuo account Todoist.

Scegli **Lavoro** o **Personale**, come per qualsiasi connessione. I compiti diventano attività in quell’area.

## In alternativa, incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Se usi il tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta qui e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
