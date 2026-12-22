---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: cca8b60acbaf0325
---
Le persone con cui sei in contatto, dalla più vicina in poi, nei messaggi e nelle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ma ognuno ha i suoi filtri: vedi [Graph](graph.md).

Cerca un nome o descrivi chi stai cercando, per esempio *avvocati a Londra*: vedi [Ricerca](graph.md#search).

Una casella condivisa (info@, servizio clienti o il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco quando ne conosci il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Il nome di un servizio (LinkedIn, Slack) non viene mai usato come nome della persona.

## La pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco. È lo stesso da computer e da telefono.

La pagina inizia con la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, poi una riga su come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente viene indicato con diciture come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Graph](graph.md#birthday).
- **Con te**: il ruolo che ha per te, il tipo di contatto (Lavoro o Personale) e la tua Fleet di famiglia o di lavoro, con **Vedi in Fleet**.
- **Network** (in **Con te**): se non viene trovata una Machine, puoi preparare un invito con **Invita su The Machine**. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: i documenti Google Docs e Word di cui è proprietaria o che ha modificato più di recente, dal più recente in poi. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre il suo profilo in Slack o la conversazione più recente che avete lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrispondono.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su ciò che è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine riscrive il riepilogo quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla prima ogni riga. Di solito lo aggiorna una volta al giorno, ma entro poche ore se cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono omesse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto una data, con il numero di messaggi, e si aprono insieme.

**Modifica** il riepilogo per scriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. Con **Lascia che lo scriva The Machine** puoi affidarle di nuovo il riepilogo.

Le preparazioni per le riunioni usano il riepilogo, ma solo le righe relative al tipo di attività, Lavoro o Personale. Il riepilogo resta sulla tua Machine e il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente in poi: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat su WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future vengono mostrate in cima, in **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre riunioni. Per ogni riunione sono indicate le persone presenti, una sola volta ciascuna. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**. Fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che le tue regole di condivisione consentono. Nella pagina, **Team** sopra la Cronologia aggiunge ciò che hanno condiviso i colleghi, indicando chi ha condiviso ogni elemento; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività. In basso trovi il campo di testo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto. Sotto trovi **Rispondi**, **Rispondi a tutti** e **Inoltra**. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è mostrato in grande in alto e ogni messaggio è una scheda, con il più recente in cima allo schermo. I messaggi precedenti sono ridotti a una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati vengono mostrati come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sui touchscreen, il controllo che premi si evidenzia brevemente.

In Posta in arrivo, sugli schermi larghi, le informazioni sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Le informazioni sulla conversazione mostrano con chi stai parlando, il numero o l’indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i rispettivi domini.

Le voci con un profilo nel Graph aprono la relativa pagina. Il pulsante Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Le informazioni sulla conversazione elencano prima le persone che hanno scritto, dalla più recente in poi, poi gli altri membri indicati dal servizio, in ordine alfabetico. Accanto a ogni messaggio compare la foto o l’iniziale del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprire la conversazione allo stesso modo. Sugli schermi larghi l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione, oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando se ne conosce lo stato. Le altre app non li mostrano.

Nella visualizzazione affiancata di Posta in arrivo, la conversazione email e la risposta sono al centro del riquadro della conversazione. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra, quindi non la trovi nel menu **⋮**. Se apri una conversazione in una finestra separata, trovi comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione email o in **Info sulla conversazione**, oppure su una menzione @ che The Machine riconosce. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere da dove avevi lasciato.

Se non esiste un profilo, facendo clic sul nome si apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale già esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o Spazio sul nome, il primo comando viene selezionato. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è raggiungibile, **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona accanto all’icona dell’app, il suo nome e l’app sotto. La conversazione riempie lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia Indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure la × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, vengono aggiunte sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio. La conversazione resta sopra e accanto alla risposta compare la tua foto. I destinatari sono mostrati su una riga: fai clic per modificare i campi A, Cc e Ccn.

Il menu all’inizio permette di passare tra Rispondi, Rispondi a tutti e Inoltra. Contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con la possibilità di premere **Annulla** per qualche secondo.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia Indietro torna alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: accanto al campo di WhatsApp o Intercom oppure in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat lascia spazio mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; le altre chat inviano solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi compare sotto. Le email e le risposte Intercom accettano fino a cinque file e richiedono del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi l’icona con le scintille (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere, il menu contiene **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova nella posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui avevi aperto la conversazione.

Se apri il profilo di una persona dalla conversazione, il pulsante Indietro ti riporta alla stessa conversazione e al punto in cui avevi lasciato la lettura.

Dopo aver premuto il pulsante, compare subito **Invio…**. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione anche prima che l’app la sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Se invii un sollecito, l’attività torna in **In attesa di altri**. Quando la tua Machine deve leggere l’esito della risposta, l’attività mostra che la risposta è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Se la risposta non è stata salvata dopo che sei passato a un’altra conversazione, compare un avviso che indica che non è stata inviata. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi altro messaggio che invii. Se una risposta con **Invia più tardi** o un inoltro è stata salvata ma non è stato possibile programmarne l’invio, resta in un’attività, così puoi inviarla da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, familiari e amici della tua famiglia, e i familiari o gli amici per te (come una moglie o un padre), sono classificati come Personale, qualunque sia l’indirizzo da cui scrivono. Il tuo team non può vedere i contatti personali.

## Aggiungi una persona

Scegli **Nuova persona** in cima a Persone oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella scheda. **Aggiungi** apre la nuova pagina.

Le persone che aggiungi restano nell’elenco anche se non hai ancora scambiato messaggi con loro. Il primo messaggio verrà collegato alla loro scheda.

## Modifica una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il ruolo che ha per te e il tipo di contatto, Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Sul computer, se il nome è troppo lungo per l’intestazione di modifica, viene abbreviato con i puntini di sospensione. Passaci sopra o controlla il campo **Nome** per vederlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe del telefono e dell’email lasciano spazio per il pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome pubblico del profilo, se disponibile. Altrimenti compare **Profilo LinkedIn**. In entrambi i casi si apre il profilo salvato.

Le modifiche restano anche quando i dati vengono cercati di nuovo, e dopo aver usato **Unisci** o **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, viene ripristinato quello dei messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e ingrandiscila con il cursore, la rotellina del mouse o un gesto di pizzicamento. Riducila finché l’intera immagine non rientra nel cerchio. Le foto grandi scattate con il telefono vengono ridotte automaticamente e orientate nel modo giusto. **Salva** aggiorna subito la foto ovunque. L’immagine resta sulla tua Machine.

## Unisci due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede di confermarlo e in cima a Persone viene indicato il numero di possibili doppioni. **Rivedi** apre le schede sotto **Stessa persona?**. **Unisci** le fonde, inclusi tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le lascia separate in modo definitivo. La risposta compare per un momento sulla coppia, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per collegare due domini, perché chiunque può usarlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto piccolo. Per un solo nome di battesimo ("Sam" e "Sam Lee") serve un altro riscontro, come la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome di battesimo tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome di battesimo con una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona nella chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai collegato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono collegati automaticamente: vengono proposti come dubbio da verificare.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, apri una delle loro pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita, sotto **Unita da**, trovi il motivo dell’unione e **Annulla** per separarle di nuovo.

## Elimina una persona definitivamente

Nella sua pagina, apri il menu ⋯, scegli **Elimina definitivamente…** e poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la scheda, gli indirizzi, i dati cercati automaticamente, i messaggi scambiati solo tra voi due e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. La persona non verrà aggiunta di nuovo, nemmeno con un’importazione o con un’attività sui compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione è irreversibile.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinta** con la data, e un altro suo indirizzo viene mostrato per primo. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico, la schermata di invio ti avvisa, ma puoi comunque procedere.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

Se un filtro nasconde un rapporto di mancato recapito, l’indirizzo viene comunque considerato respinto. Il rapporto non compare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi diversi usando la stessa casella e uno dei due viene respinto, il messaggio di follow-up usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non collega i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, LinkedIn e la città, come per i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare la ricerca, vai in **Impostazioni**, alla voce Sicurezza, e disattiva **Cerca i contatti di lavoro**.

Così viene disattivata anche la [ricerca web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa impostazione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca web (vedi [Pronto per le tue riunioni](calendar.md#ready-for-your-meetings)).

Quando trova queste informazioni, la pagina mostra anche la biografia, da quando la persona ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni usano queste informazioni e mostrano la biografia solo se la persona non ne ha una propria.

I contatti si arricchiscono anche con le informazioni già disponibili nelle app collegate: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; e la foto del contatto da Salesflare, se salvata lì. Passa il cursore sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone vengono aggiunte tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni da Facebook aggiunge la foto profilo di chi non ne ha una quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene condivisa insieme alla scheda della persona. Le foto da Contatti Google, WhatsApp, Telegram o Facebook e quelle che hai modificato o rimosso non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, appartengono sempre a te e non sono mai una persona nel Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Un’importazione esclude la riga che ti riguarda.

Su di te mostra i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, alla voce Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividere un contatto](share-contact.md).

## Il suo ruolo per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle parole che indicano il ruolo, per esempio una qualifica. Dire che una persona è la tua commercialista o cliente non basta: serve anche una conferma da parte tua, come messaggi o riunioni. Non serve aspettare che tu lo confermi. Se il ruolo è sbagliato, **Modifica** nella pagina della persona lo corregge, così come **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

I dati sulle persone si trovano nella loro pagina, sotto **Informazioni note**; Apprendimento contiene quelli generali. Con **Aggiungi** puoi aggiungere un altro dato usando parole tue. Ogni dato ha un menu:

- **Modifica** lo modifica direttamente.
- **Non riguarda** la persona lo rende di nuovo un dato generale, in **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiuso appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il menu **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Nell’elenco Persone, accanto a chi è stato aggiornato oggi dalla tua Machine compare un puntino. In cima all’elenco, **4 persone aggiornate oggi** indica chi è stato aggiornato. Vedi [Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda. In un progetto, **Occupatene** affida il progetto completo alla tua Machine come obiettivo su cui lavorare (vedi [Obiettivi](dashboard.md)).
