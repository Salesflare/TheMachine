---
title: Cronologia di navigazione
area: connections
summary: The Machine per Chrome permette alla tua Machine di navigare in Chrome e di condividere le pagine che visiti come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: c80495f13e023e09
---
## Cosa legge

La cronologia di navigazione è facoltativa. Attiva **Condividi la cronologia di navigazione** nelle impostazioni dell’estensione per condividerla. A quel punto legge l’indirizzo e il titolo di ogni pagina che visiti, quando l’hai visitata e le parole delle tue ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e privata.
- Tutto ciò che segue un `?` nell’indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Le parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Gli indirizzi con nome utente o password, le pagine di accesso, password, invito, reimpostazione, banca e pagamento, e gli indirizzi locali.
- Le pagine di fatturazione, fattura, pagamento e checkout di qualsiasi sito: viene acquisito solo il sito, senza il titolo.
- I titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che visiti mentre la cronologia è in pausa.

Questi filtri fanno del loro meglio, ma potrebbero non rilevare qualcosa di privato. Se succede, escludi il sito o rimuovi la pagina.

Vengono acquisite anche le visite sincronizzate dal browser dagli altri tuoi dispositivi, per esempio da Chrome sul telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite sincronizzate da questo browser dagli altri miei dispositivi** nelle impostazioni dell’estensione. Se la stessa visita viene inviata da due browser, viene acquisita una sola volta.

Quando attivi la condivisione, vengono inviate prima le visite degli ultimi 7 giorni, poi quelle nuove ogni pochi minuti. Se la disattivi, l’estensione rinuncia all’accesso alla cronologia. Le visite fatte mentre era disattivata non vengono mai inviate.

## Come le usa

Le visite e le ricerche servono da contesto: compaiono nella ricerca, in Chiedi e Parla, e da nessun’altra parte. Non creano mai attività o revisioni, e nessun processo in background le legge.

Restano sulla tua Machine, protette, finché non le rimuovi: premi **Rimuovi** nell’estensione oppure eliminale dalla cronologia del browser (vedi sotto). Se hai una Machine ospitata, passano dai nostri server nell’UE.

Se un aggiornamento cambia il modo in cui la tua Machine ripulisce gli indirizzi, i browser dovranno connettersi di nuovo e invieranno ciò che conservano ancora, fino a 90 giorni. La cronologia che il browser non conserva più non può essere recuperata.

La tua Machine usa queste informazioni con il provider IA che hai scelto solo quando cerchi, usi Chiedi o Parla.

La cronologia che condividi resta sulla tua Machine. Quando la tua Machine naviga per un compito, ciò che legge sulle pagine viene inviato all’IA che esegue quel compito. Non viene mai inviata al Graph condiviso del tuo team o a una Fleet di lavoro, né alla tua famiglia o ai tuoi amici. Non viene inclusa nell’esportazione delle conoscenze o nel trasferimento a un’altra Machine: collega invece l’estensione alla nuova Machine.

La cronologia di navigazione è Personale. Se navighi per lavoro, cambia la categoria in Lavoro sulla relativa scheda.

## Cosa può fare

La tua Machine può navigare in Chrome per svolgere un compito, con il tuo accesso. Vedi **Navigazione con la tua Machine** qui sotto. La cronologia di navigazione, invece, si limita a leggere.

## Collegarla

1. Aggiungi [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Non è ancora disponibile nei componenti aggiuntivi di Firefox. La prima pagina spiega come funziona. Non si avvia nulla finché non dai il consenso.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia di navigazione. Vedrai l’indirizzo della tua Machine e un codice.
3. Nell’estensione, inserisci l’indirizzo e il codice. Il codice è valido per 10 minuti e si può usare una sola volta.
4. Per condividere anche la cronologia, attiva **Condividi la cronologia di navigazione** nelle impostazioni dell’estensione. A quel punto il browser ti chiede l’accesso alla cronologia.

Hai già condiviso la cronologia con l’estensione prima che si chiamasse The Machine for Chrome? L’aggiornamento ti chiederà una volta di accettare la nuova autorizzazione per la navigazione. Finché non la accetti nella pagina delle estensioni di Chrome, Chrome disattiva l’estensione. Non perdi nulla: quando sarà di nuovo attiva, invierà le visite fatte mentre era disattivata.

Per permettere anche alla tua Machine di navigare qui, premi **Rivedi** sul pulsante dell’estensione e dai il consenso. Se ti eri già connesso solo per condividere la cronologia, inserisci un nuovo codice dalle **Connessioni** nelle impostazioni dell’estensione. La navigazione usa una chiave separata: la chiave della cronologia non può attivarla.

Prima della connessione, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser invia i dati a una sola Machine. Per cambiarla, disconnettila prima.

Una Machine sul tuo computer deve avere un indirizzo `https`. Quando ti connetti, l’estensione chiede l’autorizzazione per accedere a quell’indirizzo.

L’hai caricata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo la versione dello store si aggiorna automaticamente. Poi associala di nuovo.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** esclude un sito da quel momento in poi. **Metti in pausa** interrompe la lettura finché non la riattivi. Le visite fatte durante la pausa non vengono mai inviate. Se la tua Machine è troppo vecchia per ricevere le rimozioni, nelle impostazioni compare «La tua Machine deve essere aggiornata». Le rimozioni verranno applicate quando sarà aggiornata.

Quando elimini una pagina dalla cronologia del browser, viene eliminata anche dalla tua Machine e non torna più, nemmeno dopo una nuova connessione. Una visita successiva alla pagina, invece, viene acquisita. Se cancelli tutta la cronologia, viene cancellata anche lì. La cancellazione di un intervallo di tempo non viene riportata completamente sulla tua Machine: Chrome segnala solo le pagine che non hanno più visite. Dopo aver cancellato un intervallo, usa **Elimina cronologia condivisa**.

Funziona quando **Condividi la cronologia di navigazione** è attivato: la tua Machine non riceve le eliminazioni fatte mentre è disattivato. Elimina la cronologia direttamente lì: apri **Connessioni**, poi Cronologia di navigazione e infine **Elimina cronologia condivisa**. Vengono eliminate tutte le visite condivise dai tuoi browser fino a quel momento e non si possono recuperare. Le visite successive continuano a essere acquisite.

## Navigazione con la tua Machine

Quando la tua Machine ha bisogno di un sito per un compito, può usare Chrome con il tuo accesso:

- La tua Machine può leggere le pagine nelle schede che apre e interagire con esse.
- Apre le proprie schede in una finestra e in un gruppo di schede chiamati **La tua Machine sta usando Chrome**. Usa solo quelle schede, mai le altre. Trascina una scheda fuori dal gruppo per riprenderne il controllo.
- Le pagine che apre non vengono condivise come cronologia. Se la condivisione della cronologia è attiva, vengono anche rimosse dalla cronologia di Chrome, a meno che tu non le abbia visitate anche personalmente.
- Ciò che vede nelle sue schede, come il testo delle pagine, i titoli, i messaggi e gli screenshot, viene inviato alla tua Machine per il compito e da lì al provider IA configurato per quel compito, anche se la condivisione della cronologia è disattivata. Gli indirizzi web nei dati del browser vengono abbreviati. Potrebbe trattarsi di qualsiasi informazione visibile nei tuoi account, come messaggi, dettagli sulla salute o dati finanziari.
- Nelle sue schede, i siti mantengono le autorizzazioni che hai già concesso in Chrome, per esempio per aprire file, usare la fotocamera o accedere alla tua posizione. La tua Machine non può usare il cookie store di Chrome, scegliere direttamente file sul computer o cambiare le impostazioni di Chrome. Le regole di approvazione sono le stesse del suo browser.
- Non può aprire pagine su questo computer o sulla tua rete, come quelle del router o di una stampante. Attiva **Siti privati** nelle impostazioni dell’estensione per consentirlo. Potrebbe comunque raggiungere i dispositivi della tua rete tramite nomi pubblici. Può anche leggere o usare i dati salvati dai siti e i processi in background già presenti in Chrome. Se Siti privati è disattivato, le sue schede non aprono WebSocket.
- L’accesso ai siti dell’estensione deve essere impostato su **Su tutti i siti** in Chrome. Se lo limiti, la navigazione si interrompe subito e le sue schede si chiudono finché non ripristini l’impostazione.
- Non può leggere o modificare gli appunti, nemmeno su un sito a cui hai dato l’autorizzazione.
- Mentre usa una scheda, Chrome mostra una barra con il messaggio che The Machine for Chrome ha avviato il debug del browser. È normale. Se chiudi la barra, interrompi la tua Machine.
- Il badge dell’estensione mostra ON. **Ferma** nel pulsante interrompe subito la navigazione: le sue schede si chiudono e il compito continua nel browser della tua Machine. **Consenti di navigare qui** la riattiva. Anche Disconnetti e Revoca chiudono le sue schede. Quando Chrome riavvia l’estensione, le sue schede si chiudono e il compito prosegue in una nuova finestra.
- La sua finestra contiene solo le sue schede. Qualsiasi altra scheda aperta lì si chiude subito. Trascina una scheda fuori dalla finestra per conservarla: la tua Machine non la userà più.
- **Naviga con** nell’estensione o sulla scheda: **Preferisco questo computer** usa Chrome quando è aperto. **Preferisco la mia Machine** usa il browser della tua Machine e ricorre a Chrome solo quando glielo chiedi. Se Google non accetta l’accesso della tua Machine, la finestra di accesso ti propone di provare con Chrome. Quando la tua Machine usa Chrome per un compito, anche le chat che navigano contemporaneamente usano Chrome.
- I passaggi di un compito indicano quando passa da un browser all’altro.

Funziona con Chrome, Edge, Brave e Arc, ma non con Firefox.

## Rimuovere un browser

Nella dashboard: apri **Connessioni**, poi Cronologia di navigazione e premi **Rimuovi** accanto al browser. Il browser smette subito di inviare dati. Quelli già acquisiti restano.

Nell’estensione, **Disconnetti** fa la stessa cosa dal browser. Se la tua Machine non è raggiungibile, l’estensione te lo segnala e riprova automaticamente. Se disconnetti Cronologia di navigazione dalla relativa scheda, vengono terminati tutti i browser. Succede anche quando ripristini la tua Machine da un backup: riconnetti ogni browser.
