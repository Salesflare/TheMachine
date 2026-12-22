---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: c11e0c4a3308126f
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, a partire dai tuoi messaggi e dalle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ciascuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco quando ne viene rilevato il nome. Una chat il cui mittente non ha ancora un nome resta in **Posta in arrivo** e viene aggiunta a **Persone** quando il nome è disponibile; non si usa mai il nome del servizio (LinkedIn, Slack).

## Pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o **Calendario**, oppure **Persone** se l’hai aperta dall’elenco Persone. Il link è lo stesso sul computer e sul telefono.

In cima trovi la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, oltre a una riga che indica come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che rapporto avete, se è un contatto di lavoro o personale, e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non trovi una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui la persona è proprietaria o che ha modificato per ultima, dal più recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri canali in cui parli con la persona. **Slack** apre il suo profilo in Slack o la conversazione più recente che avete su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse da entrambe le parti, con **Fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro con il suo indirizzo in Cc. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e corrispondono l’azienda o il cognome.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, apri **Aiuto** e poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che indicano cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono omesse; se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

Usa **Modifica** per scriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il testo scritto da The Machine.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative all’ambito dell’attività, Lavoro o Personale. Resta sulla tua Machine; il tuo team non la vede.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica le voci meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina; **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, una sola volta ciascuna. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**; fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team** sopra la Cronologia mostra anche i contenuti condivisi dai colleghi, con l’indicazione di chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre direttamente dalla cronologia, dalla Ricerca, da **Posta in arrivo** o da un’attività. In basso trovi il campo di testo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è in evidenza in alto e ogni messaggio appare in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono ridotti a una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati appaiono in schede che puoi aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovare la stessa opzione anche in **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che tocchi viene evidenziato brevemente.

In **Posta in arrivo**, sugli schermi larghi, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (con **Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci collegate a un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e a tutte le informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack appare come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali di chi l’ha inviato.

In **Posta in arrivo**, fai clic o tocca una riga, oppure selezionala e premi Invio, per aprirla allo stesso modo. Sugli schermi larghi, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, una riga in basso spiega il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando lo stato è noto. Le altre app non mostrano questi segni.

Nella vista affiancata di **Posta in arrivo**, la conversazione email e la risposta sono al centro del riquadro della conversazione. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e non la trovi nel menu **⋮**. Una conversazione aperta in una finestra separata ha comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è la parte dell’indirizzo email prima di @, **Posta in arrivo**, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o il Graph contiene un nome noto, viene mostrato quel nome.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ che The Machine riconosce. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere da dove avevi lasciato.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione esistente a due nella stessa account, anche se non compare nell’elenco attuale di **Posta in arrivo**. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o Spazio sul nome, il focus passa alla prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento…; se non è possibile raggiungerla, appare **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto compaiono la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, l’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre vengono caricate le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui l’hai aperto.

Una risposta email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona prima dei nomi permette di scegliere tra le tre opzioni. Se hai più di un indirizzo, scegli **Da**. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I destinatari sono su un’unica riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra; contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per alcuni secondi.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia indietro ti riporta alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** nel menu ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat lascia spazio al testo mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; nelle altre chat puoi inviare solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo.

WhatsApp permette di inviare un solo file per messaggio; il testo che scrivi viene aggiunto sotto. Un’email o una risposta Intercom può includere fino a cinque file e deve contenere del testo.

Premi **Inoltra** sotto la conversazione email per inviarla a qualcun altro. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi l’icona con le stelle (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non verrà inviata finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere ha le opzioni **Info sulla conversazione** e **Apri in**.

In **Posta in arrivo** e nella finestra della conversazione, **Info sulla conversazione** è contrassegnata da una i cerchiata. Fuori da **Posta in arrivo**, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova lì. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proviene la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene il punto in cui eri arrivato.

Dopo aver premuto il pulsante, compare subito **Invio…**. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interromperlo](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova**. La risposta inviata resta nella conversazione anche prima che l’app completi la sincronizzazione.

Se apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta in **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che sei passato a un’altra conversazione, compare un avviso che indica che non è stata inviata. Apri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se un messaggio programmato con **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, i membri della tua famiglia e i tuoi amici, così come le persone per cui sei un familiare o un amico (una moglie, un padre), sono contatti personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Scegli **Nuova persona** in cima a Persone oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato al profilo.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il rapporto che avete e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Sul computer, se il nome è troppo lungo per l’intestazione di modifica, alla fine compare un’ellissi. Passaci sopra il puntatore o controlla il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe di telefono ed email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome utente pubblico, se disponibile. Altrimenti appare **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dati della persona vengono cercati di nuovo, e non si perdono con **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se elimini il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, fai clic sull’immagine: scegli **Carica un’immagine**, selezionane una trovata per la persona oppure scegli **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e ingrandiscila o rimpiccioliscila con il cursore, la rotellina del mouse o un gesto di pizzico, finché l’intera immagine rientra. Le foto grandi del telefono vengono ridimensionate e ruotate correttamente. **Salva** aggiorna subito la foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e in cima a Persone viene indicato il numero di possibili doppioni. **Rivedi** mostra le coppie sotto **Stessa persona?**. **Unisci** le collega, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La risposta resta visibile sulla coppia per qualche istante, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per collegare persone di domini diversi, perché chiunque può inserirlo: due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per un solo nome proprio ("Sam" e "Sam Lee") serve un’ulteriore corrispondenza: stessa azienda, numero di telefono o profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se tra domini diversi corrisponde solo il nome proprio, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata in una riunione organizzata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona nella chat sostiene che sia suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o quello di una mailing list, non viene mai associato alle persone che scrivono da lì. Un contatto di lavoro esterno alla tua azienda e una persona con cui chatti a livello personale, se hanno in comune solo il nome, non vengono collegati automaticamente: vengono proposti per una verifica.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per unire due persone manualmente, apri una delle due pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita trovi il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: il profilo, gli indirizzi, i dati trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto** con la data e viene mostrato prima un altro suo indirizzo. Se è noto un altro indirizzo, le nuove bozze non vengono mai inviate a quello respinto. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene cancellato quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene consegnata.

Se un filtro nasconde una notifica di mancata consegna, l’indirizzo viene comunque contrassegnato come respinto. La notifica non compare in **Posta in arrivo** e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi usando la stessa casella di posta e un messaggio viene respinto, il follow-up usa l’indirizzo funzionante e la relativa conversazione email. Anche se Persone non collega i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Per le persone con un indirizzo aziendale, puoi trovare il ruolo, la foto, il profilo LinkedIn e la città, cercati come i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per le foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

In questo modo interrompi anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

L’interruttore disattiva anche la lettura dei siti web prima di una prima riunione e la ricerca sul web (vedi [Pronti per le riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni, la pagina mostra anche la descrizione della persona, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni usa queste informazioni; la descrizione viene usata solo se la persona non ha una biografia.

Le informazioni sui tuoi contatti si arricchiscono anche grazie ai dati già disponibili: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Google Contacts e Salesflare; e la foto del contatto da Salesflare, se è salvata nel servizio stesso. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti WhatsApp e Telegram vengono recuperate tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono lo stesso limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di chi non ne ha una quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene condivisa insieme al profilo della persona. Le foto da Google Contacts, WhatsApp, Telegram o Facebook, e quelle che hai modificato o rimosso, non vengono condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai trattati come persone del Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e indica la provenienza di ciascuno; per modificarli, vai in **Impostazioni**, nella sezione Account. Per condividere i tuoi recapiti con un collega o un amico, scegli **Condividi il mio contatto**. Vedi [Condividere un contatto](share-contact.md).

## Che rapporto avete

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, per esempio un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non serve che tu lo confermi esplicitamente. Se un ruolo è sbagliato, correggilo con **Modifica** nella pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

I fatti su una persona si trovano nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento raccoglie quelli generali. **Aggiungi** permette di inserire un altro fatto con parole tue. Ogni fatto ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda** la persona e lo riporta tra i fatti generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un aggiornamento del progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, puoi correggerla direttamente con **⋯**: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto allo stato precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine ha un puntino nell’elenco Persone; in cima all’elenco, **4 persone aggiornate oggi** indica quali sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda. In un progetto, **Occupatene** affida l’intero progetto alla tua Machine come obiettivo su cui lavorare (vedi [Obiettivi](dashboard.md)).
