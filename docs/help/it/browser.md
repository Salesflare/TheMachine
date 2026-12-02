---
title: Cronologia di navigazione
area: connections
summary: Le pagine che visiti e le ricerche che fai su Google tramite l’estensione browser di The Machine. Solo come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 213d6c607baab4f3
---
## Cosa legge

L’indirizzo e il titolo di ogni pagina che visiti con un browser che ha l’estensione di The Machine, quando l’hai visitata e le parole che cerchi su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che viene dopo `?` in un indirizzo, tranne le parole cercate su Google e alcuni ID, come quello di un video YouTube.
- Parti di un indirizzo che sembrano una chiave, un codice o un ID casuale lungo, e tutto ciò che viene dopo.
- Indirizzi con un nome utente o una password, pagine di accesso, password, inviti, reimpostazione, banche e pagamenti, oltre agli indirizzi locali.
- Pagine di fatturazione, fatture, pagamenti e checkout di qualsiasi sito: viene registrato solo il sito, senza titolo.
- Titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che visiti mentre la cronologia è in pausa.

Questi filtri fanno del loro meglio, ma potrebbero non rilevare qualcosa di privato. In tal caso, escludi il sito o rimuovi la pagina.

Vengono registrate anche le visite che il browser sincronizza dagli altri dispositivi, come Chrome sul telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite degli altri dispositivi sincronizzate da questo browser** nelle impostazioni dell’estensione. Se la stessa visita viene inviata da due browser, viene registrata una sola volta.

Quando colleghi l’estensione, vengono inviate prima le visite degli ultimi 7 giorni, poi quelle nuove ogni pochi minuti.

## Cosa ne fa

Le visite e le ricerche sono un contesto: compaiono nella ricerca, in Chiedi e in Parla, e in nessun altro posto. Non creano mai un’attività o una revisione e nessun processo in background le legge.

Vengono conservate sulla tua Machine, sigillate, per un anno. Se usi una Machine ospitata, passano dai nostri server nell’UE.

La tua Machine le usa con il provider IA che hai scelto solo quando fai una ricerca, usi Chiedi o Parla. Non vengono mai inviate al Graph condiviso del tuo team o a una Fleet di lavoro, alla tua famiglia o ai tuoi amici, né a un’IA collegata. Non vengono incluse nell’esportazione delle conoscenze né nel trasferimento a un’altra Machine: collega l’estensione alla nuova Machine.

La cronologia di navigazione è personale. Se navighi per lavoro, imposta la scheda su Lavoro.

## Cosa può fare

Non fa nulla nel browser. Legge solo la cronologia.

## Collegala

1. Installa l’estensione browser di The Machine in Chrome, Edge o Firefox. Nella prima schermata spiega cosa legge. Non legge nulla finché non acconsenti; solo dopo chiede al browser l’accesso alla cronologia.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia di navigazione. Vedrai l’indirizzo della tua Machine e un codice.
3. Inserisci l’indirizzo e il codice nell’estensione. Il codice è valido per 10 minuti e può essere usato una sola volta.

Prima di collegarsi, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser invia i dati a una sola Machine. Per passare a un’altra, prima disconnetti quella attuale.

Una Machine installata sul tuo computer richiede un indirizzo `https`. Quando la colleghi, l’estensione chiede l’accesso a quell’indirizzo.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** esclude il sito da quel momento in poi. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite effettuate durante la pausa non vengono mai inviate.

Quando elimini la cronologia nel browser, le stesse pagine vengono eliminate anche dalla tua Machine e non tornano, nemmeno dopo una nuova connessione. Una visita successiva alla pagina, invece, viene registrata. Se cancelli tutta la cronologia, viene cancellata anche lì.

## Rimuovi un browser

Nella dashboard: apri **Connessioni**, seleziona Cronologia di navigazione e fai clic su **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già inviati restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo comunica e riprova automaticamente. Se disconnetti la Cronologia di navigazione dalla sua scheda, vengono disconnessi tutti i browser. Lo stesso succede quando ripristini la tua Machine da un backup: dovrai collegare di nuovo ogni browser.
