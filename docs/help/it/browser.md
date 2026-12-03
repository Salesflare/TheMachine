---
title: Cronologia di navigazione
area: connections
summary: Le pagine che visiti e le tue ricerche su Google, tramite l’estensione browser di The Machine. Solo come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 8b0e59b2c86bae17
---
## Cosa legge

L’indirizzo e il titolo di ogni pagina che visiti con un browser che usa l’estensione di The Machine, quando l’hai visitata e le parole delle tue ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto quello che viene dopo un `?` nell’indirizzo, tranne le parole delle tue ricerche su Google e alcuni ID, come quello di un video YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un ID lungo e casuale, e tutto quello che viene dopo.
- Gli indirizzi con nome utente o password, le pagine di accesso, password, invito, reimpostazione, banca e pagamento, e gli indirizzi locali.
- Le pagine di fatturazione, fatture, pagamento e checkout di qualsiasi sito: viene registrato solo il sito, senza titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto quello che avviene mentre la cronologia è in pausa.

Questi filtri funzionano al meglio delle loro possibilità, ma potrebbero non rilevare qualcosa di privato. In tal caso, escludi il sito o rimuovi la pagina.

Vengono aggiunte anche le visite che il browser sincronizza dagli altri dispositivi, per esempio da Chrome sul telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite dagli altri dispositivi sincronizzati con questo browser** nelle impostazioni dell’estensione. Se due browser inviano la stessa visita, viene aggiunta una sola volta.

Quando ti connetti, vengono aggiunti prima gli ultimi 7 giorni di cronologia, poi le nuove visite ogni pochi minuti.

## Come le usa

Le visite e le ricerche forniscono contesto: compaiono nella ricerca, in Chiedi e in Parla, e da nessun’altra parte. Non generano mai attività o revisioni e nessun processo in background le legge.

Restano sulla tua Machine, protette, finché non le rimuovi: scegli **Rimuovi** nell’estensione oppure eliminale dalla cronologia del browser (vedi sotto). Se la tua Machine è ospitata, passano dai nostri server nell’UE.

La tua Machine le usa con il provider di IA che hai scelto solo quando fai una ricerca, usi Chiedi o Parla. Non vengono mai inviate al Graph condiviso del tuo team o a una Fleet di lavoro, alla tua famiglia o ai tuoi amici, né a un’IA connessa. Non sono incluse nell’esportazione della conoscenza né nel trasferimento a un’altra Machine: basta connettere l’estensione alla nuova Machine.

La cronologia di navigazione è Personale. Se navighi per lavoro, cambia la categoria in Lavoro nella relativa scheda.

## Cosa può fare

Niente nel browser. Legge solo la cronologia.

## Connettila

1. Installa l’estensione browser di The Machine per Chrome, Edge o Firefox (finché non sarà disponibile nello store, vedi «Prima che sia nello store» qui sotto). La prima pagina spiega cosa legge. Non legge nulla finché non dai il consenso; solo allora chiede al browser l’accesso alla cronologia.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia di navigazione. Vedrai l’indirizzo della tua Machine e un codice.
3. Inserisci l’indirizzo e il codice nell’estensione. Il codice è valido per 10 minuti e può essere usato una sola volta.

Prima della connessione, l’estensione mostra a quale Machine verrà inviata la cronologia. Ogni browser invia i dati a una sola Machine. Per cambiarla, disconnetti prima quella attuale.

Una Machine sul tuo computer richiede un indirizzo `https`. Quando ti connetti, l’estensione chiede l’autorizzazione per accedere a quell’indirizzo.

## Prima che sia nello store

Finché l’estensione non sarà disponibile nel Chrome Web Store, installala manualmente in Chrome o Edge:

1. Scarica `the-machine-browser-extension-<version>.zip` dall’ultima versione su [GitHub](https://github.com/Salesflare/TheMachine/releases) e decomprimilo.
2. Apri `chrome://extensions` (in Edge, `edge://extensions`) e attiva la modalità sviluppatore.
3. Fai clic su Carica non compattata e seleziona la cartella decompressa.

L’estensione non si aggiorna automaticamente, quindi passa alla versione dello store quando sarà disponibile. Firefox installa solo estensioni firmate, quindi lì è disponibile solo dallo store.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** esclude un sito da quel momento in poi. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite fatte mentre è in pausa non vengono mai inviate.

Quando elimini la cronologia nel browser, le stesse pagine vengono eliminate anche dalla tua Machine e non tornano, nemmeno dopo una nuova connessione. Le visite successive alla pagina vengono aggiunte. Se cancelli tutta la cronologia, viene cancellata anche lì.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, poi Cronologia di navigazione e scegli **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già inviati restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Se disconnetti Cronologia di navigazione dalla relativa scheda, vengono disconnessi tutti i browser. Lo stesso accade se ripristini la tua Machine da un backup: dovrai riconnettere ogni browser.
