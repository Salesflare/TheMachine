---
title: Cronologia del browser
area: connections
summary: The Machine per Chrome permette alla tua Machine di navigare in Chrome e di condividere le pagine che visiti come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 12ab71386ae6aa78
---
## Cosa legge

La cronologia del browser è facoltativa. Attiva **Condividi la cronologia del browser** nelle impostazioni dell’estensione per condividerla. L’estensione legge quindi l’indirizzo e il titolo di ogni pagina che visiti, quando l’hai visitata e le parole delle tue ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che viene dopo un `?` nell’indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Gli indirizzi con un nome utente o una password, le pagine di accesso, password, invito, reimpostazione, banca e pagamento, e gli indirizzi locali.
- Le pagine di fatturazione, fattura, pagamento e checkout di qualsiasi sito: viene aggiunto solo il sito, senza titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che visiti mentre la cronologia è in pausa.

Questi filtri funzionano al meglio, ma potrebbero non rilevare qualcosa di privato. Se succede, escludi il sito o rimuovi la pagina.

Vengono aggiunte anche le visite sincronizzate dal browser sugli altri tuoi dispositivi, per esempio Chrome sul telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite sincronizzate da questo browser sugli altri miei dispositivi** nelle impostazioni dell’estensione. Se la stessa visita viene inviata da due browser, viene aggiunta una sola volta.

Quando attivi la condivisione, vengono aggiunti prima gli ultimi 7 giorni, poi le nuove visite ogni pochi minuti. Quando la disattivi, l’estensione non ha più accesso alla cronologia. Non viene mai inviato nulla di ciò che visiti mentre è disattivata.

## Come vengono usate

Le visite e le ricerche fanno da contesto: compaiono nella ricerca, in Chiedi e Parla, e in nessun altro posto. Non creano mai attività o revisioni e nessun processo in background le legge.

Restano sulla tua Machine, protette, finché non le rimuovi: con **Rimuovi** nell’estensione oppure eliminandole dalla cronologia del browser (vedi sotto). Se la tua Machine è ospitata, passano dai nostri server nell’UE.

Se un aggiornamento modifica il modo in cui la tua Machine ripulisce gli indirizzi, i browser devono riconnettersi e inviare di nuovo ciò che conservano ancora (fino a 90 giorni). La cronologia che il browser non conserva più non può essere recuperata.

La tua Machine usa queste informazioni con il provider di IA che hai scelto solo quando cerchi, usi Chiedi o Parla.

La cronologia che condividi resta sulla tua Machine. Quando la tua Machine naviga per un compito, ciò che legge sulle pagine viene inviato all’IA che esegue quel compito. Queste informazioni non vengono mai inviate al Graph condiviso del tuo team, a una Fleet di lavoro, alla tua famiglia o ai tuoi amici. Non vengono incluse nell’esportazione della Knowledge né nel trasferimento a un’altra Machine: per continuare a condividerle, collega l’estensione alla nuova Machine.

La cronologia del browser è Personale. Se navighi per lavoro, cambia la categoria in Lavoro nella scheda.

## Cosa può fare

Per un compito, la tua Machine può navigare in Chrome, con la tua sessione aperta. Vedi **Navigare con la tua Machine** qui sotto. La cronologia del browser serve solo a leggere.

## Collegare il browser

1. Aggiungi [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Non è ancora disponibile su Firefox Add-ons. La prima pagina spiega come funziona. Non succede nulla finché non dai il consenso.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia del browser. Vedrai l’indirizzo della tua Machine e un codice.
3. Nell’estensione, inserisci l’indirizzo e il codice. Il codice è valido per 10 minuti e può essere usato una sola volta.
4. Per condividere anche la cronologia, attiva **Condividi la cronologia del browser** nelle impostazioni dell’estensione. A quel punto il browser ti chiederà di accedere alla cronologia.

Hai già condiviso la cronologia prima che l’estensione si chiamasse The Machine for Chrome? L’aggiornamento ti chiede una volta di accettare la nuova autorizzazione per la navigazione. Fino a quando non la accetti nella pagina delle estensioni di Chrome, Chrome terrà disattivata l’estensione. Non perdi nulla: quando sarà di nuovo attiva, invierà le visite effettuate mentre era disattivata.

Per permettere alla tua Machine di navigare anche qui, premi **Rivedi** sul pulsante dell’estensione e dai il consenso. Se ti eri già collegato solo per condividere la cronologia, inserisci un nuovo codice dalle **Connessioni** nelle impostazioni dell’estensione. La navigazione usa una chiave distinta: quella della cronologia non può attivarla.

Prima di collegarsi, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser può inviare i dati a una sola Machine. Per passare a un’altra, prima disconnetti quella attuale.

Una Machine sul tuo computer richiede un indirizzo `https`. Quando la colleghi, l’estensione chiede l’autorizzazione per accedere a quell’indirizzo.

Se l’hai caricata manualmente da un file zip prima che fosse disponibile nello store, rimuovi quella versione e installa quella dello store: solo la versione dello store si aggiorna automaticamente. Poi collegala di nuovo.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** esclude il sito da quel momento in poi. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite effettuate durante la pausa non vengono mai inviate. Se la tua Machine è troppo vecchia per rimuovere le pagine, nelle impostazioni appare il messaggio "La tua Machine deve essere aggiornata". Le pagine verranno rimosse quando sarà aggiornata.

Quando elimini una pagina dalla cronologia del browser, viene eliminata anche dalla tua Machine e non torna più, nemmeno dopo una nuova connessione. Se visiti di nuovo la pagina, verrà aggiunta. Anche cancellando tutta la cronologia, verrà cancellata anche lì. La cancellazione di un intervallo di tempo non si riflette completamente sulla tua Machine: Chrome segnala solo le pagine che non hanno più visite. Dopo aver cancellato un intervallo, usa **Elimina cronologia condivisa**.

Questa funzione è disponibile quando **Condividi la cronologia del browser** è attiva: se elimini la cronologia mentre è disattivata, la tua Machine non ne viene informata. Eliminala direttamente dalla tua Machine: apri **Connessioni**, seleziona Cronologia del browser e poi **Elimina cronologia condivisa**. Verrà eliminato tutto ciò che i tuoi browser hanno condiviso fino a quel momento e non potrà essere recuperato. Le visite successive verranno comunque aggiunte.

## Navigare con la tua Machine

Quando la tua Machine ha bisogno di un sito per un compito, può usare Chrome con la tua sessione aperta:

- La tua Machine può leggere le pagine nelle schede che apre e interagire con esse.
- Apre le proprie schede in una finestra e in un gruppo di schede chiamato **La tua Machine sta usando Chrome**. Usa solo quelle schede, mai le altre. Trascina una scheda fuori dal gruppo per riprenderne il controllo.
- Ciò che vede nelle sue schede, come il testo di una pagina, i titoli, i messaggi e gli screenshot, viene inviato alla tua Machine per il compito e da lì al provider di IA configurato per quel compito, anche se la condivisione della cronologia è disattivata. Gli indirizzi web nei dati del browser vengono abbreviati. Potrebbe trattarsi di qualsiasi informazione visibile nei tuoi account, come messaggi, dati sulla salute o dettagli finanziari.
- Nelle sue schede, i siti mantengono le autorizzazioni che hai già concesso in Chrome, per esempio per aprire file, usare la fotocamera o accedere alla posizione. La tua Machine non può usare l’archivio dei cookie di Chrome, selezionare file direttamente sul tuo computer o modificare le impostazioni di Chrome. Le regole di approvazione sono le stesse del suo browser.
- Non può aprire pagine sul computer o sulla rete locale, per esempio quelle del router o di una stampante. Attiva **Siti privati** nelle impostazioni dell’estensione per consentirlo. Potrebbe comunque raggiungere dispositivi sulla rete tramite nomi pubblici e potrebbe leggere o usare i dati salvati dai siti e i processi in background in Chrome. Se Siti privati è disattivato, le sue schede non aprono WebSocket.
- Per funzionare, l’accesso ai siti dell’estensione deve essere impostato su **Su tutti i siti** in Chrome. Se lo limiti, la navigazione si interrompe subito e le schede si chiudono finché non ripristini l’impostazione.
- Non può leggere o modificare gli appunti, nemmeno sui siti a cui hai dato il permesso.
- Mentre usa una scheda, Chrome mostra una barra con il messaggio che The Machine for Chrome ha avviato il debug del browser. È normale. Chiudi la barra per fermare la tua Machine.
- Il badge dell’estensione indica ON. **Ferma** sul pulsante interrompe subito la navigazione: le sue schede si chiudono e il compito continua nel browser della tua Machine. **Consenti di navigare qui** la riattiva. Anche disconnettendola o revocando l’autorizzazione, le sue schede si chiudono. Quando Chrome riavvia l’estensione, le schede si chiudono e il compito continua in una nuova finestra.
- La finestra contiene solo le sue schede. Qualsiasi altra scheda presente si chiude subito. Trascina una scheda fuori dalla finestra per conservarla: la tua Machine non la userà più.
- **Naviga con** nell’estensione o nella scheda: **Preferisco questo computer** usa Chrome ogni volta che è aperto. **Preferisco la mia Machine** usa il browser della tua Machine e ricorre a Chrome solo quando glielo chiedi. Se Google rifiuta l’accesso della tua Machine, la finestra di accesso offre la possibilità di provare con Chrome. Mentre usa Chrome per quel compito, anche le chat che navigano nello stesso momento usano Chrome.
- Nei passaggi di un compito viene indicato quando passa da un browser all’altro.

Funziona con Chrome, Edge, Brave e Arc, ma non con Firefox.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, seleziona Cronologia del browser e poi **Rimuovi** accanto al browser. Il browser smette subito di inviare dati. Quelli che ha già aggiunto restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Disconnettere Cronologia del browser dalla relativa scheda scollega tutti i browser. Succede lo stesso se ripristini la tua Machine da un backup: dovrai collegare di nuovo ogni browser.
