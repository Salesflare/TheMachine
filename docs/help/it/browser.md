---
title: Cronologia del browser
area: connections
summary: Le pagine che visiti e le ricerche che fai su Google tramite l’estensione per browser di The Machine. Solo come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e35eb132cafc2148
---
## Cosa legge

L’indirizzo e il titolo di ogni pagina che visiti in un browser con l’estensione di The Machine, quando l’hai visitata e le parole che usi nelle ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che segue un `?` nell’indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Gli indirizzi con un nome utente o una password, le pagine di accesso, reimpostazione della password, invito, banca e pagamento, e gli indirizzi locali.
- Le pagine di fatturazione, fatture, pagamento e checkout di qualsiasi sito: viene registrato solo il sito, senza titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che fai mentre la cronologia è in pausa.

Questi filtri funzionano al meglio, ma potrebbero non rilevare alcuni contenuti privati. In quel caso, escludi il sito o rimuovi la pagina.

Vengono registrate anche le visite che il browser sincronizza dagli altri tuoi dispositivi, per esempio da Chrome sul telefono. Disattiva **Includi le visite dagli altri miei dispositivi sincronizzate da questo browser** nelle impostazioni dell’estensione per inviare solo le visite di questo browser. Se la stessa visita viene inviata da due dei tuoi browser, viene registrata una sola volta.

Quando ti connetti, vengono importati prima gli ultimi 7 giorni di cronologia, poi le nuove visite ogni pochi minuti.

## Come usa questi dati

Le visite e le ricerche forniscono contesto: compaiono nelle ricerche e nelle funzioni Chiedi e Parla, e in nessun altro posto. Non creano mai attività o revisioni e nessun processo in background le legge.

Vengono conservate sulla tua Machine, in forma sigillata, per un anno. Se usi una Machine ospitata, passano dai nostri server nell’UE.

La tua Machine le usa con il provider di IA che hai scelto solo quando fai ricerche o usi Chiedi o Parla. Non vengono mai inviate al Graph condiviso del tuo team o a una Fleet di lavoro, alla tua famiglia o ai tuoi amici, né a un’IA connessa. Non sono incluse nell’esportazione della Knowledge né nel trasferimento a un’altra Machine: connetti invece l’estensione alla nuova Machine.

La cronologia del browser è Personale. Se navighi per lavoro, cambia la categoria in Lavoro nella scheda.

## Cosa può fare

Niente nel browser. Legge solo la cronologia.

## Connetterla

1. Installa l’estensione per browser di The Machine in Chrome, Edge o Firefox. Finché non sarà disponibile nello store, consulta la sezione «Prima che sia disponibile nello store» qui sotto. Nella prima schermata viene spiegato cosa legge. Non legge nulla finché non dai il consenso; solo dopo chiede al browser l’accesso alla cronologia.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, e scegli Cronologia del browser. Vedrai l’indirizzo della tua Machine e un codice.
3. Inserisci l’indirizzo e il codice nell’estensione. Il codice è valido per 10 minuti e può essere usato una sola volta.

Prima di connettersi, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser può inviare i dati a una sola Machine. Per passare a un’altra, disconnetti prima quella attuale.

Una Machine sul tuo computer richiede un indirizzo `https`. Quando ti connetti, l’estensione chiede l’accesso a quell’indirizzo.

## Prima che sia disponibile nello store

Finché l’estensione non sarà nel Chrome Web Store, installala manualmente in Chrome o Edge:

1. Scarica `the-machine-browser-extension-<version>.zip` dall’ultima versione disponibile su [GitHub](https://github.com/Salesflare/TheMachine/releases) ed estrai i file.
2. Apri `chrome://extensions` (in Edge, `edge://extensions`) e attiva la modalità sviluppatore.
3. Fai clic su Carica estensione non pacchettizzata e seleziona la cartella estratta.

Non si aggiornerà automaticamente, quindi passa alla versione dello store quando sarà disponibile. Firefox installa solo estensioni firmate, quindi lì potrai installarla solo dallo store.

## Nell’estensione

Il pulsante dell’estensione mostra le ultime pagine inviate. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** impedisce da quel momento in poi l’invio dei dati del sito. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite effettuate durante la pausa non vengono mai inviate.

Quando elimini la cronologia nel browser, le stesse pagine vengono eliminate anche dalla tua Machine e non vengono mai ripristinate, nemmeno dopo una nuova connessione. Le visite successive alla stessa pagina vengono registrate. Se cancelli tutta la cronologia, viene cancellata anche lì.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, seleziona Cronologia del browser e fai clic su **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già importati restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Disconnettendo la Cronologia del browser dalla sua scheda, vengono disconnessi tutti i browser. Lo stesso succede quando ripristini la tua Machine da un backup: dovrai connettere di nuovo ogni browser.
