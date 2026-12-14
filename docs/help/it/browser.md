---
title: Cronologia del browser
area: connections
summary: The Machine per Chrome permette alla tua Machine di navigare in Chrome e di usare le pagine che visiti come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 825b342f6bd1f8d1
---
## Cosa legge

La cronologia del browser è facoltativa. Per condividerla, attiva **Condividi cronologia del browser** nelle impostazioni dell'estensione. L'estensione legge l'indirizzo e il titolo di ogni pagina che visiti, quando l'hai visitata e le parole delle tue ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto quello che viene dopo `?` in un indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un ID casuale lungo, e tutto quello che viene dopo.
- Gli indirizzi con nome utente o password, e le pagine di accesso, password, invito, reimpostazione, banca e pagamento, oltre agli indirizzi locali.
- Le pagine di fatturazione, fatture, pagamento e checkout di qualsiasi sito: viene aggiunto solo il sito, senza titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto quello che avviene mentre la condivisione è in pausa.

Questi filtri fanno del loro meglio, ma potrebbero non rilevare qualcosa di privato. Se succede, escludi il sito o rimuovi la pagina.

Vengono aggiunte anche le visite sincronizzate dal browser dagli altri dispositivi, come Chrome sul telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite sincronizzate da questo browser dagli altri miei dispositivi** nelle impostazioni dell'estensione. Se due browser inviano la stessa visita, viene aggiunta una sola volta.

Quando attivi la condivisione, vengono inviate prima le visite degli ultimi 7 giorni, poi quelle nuove ogni pochi minuti. Quando la disattivi, l'estensione rinuncia all'accesso alla cronologia. Non invia mai le visite effettuate mentre era disattivata.

## Come le usa

Le visite e le ricerche forniscono contesto: compaiono nella ricerca, in Chiedi e in Parla, e da nessun'altra parte. Non creano mai attività o revisioni, e nessun processo in background le legge.

Restano sulla tua Machine, in forma cifrata, finché non le rimuovi: con **Rimuovi** nell'estensione oppure eliminandole dalla cronologia del browser (vedi sotto). Se la tua Machine è ospitata, passano dai nostri server nell'UE.

Se un aggiornamento modifica il modo in cui la tua Machine ripulisce gli indirizzi, i browser dovranno riconnettersi e invieranno di nuovo tutto quello che conservano, fino a 90 giorni di cronologia. Non è possibile recuperare la cronologia che il browser non conserva più.

La tua Machine usa queste informazioni con il provider IA che hai scelto solo quando fai una ricerca, usi Chiedi o Parla.

La cronologia che condividi resta sulla tua Machine. Quando la tua Machine naviga per un compito, invia all'IA che lo esegue i contenuti che legge sulle pagine. La cronologia non viene mai inviata al Graph condiviso del tuo team, a una Fleet di lavoro o ai tuoi familiari e amici. Non è inclusa nell'esportazione delle conoscenze né nel trasferimento a un'altra Machine: collega invece l'estensione alla nuova Machine.

La cronologia del browser è Personale. Se navighi per lavoro, imposta la relativa scheda su Lavoro.

## Cosa può fare

La tua Machine può navigare in Chrome per un compito, con la tua sessione aperta. Vedi **Navigazione per la tua Machine** qui sotto. La cronologia del browser serve solo a leggere.

## Collegala

1. Aggiungi [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Non è ancora disponibile su Firefox Add-ons. La prima pagina spiega come funziona. Non parte nulla finché non dai il tuo consenso.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia del browser. Vedrai l'indirizzo della tua Machine e un codice.
3. Inserisci l'indirizzo e il codice nell'estensione. Il codice è valido per 10 minuti e si può usare una sola volta.
4. Per condividere anche la cronologia, attiva **Condividi cronologia del browser** nelle impostazioni dell'estensione. A quel punto il browser ti chiederà l'accesso alla cronologia.

Avevi già condiviso la cronologia prima che l'estensione si chiamasse The Machine for Chrome? L'aggiornamento ti chiederà una volta di accettare la nuova autorizzazione per la navigazione. Finché non la accetti nella pagina delle estensioni di Chrome, Chrome terrà disattivata l'estensione. Non perderai nulla: quando la riattivi, invierà le visite effettuate mentre era disattivata.

Per permettere anche alla tua Machine di navigare in Chrome, premi **Rivedi** sul pulsante dell'estensione e dai il tuo consenso. Se l'avevi già collegata solo per la cronologia, inserisci un nuovo codice da **Connessioni** nelle impostazioni dell'estensione. La navigazione usa una chiave separata: quella della cronologia non può attivarla.

Prima di collegarsi, l'estensione mostra a quale Machine invierà la cronologia. Ogni browser può inviarla a una sola Machine. Per passare a un'altra, scollega prima quella attuale.

Una Machine sul tuo computer ha bisogno di un indirizzo `https`. Quando la colleghi, l'estensione ti chiederà l'accesso a quell'indirizzo.

Se l'hai caricata manualmente da un file zip prima che fosse disponibile nello store, rimuovi quella versione e installa quella dello store: solo quest'ultima si aggiorna automaticamente. Poi collegala di nuovo.

## Nell'estensione

Il pulsante dell'estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** esclude un sito da quel momento in poi. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite effettuate mentre è in pausa non vengono mai inviate. Se la tua Machine è troppo vecchia per rimuovere le pagine, nelle impostazioni vedrai «La tua Machine deve essere aggiornata». Le pagine verranno rimosse quando sarà aggiornata.

Quando elimini una pagina dalla cronologia del browser, viene eliminata anche dalla tua Machine e non torna più, nemmeno se ti colleghi di nuovo. Le visite successive alla pagina vengono aggiunte. Anche cancellando tutta la cronologia, questa viene eliminata dalla tua Machine. La cancellazione di un intervallo di tempo non basta: Chrome segnala solo le pagine che non hanno più visite. Dopo aver cancellato un intervallo, usa **Elimina cronologia condivisa**.

Questo funziona quando **Condividi cronologia del browser** è attivo. La cronologia eliminata mentre è disattivato non viene rimossa dalla tua Machine. Eliminala da lì: apri **Connessioni**, scegli Cronologia del browser e poi **Elimina cronologia condivisa**. Verrà eliminato tutto quello che i tuoi browser hanno condiviso fino a quel momento, e non potrai recuperarlo. Le visite successive verranno comunque aggiunte.

## Navigazione per la tua Machine

Quando la tua Machine ha bisogno di visitare un sito per un compito, può usare Chrome con la tua sessione aperta:

- La tua Machine può leggere e usare le pagine nelle schede che apre.
- Apre le sue schede in una finestra e in un gruppo di schede chiamato **La tua Machine sta usando Chrome**. Usa solo quelle schede, mai le altre. Se trascini una scheda fuori dal gruppo, torna a essere tua.
- Le pagine che apre non vengono condivise come cronologia. Se la condivisione della cronologia è attiva, vengono anche rimosse dalla cronologia di Chrome, a meno che tu non le abbia visitate.
- Quello che vede nelle schede, come il testo della pagina, i titoli, i messaggi e gli screenshot, viene inviato alla tua Machine per il compito e da lì al provider IA configurato per quel compito, anche se la condivisione della cronologia è disattivata. Gli indirizzi web nei dati del browser vengono abbreviati. Potrebbero includere qualsiasi informazione visibile nei tuoi account, come messaggi e dettagli sulla salute o sulle finanze.
- Nelle sue schede, i siti mantengono le autorizzazioni che hai già concesso in Chrome, per esempio l'accesso ai file che un sito può aprire, alla fotocamera o alla posizione. La tua Machine non può usare il cookie store di Chrome, scegliere direttamente i file sul computer o modificare le impostazioni di Chrome. Le sue regole di approvazione sono le stesse del suo browser.
- La tua Machine non apre mai pagine sul tuo computer o sulla rete domestica.
- Una richiesta a un nome pubblico può comunque raggiungere un dispositivo sulla tua rete prima che Chrome ne verifichi l'indirizzo. I dati salvati da un sito e i processi in background di Chrome possono ancora essere letti o usati. Le schede della tua Machine non aprono connessioni WebSockets o WebTransport.
- In Chrome, l'accesso ai siti dell'estensione deve essere impostato su **Su tutti i siti**. Se lo limiti, la navigazione si disattiva subito e le sue schede si chiudono finché non ripristini l'impostazione.
- La tua Machine non può leggere o modificare gli appunti, nemmeno su un sito a cui hai dato l'autorizzazione.
- Mentre usa una scheda, Chrome mostra una barra con il messaggio «The Machine for Chrome ha iniziato a eseguire il debug di questo browser». È normale. Se chiudi la barra, interrompi la tua Machine.
- Il badge dell'estensione mostra ON. **Ferma** sul pulsante dell'estensione interrompe subito la navigazione: le sue schede si chiudono e il compito continua nel browser della tua Machine. **Consenti la navigazione qui** la riattiva. Anche **Disconnetti** e **Revoca** chiudono le sue schede. Quando Chrome riavvia l'estensione, le schede si chiudono e il compito continua in una nuova finestra.
- La sua finestra contiene solo le sue schede. Qualsiasi altra scheda al suo interno viene chiusa subito. Se vuoi conservarne una, trascinala fuori dalla finestra: la tua Machine non la userà più.
- **Naviga con** nell'estensione o sulla scheda: **Preferisco questo computer** usa Chrome ogni volta che è aperto. **Preferisco la mia Machine** usa il browser della tua Machine e Chrome solo quando lo chiedi. Se Google non accetta l'accesso della tua Machine, la finestra di accesso ti propone di riprovare in Chrome. Mentre usa Chrome per quel compito, anche le chat che navigano nello stesso momento useranno Chrome.
- I passaggi del compito indicano quando passa da un browser all'altro.

Funziona con Chrome, Edge, Brave e Arc, ma non con Firefox.

## Rimuovere un browser

Nella dashboard, apri **Connessioni**, seleziona Cronologia del browser e poi **Rimuovi** accanto al browser. L'invio si interrompe subito. Quello che è già stato aggiunto resta.

Nell'estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l'estensione te lo segnala e riprova automaticamente. Scollegare Cronologia del browser dalla relativa scheda interrompe la connessione di tutti i browser. Succede anche se ripristini la tua Machine da un backup: dovrai collegare di nuovo ogni browser.
