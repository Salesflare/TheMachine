---
title: Cronologia del browser
area: connections
summary: Le pagine che visiti e le ricerche che fai su Google tramite l’estensione per browser di The Machine. Solo come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e6667a69321ac2a6
---
## Cosa legge

L’indirizzo e il titolo di ogni pagina che visiti in un browser con l’estensione di The Machine, quando l’hai visitata e le parole che cerchi su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che viene dopo `?` in un indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Indirizzi con un nome utente o una password, pagine di accesso, password, invito, reimpostazione, banca e pagamento, e indirizzi locali.
- Pagine di fatturazione, fatture, pagamento e checkout di qualsiasi sito: viene acquisito solo il sito, senza titolo.
- Titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che viene visitato mentre la cronologia è in pausa.

Questi filtri funzionano al meglio, ma potrebbero non rilevare qualcosa di privato. Se succede, escludi il sito o rimuovi la pagina.

Vengono acquisite anche le visite sincronizzate dal browser da altri dispositivi, come quelle di Chrome sul telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite dagli altri dispositivi sincronizzate da questo browser** nelle impostazioni dell’estensione. Se la stessa visita viene inviata da due browser, viene acquisita una sola volta.

Quando ti connetti, vengono acquisite prima le visite degli ultimi 7 giorni, poi le nuove visite ogni pochi minuti.

## Come le usa

Le visite e le ricerche forniscono contesto: compaiono nella ricerca, in Chiedi e in Parla, e da nessun’altra parte. Non creano mai un’attività o una revisione, e nessun processo in background le legge.

Vengono conservate sulla tua Machine, in forma protetta, finché non le rimuovi: seleziona **Rimuovi** nell’estensione oppure eliminale dalla cronologia del browser (vedi sotto). Se usi una Machine ospitata, passano dai nostri server nell’UE.

Se un aggiornamento cambia il modo in cui la tua Machine ripulisce gli indirizzi, i browser dovranno connettersi di nuovo e invieranno ciò che conservano ancora, fino a 90 giorni di cronologia. La cronologia che il browser non conserva più non può essere recuperata.

La tua Machine le usa con il provider di IA che hai scelto solo quando fai una ricerca, usi Chiedi o Parla.

La cronologia che condividi resta sulla tua Machine. Quando la tua Machine naviga per svolgere un compito, ciò che legge sulle pagine viene inviato all’IA che esegue quel compito. Non viene mai inviata al Graph condiviso del tuo team o a una Fleet di lavoro, né alla tua famiglia o ai tuoi amici. Non è inclusa nell’esportazione della Knowledge né nel trasferimento a un’altra Machine: collega invece l’estensione alla nuova Machine.

La cronologia del browser è personale. Se navighi per lavoro, cambia la categoria in Lavoro nella relativa scheda.

## Cosa può fare

Niente nel browser. Legge solo la cronologia.

## Connettila

1. Aggiungi [The Machine: Cronologia del browser](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Puoi installarla anche da lì su Edge, Brave e Arc. Per ora non è disponibile su Firefox Add-ons. La prima schermata spiega cosa legge. Non legge nulla finché non dai il consenso; solo allora chiede al browser l’accesso alla cronologia.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, e scegli Cronologia del browser. Vedrai l’indirizzo della tua Machine e un codice.
3. Inserisci l’indirizzo e il codice nell’estensione. Il codice è valido per 10 minuti e può essere usato una sola volta.

Prima di connettersi, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser invia i dati a una sola Machine. Per passare a un’altra, disconnetti prima quella attuale.

Una Machine installata sul tuo computer richiede un indirizzo `https`. Quando ti connetti, l’estensione chiede l’accesso a quell’indirizzo.

L’hai installata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo la versione dello store si aggiorna automaticamente. Poi collegala di nuovo.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** impedisce di acquisire altre pagine del sito. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite durante la pausa non vengono mai inviate.

Quando elimini la cronologia dal browser, le stesse pagine vengono eliminate anche dalla tua Machine e non possono essere recuperate, neanche dopo una nuova connessione. Le visite successive alla stessa pagina vengono acquisite. Se cancelli tutta la cronologia, viene cancellata anche dalla tua Machine.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, seleziona Cronologia del browser e poi **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già acquisiti restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Se disconnetti Cronologia del browser dalla relativa scheda, vengono disconnessi tutti i browser. Succede anche quando ripristini la tua Machine da un backup: dovrai connettere di nuovo ogni browser.
