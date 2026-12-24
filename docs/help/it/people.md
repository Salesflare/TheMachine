---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungerle, modificarle, unirle o eliminarle.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 3908f68c3b8eb6cb
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai messaggi e alle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, e ogni elenco ha i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome o descrivi la persona che cerchi, per esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla relativa organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco non appena ne viene trovato il nome. Una chat il cui mittente non ha ancora un nome rimane in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Non viene mai usato il nome del servizio (LinkedIn, Slack).

## Pagina di una persona

Il link in alto riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

In alto trovi la foto, il nome, il titolo, l’organizzazione e la località, più una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata la data. Passaci sopra per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il tipo di rapporto, contatto di Lavoro o Personale, e la tua Fleet di famiglia o Fleet, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per l’invito si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più nuovo al più vecchio. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre il suo profilo in Slack oppure la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio se un’email di lavoro include in CC il suo indirizzo personale. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

Alcune brevi righe in cima alla pagina di una persona: cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe non vengono incluse. Se non c’è nulla di specifico da dire, il riepilogo non compare. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

Con **Modifica** puoi riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il testo scritto da The Machine.

La preparazione delle riunioni lo usa, ma solo con le righe relative al contesto di quell’attività, Lavoro o Personale. Rimane sulla tua Machine; il team non può vederlo.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat su WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi ha partecipato, una sola volta per persona. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è in alto, ben visibile, e ogni messaggio è una scheda. Il più recente appare in cima allo schermo. I messaggi più vecchi sono ridotti a una riga: toccane uno per aprirlo. I messaggi non letti rimangono aperti. Nelle conversazioni lunghe sono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati appaiono come schede che puoi aprire o scaricare.

Tocca il nome, la foto o lo spazio vuoto nell’intestazione di una chat o email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che tocchi viene evidenziato per un istante.

In Posta in arrivo su uno schermo largo, le Info sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata a parte. Scorri verso il basso per vedere le sezioni successive.

Le Info sulla conversazione mostrano con chi è in corso la conversazione, il numero o l’indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci con un profilo Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e a tutte le informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto, per esempio un canale Slack come #nome. I gruppi WhatsApp e Telegram mostrano la loro foto, se disponibile. Le Info sulla conversazione elencano prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco rimane a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta alla conversazione con **×** per tornare al canale. Il messaggio compare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non mostrano questi segni.

Nella vista affiancata di Posta in arrivo, la conversazione email e la risposta sono al centro del riquadro. Se c’è spazio per tre colonne, **Info sulla conversazione** rimane visibile a destra e non la trovi nel menu **⋮**. Una conversazione aperta in una finestra separata ha comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è la parte dell’indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già presente un nome noto, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio di chat, su un nome nell’intestazione email o in **Info sulla conversazione**, oppure su una menzione @ che The Machine riconosce. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove l’avevi lasciata.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale già esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premi Invio o Spazio sul nome per spostare il focus sulla prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è raggiungibile, con **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto ci sono la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat rimangono sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata a parte. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di quelle di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore si trova nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure tocca × per rimuoverlo. La firma e l’email citata, dietro **•••**, vengono aggiunte sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione sopra e la tua foto accanto. I destinatari sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino lo elimina, con la possibilità di usare **Annulla** per alcuni secondi.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, sopra il testo rimangono l’oggetto e le prime parole dell’email a cui stai rispondendo. Toccale per leggere tutta l’email. La freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat viene spostata mentre scrivi. Puoi inviare file su WhatsApp, Intercom ed email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email o una risposta Intercom accetta fino a cinque file e richiede del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la sua ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere hanno **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra di una conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova lì. Si apre lo stesso messaggio. Il pulsante Indietro del browser riporta alla pagina da cui proviene la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene il punto in cui eri arrivato.

Appena premi il pulsante compare **Invio…**. La conversazione rimane aperta e il messaggio appare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interromperlo](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata rimane nella conversazione anche prima che l’app la sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se la risposta non è stata salvata dopo che sei passato a un’altra conversazione, compare un avviso. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi altro messaggio che invii. Se **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile inserirlo nella coda di invio, rimane in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, i tuoi familiari e amici, e le persone per cui sei una persona di famiglia o un’amicizia (una moglie, un padre), sono considerate personali, indipendentemente dall’indirizzo da cui scrivono. Il team non vede i contatti personali.

## Aggiungi una persona

**Nuova persona** in cima alla sezione Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già qualcuno che potrebbe corrispondere, viene mostrato per primo, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi rimane nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato alla sua pagina.

## Modifica una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, titolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note rimangono anche dopo le unioni. **Salva** conserva le modifiche, mentre **Annulla** mantiene i dati precedenti.

Sul computer, se un nome lungo non entra nell’intestazione di modifica, viene troncato con i puntini di sospensione. Passaci sopra oppure controlla il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe per telefono ed email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome pubblico, se disponibile. Altrimenti viene mostrato **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche rimangono anche quando i dati vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, una foto trovata per la persona o **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzico per ingrandirla o rimpicciolirla finché non è tutta visibile. Le foto grandi del telefono vengono ridotte e orientate correttamente. **Salva** aggiorna la foto ovunque. Rimane sulla tua Machine.

## Unisci due persone

Quando due persone potrebbero essere la stessa, la pagina chiede se si tratta della stessa persona e in cima a Persone viene indicato il numero di possibili duplicati. **Rivedi** li apre sotto **Stessa persona?**. **Unisci** li collega, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** li mantiene separati definitivamente. La tua risposta viene mostrata per un momento sulla coppia, poi questa scompare dall’elenco. L’elenco scompare quando non rimane più nulla da chiedere.

Una persona con un indirizzo che somiglia soltanto a quello di qualcuno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per collegare due persone su domini diversi, perché chiunque può inserirlo: due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di piccole dimensioni. Per collegare un nome proprio da solo ("Sam" e "Sam Lee") serve un’ulteriore corrispondenza, come la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio su domini diversi, per esempio "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata tramite una chat, oppure l’indirizzo appartiene a qualcuno che conoscevi già e solo la persona in chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre link per verificare.

Un indirizzo condiviso, come info@ o quello di una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono associati automaticamente: vengono mostrati come possibili corrispondenze.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per unire due persone manualmente, apri una delle pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra persona. Nella pagina risultante, sotto **Unita da**, trovi il motivo dell’unione e **Annulla** per separarle di nuovo.

## Elimina definitivamente una persona

Nella sua pagina, apri il menu ⋯, scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano rimangono, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività di compleanno Facebook con il suo nome o indirizzo. Non puoi annullare questa operazione.

## Email non recapitata

Quando un’email inviata a una persona non viene recapitata, il relativo indirizzo mostra **Non recapitata** con la data e gli viene preferito un suo altro indirizzo. Se è noto un altro indirizzo, le nuove bozze non vengono inviate a quello che non funziona. Se è l’unico, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta indica che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Viene cancellato quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

Se un filtro nasconde una notifica di mancato recapito, l’errore viene comunque registrato. La notifica non compare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da una stessa casella usando due indirizzi e uno dei due non funziona, il messaggio di risposta usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non collega gli indirizzi, [un nuovo invio può indicarti quale indirizzo usare](follow-ups.md).

## Titolo professionale e foto

Le persone con un indirizzo aziendale ricevono un titolo professionale, una foto, un profilo LinkedIn e una città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve l’hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni, la pagina mostra anche la descrizione, da quanto tempo la persona ricopre il ruolo attuale e i due ruoli precedenti. Queste informazioni vengono usate anche per la preparazione; la descrizione viene inclusa solo se la persona non ha una propria biografia.

Le informazioni sui tuoi contatti si arricchiscono con quelle già disponibili: titolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; titoli professionali da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se è salvata lì. Passa sopra la riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti di WhatsApp e Telegram arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni Facebook aggiunge, quando la salvi, la foto del profilo di una persona che non ne ha una ([Routine](routines.md)). Le foto rimangono sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto professionale viene inclusa nella scheda condivisa della persona. Non vengono condivise foto da Google Contacts, WhatsApp, Telegram o Facebook, né foto che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, appartengono sempre a te e mai a una persona nel Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; un’importazione salta la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la relativa provenienza. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto ha con te

I ruoli che la tua Machine legge nei messaggi compaiono nella pagina della persona, sotto **Per te**, con le sole parole che indicano il ruolo, per esempio un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni che avete avuto. Non deve aspettare una tua conferma. Se il ruolo è sbagliato, correggilo con **Modifica** nella pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

Puoi trovare persone anche cercandole o chattando con la tua assistente: chiedi “cosa ha chiesto il mio commercialista?”. Se nessuno ha ancora quel ruolo, la ricerca ti chiede chi intendi e la tua scelta viene salvata qui. Vedi [Fai una domanda](keyboard.md#ask-a-question).

## Cosa sa di una persona

I fatti che riguardano una persona si trovano nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento contiene quelli generali. Con **Aggiungi** puoi aggiungere un fatto con parole tue. Ogni fatto ha un menu:

- **Modifica** lo modifica direttamente.
- **Non riguarda** la persona lo riporta tra i fatti generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiuso appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un aggiornamento di progetto. Ogni riga mostra la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il menu **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco, **4 persone aggiornate oggi** indica quali sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda. In un progetto, **Occupatene** lo trasforma in un obiettivo completo a cui lavora la tua Machine (vedi [Obiettivi](dashboard.md)).
