---
title: Cronologia del browser
area: connections
summary: The Machine per Chrome permette alla tua Machine di navigare in Chrome e di condividere le pagine che visiti come contesto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 75277f64ce968e87
---
## Cosa legge

La cronologia del browser è facoltativa. Per condividerla, attiva **Condividi cronologia del browser** nelle impostazioni dell’estensione. L’estensione leggerà l’indirizzo e il titolo di ogni pagina che visiti, quando l’hai visitata e le parole delle tue ricerche su Google. Non legge mai il contenuto delle pagine.

Esclude:

- Le finestre di navigazione in incognito e private.
- Tutto ciò che viene dopo `?` in un indirizzo, tranne le parole delle ricerche su Google e alcuni ID, come quello di un video di YouTube.
- Parti di un indirizzo che sembrano una chiave, un codice o un lungo ID casuale, e tutto ciò che viene dopo.
- Indirizzi con un nome utente o una password, pagine di accesso, password, invito, reimpostazione, banche e pagamenti, e indirizzi locali.
- Pagine di fatturazione, fatture, pagamento e checkout di qualsiasi sito: viene aggiunto solo il sito, senza titolo.
- Titoli che contengono un codice monouso.
- Le pagine della tua Machine.
- I siti che escludi e tutto ciò che visiti mentre la condivisione è in pausa.

Questi filtri fanno del loro meglio, ma potrebbero non individuare qualcosa di privato. Se succede, escludi il sito o rimuovi la pagina.

Vengono aggiunte anche le visite sincronizzate dal browser dagli altri tuoi dispositivi, come Chrome sul tuo telefono. Per inviare solo le visite di questo browser, disattiva **Includi le visite dagli altri dispositivi sincronizzate da questo browser** nelle impostazioni dell’estensione. Se la stessa visita viene inviata da due browser, viene aggiunta una sola volta.

Quando attivi la condivisione, vengono inviate prima le visite degli ultimi 7 giorni, poi le nuove visite ogni pochi minuti. Quando la disattivi, l’estensione rinuncia all’accesso alla cronologia. Non viene mai inviata alcuna visita effettuata mentre la condivisione era disattivata.

## Come usa la cronologia

Le visite e le ricerche non creano attività e non vengono incluse nelle revisioni.

Vengono conservate sulla tua Machine, protette, finché non le rimuovi: seleziona **Rimuovi** nell’estensione oppure eliminale dalla cronologia del browser (vedi sotto). Se usi una Machine ospitata, passano dai nostri server nell’UE.

Se un aggiornamento cambia il modo in cui la tua Machine ripulisce gli indirizzi, i browser dovranno riconnettersi e ciascuno invierà di nuovo ciò che conserva ancora, fino a 90 giorni. La cronologia che il browser non conserva più non può essere recuperata.

Quando cerchi, usi Chiedi o Parla, la tua Machine usa la cronologia condivisa con il provider IA che hai scelto. Dopo aver accettato l’informativa sulla privacy aggiornata nell’estensione del browser, può anche usare la cronologia pertinente per preparare attività in background. Se salti l’avviso, la condivisione continua.

Dopo aver accettato e condiviso la cronologia, la preparazione con la cronologia è attiva per impostazione predefinita. Per disattivarla, apri Cronologia del browser in **Connessioni** e disattiva **Usala per preparare le attività**. La modifica si applica al tentativo successivo, anche per le attività già in attesa o in fase di nuovo tentativo.

Per preparare un’attività possono essere usate solo le pagine e le ricerche pertinenti degli ultimi 30 giorni nell’area dell’attività. Non vengono incluse nelle revisioni né nelle bozze. Se rimuovi una pagina o elimini la cronologia condivisa, non verrà usata nel tentativo successivo.

La cronologia condivisa non viene mai aggiunta al Graph condiviso del tuo team, alle Fleet di lavoro o alle condivisioni con familiari e amici. Non viene inclusa nell’esportazione delle conoscenze. Quando la tua Machine naviga per un compito, ciò che legge sulle pagine viene inviato all’IA che svolge quel compito.

Se passi a una nuova Machine, le visite, le ricerche e gli abbinamenti con i browser salvate restano sulla vecchia. Le tue conversazioni e trascrizioni si trasferiscono e possono contenere tracce della navigazione precedente. Collega l’estensione alla nuova Machine.

La cronologia del browser è Personale. Se navighi per lavoro, cambia l’impostazione in Lavoro nella scheda.

## Cosa può fare

La tua Machine può navigare in Chrome per svolgere un compito, con il tuo accesso. Vedi **Navigare per la tua Machine** qui sotto. La cronologia del browser serve solo a leggere.

## Connetterla

1. Aggiungi [The Machine per Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Non è ancora disponibile su Firefox Add-ons. La prima pagina spiega come funziona. Non succede nulla finché non accetti.
2. Nella dashboard, apri **Connessioni**, poi **Altro** e scegli Cronologia del browser. Vedrai l’indirizzo della tua Machine e un codice.
3. Nell’estensione, inserisci l’indirizzo e il codice. Il codice è valido per 10 minuti e può essere usato una sola volta.
4. Per condividere anche la cronologia, attiva **Condividi cronologia del browser** nelle impostazioni dell’estensione. A quel punto il browser ti chiederà l’autorizzazione per accedere alla cronologia.

Hai condiviso la cronologia prima che l’estensione si chiamasse The Machine per Chrome? L’aggiornamento ti chiede una sola volta di accettare la nuova autorizzazione per la navigazione. Finché non l’accetti nella pagina delle estensioni di Chrome, Chrome manterrà l’estensione disattivata. Non perdi nulla: quando sarà di nuovo attiva, invierà le visite effettuate mentre era disattivata.

Per permettere alla tua Machine di navigare anche qui, premi **Rivedi** sul pulsante dell’estensione e accetta. Se l’avevi già connessa solo per la cronologia, inserisci un nuovo codice dalle **Connessioni** nelle impostazioni dell’estensione. La navigazione ha una chiave separata: la chiave della cronologia non può attivarla.

Prima della connessione, l’estensione mostra a quale Machine verrà inviata la cronologia. Un browser invia i dati a una sola Machine. Per cambiarla, disconnetti prima quella attuale.

Una Machine sul tuo computer deve avere un indirizzo `https`. Quando la connetti, l’estensione chiede l’autorizzazione per accedere a quell’indirizzo.

Hai caricato l’estensione manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo la versione dello store si aggiorna automaticamente. Poi abbinala di nuovo.

## Nell’estensione

Il pulsante dell’estensione mostra le pagine più recenti che ha inviato. **Rimuovi** elimina una pagina dalla tua Machine. **Escludi sito** interrompe la condivisione da quel sito e dai suoi sottodomini e rimuove tutte le visite e le ricerche condivise in precedenza, anche quelle che non compaiono più nell’elenco.

**Metti in pausa** interrompe la lettura finché non la riattivi. Le visite effettuate durante la pausa non vengono mai inviate. Mentre è connessa, l’estensione conserva le rimozioni che richiedono un aggiornamento della Machine.

Se ti disconnetti o ritiri l’autorizzazione prima che una Machine meno recente possa rimuovere un sito escluso, il browser si disconnette comunque. L’estensione ti avvisa se potrebbe esserci ancora della cronologia precedente. Per rimuoverla, apri Cronologia del browser in **Connessioni** e scegli **Elimina cronologia condivisa**. Verrà eliminata tutta la cronologia condivisa.

Quando elimini una pagina dalla cronologia del browser, viene eliminata anche dalla tua Machine e non torna più, nemmeno dopo una nuova connessione. Una visita successiva alla pagina viene invece aggiunta. Se cancelli tutta la cronologia, viene cancellata anche lì. Cancellare un intervallo di tempo non rimuove del tutto le visite dalla tua Machine: Chrome segnala solo le pagine che non hanno più visite. Dopo aver cancellato un intervallo, usa **Elimina cronologia condivisa**.

Funziona mentre **Condividi cronologia del browser** è attivo: la cronologia che elimini mentre è disattivato non viene rimossa dalla tua Machine. Eliminala da lì: apri **Connessioni**, poi Cronologia del browser e seleziona **Elimina cronologia condivisa**. Verrà eliminata tutta la cronologia condivisa dai tuoi browser fino a quel momento, che non potrà essere recuperata. Le visite successive verranno comunque aggiunte.

## Navigare per la tua Machine

Quando la tua Machine ha bisogno di un sito web per un compito, può usare Chrome con il tuo accesso:

- La tua Machine può leggere e usare le pagine nelle schede che apre.
- Apre schede proprie in una finestra e in un gruppo di schede chiamati **La tua Machine sta usando Chrome**. Usa solo quelle schede, mai le altre. Trascina una scheda fuori dal gruppo per riprenderne il controllo.
- Se Chrome non riesce a preparare una di quelle schede per una navigazione sicura, la scheda si chiude.
- Le pagine aperte non vengono condivise come cronologia. Quando la condivisione della cronologia è attiva, vengono anche rimosse dalla cronologia di Chrome, a meno che tu non le abbia visitate personalmente.
- Ciò che vede nelle sue schede, come il testo di una pagina, titoli, messaggi e schermate, viene inviato alla tua Machine per il compito e da lì al provider IA configurato per quel compito, anche se la condivisione della cronologia è disattivata. Gli indirizzi web nei dati del browser vengono abbreviati. Potrebbero essere inclusi tutti i contenuti mostrati dai tuoi account, come messaggi, informazioni sulla salute o dati finanziari.
- Nelle sue schede, i siti mantengono le autorizzazioni che hai già concesso loro in Chrome, per esempio l’accesso ai file che un sito può aprire, alla fotocamera o alla posizione. Non può usare l’archivio dei cookie di Chrome, scegliere direttamente file sul tuo computer né modificare le impostazioni di Chrome. Le regole di approvazione sono le stesse del suo browser.
- La tua Machine non apre mai pagine sul tuo computer o sulla tua rete domestica.
- Una richiesta a un nome pubblico può comunque raggiungere un dispositivo sulla tua rete prima che Chrome ne controlli l’indirizzo. I dati salvati da un sito e i processi in background in Chrome possono comunque essere letti o usati. Le schede della tua Machine non aprono connessioni WebSockets o WebTransport.
- In Chrome, l’accesso ai siti dell’estensione deve essere impostato su **Su tutti i siti**. Se lo limiti, la navigazione si interrompe subito e le schede si chiudono finché non ripristini l’impostazione.
- Non può leggere o modificare gli appunti, nemmeno su un sito a cui hai dato l’autorizzazione.
- Mentre usa una scheda, Chrome mostra una barra con il messaggio che The Machine per Chrome ha iniziato a eseguire il debug di questo browser. È normale. Chiudere la barra interrompe la tua Machine.
- Il badge dell’estensione mostra ON. **Ferma** nel pulsante interrompe subito la navigazione: le schede si chiudono e il compito continua nel browser della tua Machine. **Consenti di navigare qui** la riattiva. Anche Disconnetti e Ritira chiudono le sue schede. Quando Chrome riavvia l’estensione, le schede si chiudono e il compito prosegue in una nuova finestra.
- La finestra contiene solo le sue schede. Qualsiasi altra scheda si chiude subito. Trascina una scheda fuori dalla finestra per tenerla: la tua Machine non la userà più.
- **Naviga con** nell’estensione o nella scheda: **Preferisco questo computer** usa Chrome ogni volta che è aperto. **Preferisco la mia Machine** usa il browser della tua Machine e Chrome solo quando lo chiedi: se Google rifiuta l’accesso della tua Machine, la finestra di accesso offre la possibilità di provare con Chrome. Mentre Chrome viene usato per quel compito, anche le chat che navigano nello stesso momento usano Chrome.
- I passaggi di un compito indicano quando è passato da un browser all’altro.

Funziona in Chrome, Edge, Brave e Arc, ma non in Firefox.

## Rimuovere un browser

Nella dashboard: apri **Connessioni**, poi Cronologia del browser e seleziona **Rimuovi** accanto al browser. L’invio si interrompe subito. I dati già acquisiti restano.

Nell’estensione, **Disconnetti** fa lo stesso dal browser. Se non riesce a raggiungere la tua Machine, l’estensione te lo segnala e riprova automaticamente. Se disconnetti Cronologia del browser dalla relativa scheda, vengono disconnessi tutti i browser. Succede anche quando ripristini la tua Machine da un backup: dovrai riconnettere ogni browser.
