---
title: Cronologia di navigazione
area: connections
summary: The Machine per Chrome permette alla tua Machine di navigare in Chrome e di usare le pagine che visiti come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 94cd1becaf24d4f1
---
## Cosa legge

La cronologia di navigazione è facoltativa. Attiva **Condividi cronologia di navigazione** nelle impostazioni dell’estensione per condividerla. L’estensione legge l’indirizzo e il titolo di ogni pagina che visiti, quando l’hai visitata e le parole delle tue ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che segue un `?` nell’indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Gli indirizzi con nome utente o password, le pagine di accesso, password, invito e reimpostazione, le pagine bancarie e di pagamento e gli indirizzi locali.
- Le pagine di fatturazione, fattura, pagamento e checkout di qualsiasi sito: viene aggiunto solo il sito, senza titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che visiti mentre la condivisione è in pausa.

Questi filtri funzionano al meglio, ma potrebbero non rilevare qualcosa di privato. Se succede, escludi il sito o rimuovi la pagina.

Vengono aggiunte anche le visite sincronizzate dal browser sugli altri tuoi dispositivi, per esempio da Chrome sul telefono. Disattiva **Includi le visite sincronizzate da questo browser sugli altri miei dispositivi** nelle impostazioni dell’estensione per inviare solo le visite di questo browser. Se due browser inviano la stessa visita, viene aggiunta una sola volta.

Quando attivi la condivisione, vengono inviate prima le visite degli ultimi 7 giorni, poi le nuove visite ogni pochi minuti. Quando la disattivi, l’estensione rinuncia all’accesso alla cronologia. Non viene mai inviato nulla di ciò che hai visitato mentre era disattivata.

## Come le usa

Le visite e le ricerche non creano mai attività né vengono usate nelle revisioni.

Restano sulla tua Machine, protette, finché non le rimuovi: premi **Rimuovi** nell’estensione oppure eliminale dalla cronologia del browser (vedi sotto). Se usi una Machine ospitata, passano dai nostri server nell’UE.

Se un aggiornamento cambia il modo in cui la tua Machine ripulisce gli indirizzi, i browser dovranno riconnettersi e invieranno di nuovo ciò che conservano ancora, fino a 90 giorni. La cronologia che il browser non conserva più non può essere recuperata.

La tua Machine usa la cronologia condivisa con il fornitore di IA che hai scelto per Ricerca, Chiedi e Parla. Dopo che accetti l’informativa sulla privacy aggiornata nell’estensione, può anche usare la cronologia pertinente per preparare le attività in background. Se ignori l’avviso, la condivisione continua.

La preparazione con la cronologia è attiva per impostazione predefinita dopo che accetti e condividi. Per disattivarla, apri Cronologia del browser in **Connessioni** e spegni **Usala per preparare le attività**. Vale dal tentativo successivo, anche per le attività in attesa o riprovate.

Solo le pagine e le ricerche pertinenti degli ultimi 30 giorni nella stessa area aiutano a preparare l’attività. Non entrano in revisioni o bozze. Le pagine rimosse e la cronologia eliminata non vengono più usate dal tentativo successivo.

La cronologia non va al Graph condiviso del team, a una Fleet di lavoro o a familiari e amici. Non entra nell’esportazione della Knowledge. Quando la tua Machine naviga per un’attività, ciò che legge va all’IA che la esegue.

Se passi a una nuova Machine, le visite, le ricerche salvate e i collegamenti dei browser restano indietro. Conversazioni e trascrizioni ti seguono e possono contenere tracce di navigazione precedente. Collega l’estensione alla nuova Machine.

La cronologia di navigazione è Personale. Se navighi per lavoro, imposta la scheda su Lavoro.

## Cosa può fare

La tua Machine può navigare in Chrome per svolgere un compito, con il tuo accesso. Vedi **Navigazione per la tua Machine** qui sotto. La cronologia di navigazione, da sola, legge soltanto.

## Come collegarla

1. Aggiungi [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Anche Edge, Brave e Arc permettono di installarla da lì. Per ora non è disponibile nei componenti aggiuntivi di Firefox. Nella prima pagina trovi una spiegazione del suo funzionamento. Non succede nulla finché non dai il consenso.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia di navigazione. Vedrai l’indirizzo della tua Machine e un codice.
3. Inserisci l’indirizzo e il codice nell’estensione. Il codice è valido per 10 minuti e si può usare una sola volta.
4. Per condividere anche la cronologia, attiva **Condividi cronologia di navigazione** nelle impostazioni dell’estensione. A quel punto il browser chiederà l’accesso alla cronologia.

Hai già condiviso la cronologia prima che l’estensione si chiamasse The Machine for Chrome? Dopo l’aggiornamento ti verrà chiesto una volta di accettare il nuovo permesso per la navigazione. Finché non lo accetti nella pagina delle estensioni di Chrome, Chrome terrà disattivata l’estensione. Non perderai nulla: quando sarà di nuovo attiva, invierà le visite effettuate mentre era disattivata.

Per permettere anche alla tua Machine di navigare qui, premi **Rivedi** sul pulsante dell’estensione e dai il consenso. Se l’avevi già collegata solo per la cronologia, inserisci un nuovo codice dalle **Connessioni** nelle impostazioni dell’estensione. La navigazione usa una chiave separata: quella della cronologia non può attivarla.

Prima del collegamento, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser invia i dati a una sola Machine. Per passare a un’altra, disconnetti prima quella attuale.

Una Machine sul tuo computer ha bisogno di un indirizzo `https`. Quando ti colleghi, l’estensione chiede l’accesso a quell’indirizzo.

L’hai caricata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo la versione dello store si aggiorna automaticamente. Poi collegala di nuovo.

## Nell’estensione

Il pulsante dell’estensione mostra le ultime pagine inviate. **Rimuovi** ne elimina una dalla tua Machine. **Escludi sito** ferma la condivisione dal sito e dai sottodomini ed elimina tutte le visite e le ricerche già condivise, anche quelle non più nell’elenco.

**Metti in pausa** interrompe la lettura fino alla riattivazione. Le visite durante la pausa non vengono inviate. Se la Machine non supporta una rimozione, l’estensione la conserva fino all’aggiornamento.

Quando elimini una pagina dalla cronologia del browser, viene eliminata anche dalla tua Machine e non viene recuperata, nemmeno dopo una nuova connessione. Una visita successiva alla pagina, invece, viene aggiunta. Cancellando tutta la cronologia, la cancelli anche dalla tua Machine. La cancellazione di un intervallo di tempo non viene riportata completamente alla tua Machine: Chrome segnala solo le pagine senza visite residue. Dopo aver cancellato un intervallo, usa **Elimina cronologia condivisa**.

Funziona mentre **Condividi cronologia di navigazione** è attiva: le pagine che elimini mentre è disattivata non vengono rimosse dalla tua Machine. Eliminale direttamente da lì: apri **Connessioni**, seleziona Cronologia di navigazione e poi **Elimina cronologia condivisa**. Verrà eliminato tutto ciò che i tuoi browser hanno condiviso fino a quel momento e non sarà possibile recuperarlo. Le visite successive verranno comunque aggiunte.

## Navigazione per la tua Machine

Quando la tua Machine ha bisogno di un sito per svolgere un compito, può usare Chrome con il tuo accesso:

- La tua Machine può leggere le pagine nelle schede che apre e interagire con esse.
- Apre schede proprie, in una finestra e in un gruppo di schede chiamati **La tua Machine sta usando Chrome**. Usa solo quelle schede, mai le altre. Trascina una scheda fuori dal gruppo per riprenderne il controllo.
- Se Chrome non riesce a preparare una di quelle schede per una navigazione sicura, la scheda si chiude.
- Le pagine che apre non vengono condivise come parte della cronologia. Se la condivisione della cronologia è attiva, vengono anche rimosse dalla cronologia di Chrome, a meno che tu non le abbia visitate personalmente.
- Ciò che la tua Machine vede nelle schede, come il testo di una pagina, titoli, messaggi e schermate, viene inviato alla tua Machine per il compito e da lì al fornitore di IA configurato per quel compito, anche se la condivisione della cronologia è disattivata. Gli indirizzi web nei dati del browser vengono abbreviati. Potrebbero essere incluse informazioni mostrate dai tuoi account, come messaggi, dettagli sulla salute o dati finanziari.
- Nelle sue schede, i siti mantengono i permessi che hai già concesso in Chrome, come l’accesso ai file che un sito può aprire, alla fotocamera o alla posizione. La tua Machine non può usare i cookie di Chrome, scegliere file dal tuo computer né modificare le impostazioni di Chrome. Le sue regole di approvazione sono le stesse del suo browser.
- La tua Machine non apre mai pagine sul tuo computer o sulla tua rete domestica.
- Una richiesta a un nome pubblico può comunque raggiungere un dispositivo della tua rete prima che Chrome ne controlli l’indirizzo. I dati salvati dal sito e i processi in background in Chrome possono comunque essere letti o usati. Le schede della tua Machine non aprono connessioni WebSockets o WebTransport.
- Per funzionare, l’accesso ai siti dell’estensione deve essere impostato su **Su tutti i siti** in Chrome. Se lo limiti, la navigazione si interrompe subito e le schede si chiudono finché non ripristini l’impostazione.
- Non può leggere né modificare gli appunti, nemmeno su un sito a cui hai concesso l’accesso.
- Mentre usa una scheda, Chrome mostra una barra con il messaggio «The Machine for Chrome ha avviato il debug di questo browser». È normale. Chiudere la barra interrompe l’attività della tua Machine.
- Il badge dell’estensione mostra ON. **Ferma** nel pulsante dell’estensione interrompe subito la navigazione: le schede si chiudono e il compito continua nel browser della tua Machine. **Consenti la navigazione qui** la riattiva. Anche **Disconnetti** e **Ritira** chiudono le schede. Quando Chrome riavvia l’estensione, le schede si chiudono e il compito continua in una nuova finestra.
- La finestra contiene solo le schede della tua Machine. Qualsiasi altra scheda al suo interno si chiude subito. Trascina una scheda fuori dalla finestra per conservarla: la tua Machine non la userà più.
- **Naviga con** nell’estensione o sulla scheda: **Preferisco questo computer** usa Chrome ogni volta che è aperto. **Preferisco la mia Machine** usa il browser della tua Machine e ricorre a Chrome solo quando lo chiedi. Se Google rifiuta l’accesso della tua Machine, la finestra di accesso propone di riprovare in Chrome. Mentre Chrome viene usato per quel compito, anche le chat che navigano nello stesso momento usano Chrome.
- I passaggi del compito indicano quando passa da un browser all’altro.

Funziona con Chrome, Edge, Brave e Arc, ma non con Firefox.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, seleziona Cronologia di navigazione e premi **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già aggiunti restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Disconnettendo Cronologia di navigazione dalla sua scheda, si interrompono tutti i browser. Succede anche quando ripristini la tua Machine da un backup: dovrai collegare di nuovo ogni browser.
