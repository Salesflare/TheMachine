---
title: Cronologia del browser
area: connections
summary: Le pagine che visiti e le ricerche che fai su Google tramite l’estensione per browser di The Machine. Solo come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: fd2806f76ccce09e
---
## Cosa legge

L’indirizzo e il titolo di ogni pagina che visiti con l’estensione di The Machine, quando l’hai visitata e le parole che cerchi su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che segue un `?` in un indirizzo, tranne i termini di ricerca su Google e alcuni ID, come quello di un video di YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Gli indirizzi con un nome utente o una password, le pagine di accesso, quelle per reimpostare la password, gli inviti, le pagine bancarie e di pagamento e gli indirizzi locali.
- Le pagine di fatturazione, fatture, pagamento e checkout di qualsiasi sito: viene registrato solo il sito, senza titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che visiti mentre la cronologia è in pausa.

Questi filtri funzionano al meglio, ma potrebbero non rilevare qualcosa di privato. In tal caso, escludi il sito o rimuovi la pagina.

Vengono registrate anche le visite sincronizzate dal browser dagli altri tuoi dispositivi, per esempio Chrome sul telefono. Nelle impostazioni dell’estensione, disattiva **Includi le visite sincronizzate da questo browser dagli altri miei dispositivi** per inviare solo quelle di questo browser. Se la stessa visita viene inviata da due browser, viene registrata una sola volta.

Quando colleghi l’estensione, vengono importati prima gli ultimi 7 giorni, poi le nuove visite ogni pochi minuti.

## Come vengono usati i dati

Le visite e le ricerche servono da contesto: compaiono nella ricerca, in Chiedi e in Parla, e da nessun’altra parte. Non creano mai attività o revisioni e nessun processo in background le legge.

Restano sulla tua Machine, protette, finché non le rimuovi: seleziona **Rimuovi** nell’estensione oppure cancellale dalla cronologia del browser (vedi sotto). Se usi una Machine ospitata, i dati passano dai nostri server nell’UE.

La tua Machine usa questi dati con il provider IA che hai scelto solo quando fai una ricerca, usi Chiedi o Parla. Non vengono mai inviati al Graph condiviso del tuo team, a una Fleet di lavoro, alla tua famiglia o ai tuoi amici, né a un’IA collegata. Non sono inclusi nell’esportazione di Knowledge né nel trasferimento a un’altra Machine: collega invece l’estensione alla nuova Machine.

La cronologia del browser è personale. Se la usi per lavoro, cambia la categoria in Lavoro nella relativa scheda.

## Cosa può fare

Niente nel browser: legge solo la cronologia.

## Come collegarla

1. Aggiungi [The Machine: Cronologia del browser](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Puoi installarla da lì anche su Edge, Brave e Arc. Non è ancora disponibile nei componenti aggiuntivi di Firefox. La prima schermata spiega cosa legge. Non legge nulla finché non dai il consenso; solo allora chiede al browser l’accesso alla cronologia.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia del browser. Vedrai l’indirizzo della tua Machine e un codice.
3. Inserisci l’indirizzo e il codice nell’estensione. Il codice è valido per 10 minuti e può essere usato una sola volta.

Prima del collegamento, l’estensione mostra a quale Machine verrà inviata la cronologia. Ogni browser invia i dati a una sola Machine. Per passare a un’altra, prima disconnetti il browser.

Una Machine installata sul tuo computer richiede un indirizzo `https`. Quando la colleghi, l’estensione chiede l’autorizzazione per accedere a quell’indirizzo.

L’hai caricata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo quest’ultima si aggiorna automaticamente. Poi collegala di nuovo.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** impedisce di inviare altre visite a quel sito. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite effettuate mentre è in pausa non vengono mai inviate.

Quando cancelli la cronologia nel browser, le stesse pagine vengono eliminate anche dalla tua Machine e non tornano più, nemmeno dopo averla collegata di nuovo. Le visite successive alla stessa pagina vengono registrate. Se cancelli tutta la cronologia, viene cancellata anche lì.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, seleziona Cronologia del browser e poi **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già importati restano.

Nell’estensione, **Disconnetti** fa la stessa cosa dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Disconnettere Cronologia del browser dalla relativa scheda scollega tutti i browser. Succede lo stesso se ripristini la tua Machine da un backup: dovrai collegare di nuovo ogni browser.
