---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto, dalla più vicina: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare qualcuno.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e73fb79d8a2d995
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazione funzionano allo stesso modo in tutte e tre le liste, e ognuna ha i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome o descrivi chi stai cercando, per esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona viene inserita quando ne viene riconosciuto il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome arriva; il nome usato dal servizio (LinkedIn, Slack) non viene mai usato come nome della persona.

## La pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

In alto trovi la foto, il nome, il titolo, l’organizzazione e il luogo della persona, oltre a una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente viene indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più lontani viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Più sotto:

- **Contatto**: i numeri di telefono e gli indirizzi email. Tocca un numero per chiamare o un indirizzo per scrivere, oppure seleziona **Copia**. Se ci sono più di tre numeri di telefono, **Mostra tutto** visualizza gli altri. Qui trovi anche il **Compleanno**, con la relativa fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo della persona per te, come contatto di Lavoro o Personale, e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: i file e i link che vi siete scambiati, oltre ai documenti e alle note della persona o che la riguardano, dal più recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** la apre in Slack oppure apre la tua conversazione Slack più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Non succederà**, e attività aperte con o che riguardano la persona; le attività che hai posticipato indicano quando torneranno), e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in Cc. Anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

Alcune brevi righe in cima alla pagina di una persona: decisioni, richieste, piani o promesse, con i nomi di tutti. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono omesse; se non c’è nulla di specifico da dire, non compare alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data e indicano il numero di messaggi. Tocca la data per aprirli.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** glielo restituisce.

La preparazione delle riunioni usa il riepilogo, ma solo le righe dal punto di vista dell’attività (Lavoro o Personale). Il riepilogo resta sulla tua Machine e non è visibile al team.

## Cronologia

Ogni pagina di una persona e di un’organizzazione ha una cronologia, dalla più recente: email, riunioni e i relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in alto, sotto **In arrivo**, dalla più vicina. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, una volta per persona. Quelle con note o una trascrizione mostrano **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono personali: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta va nella stessa chat su LinkedIn, WhatsApp, Slack e altri servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in alto e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono compressi in una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati appaiono come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarle anche sotto **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che tocchi viene evidenziato per un momento.

In Posta in arrivo su uno schermo ampio, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Più sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome (un canale Slack come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, seleziona una riga o toccala, oppure premi Invio, per aprire la conversazione nello stesso modo. Su uno schermo ampio l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, una riga in basso spiega il motivo.

In un [canale Slack o in un DM di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio nella conversazione oppure seleziona **Rispondi nel thread** su un messaggio. Una risposta a un messaggio nel thread resta nel thread. Chiudi la risposta nel thread con **×** per tornare alla conversazione. Dopo aver premuto **Invia**, il messaggio compare in fondo alla conversazione o nel thread.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non mostrano questi segni.

In Posta in arrivo affiancata, la conversazione email e la risposta sono centrate nel pannello della conversazione. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra, quindi non la troverai nel menu **⋮**. Una conversazione aperta in una finestra separata ha comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte di un indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quel nome.

Seleziona il nome o la foto di chi ha inviato un messaggio in chat, un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure una menzione @ che The Machine riconosce. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove eri rimasto.

Se non esiste un profilo, il nome apre un menu che mostra l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o Spazio sul nome, viene selezionata la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In alto compaiono la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in basso; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui l’hai aperto.

Una risposta email ha l’aspetto di quelle in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi permette di passare da una modalità all’altra. Se hai più di un indirizzo, scegli **Da**. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La tua firma e l’email citata, sotto **•••**, compaiono sotto il testo.

Tutti i destinatari restano inclusi, quanti che siano. Un’email può essere inviata al massimo a 500 persone: se sono di più, The Machine te lo segnala quando invii e l’email non parte.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I nomi sono su una riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra. Contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra intera.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e conserva il testo come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per alcuni secondi.

Sul telefono o dopo aver selezionato **Apri in una finestra separata**, l’oggetto e le prime parole dell’email a cui rispondi restano sopra il testo. Toccale per leggere l’intera email. La freccia indietro torna alla conversazione e conserva la bozza in fondo. Per eliminarla, seleziona **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat, la graffetta scompare mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi compare sotto. Un’email o una risposta Intercom accetta fino a cinque file e richiede del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Viene inviata come nuova email, non nella conversazione, con l’email e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la sua ×.

Premi il pulsante con la scintilla (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Sostituisce il testo che hai scritto; **Annulla** lo ripristina. Non viene inviato nulla finché non premi **Invia**. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** nell’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere ha **Info sulla conversazione** e **Apri in** in quel menu.

In Posta in arrivo e in una finestra di conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova lì. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proviene la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene la posizione di lettura.

Dopo aver premuto il pulsante, compare subito **Invio…**. La conversazione resta aperta e il messaggio compare in fondo. Seleziona **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova**. La risposta inviata resta nella conversazione anche prima della sincronizzazione dell’app.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta in **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo resta salvato per la prossima volta, in un’email con i destinatari, l’oggetto e il campo **Da** che hai modificato. Se non è stato possibile salvare una risposta dopo che hai cambiato conversazione, compare un avviso che indica che non è stata inviata. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività, così puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro Tipo, indicato nella pagina. Se hai scelto tu (**Modifica**), la tua scelta ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, e le persone che sono tue familiari o amiche (come una moglie o un padre), sono considerate personali, indipendentemente dall’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima a Persone, oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già qualcuno di simile, il modulo mostra prima quella persona, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ha ancora messaggi. Il suo primo messaggio verrà associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, titolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il ruolo della persona per te e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo aver unito due persone. **Salva** conserva le modifiche, **Annulla** le annulla.

Sul computer, se un nome lungo nell’intestazione di modifica non entra, viene troncato con i puntini di sospensione. Passaci sopra con il puntatore oppure guarda il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. **Modifica** elenca tutti i numeri di telefono presenti nella pagina della persona, indicando per ciascuno la fonte. Rimuoverne uno elimina solo quel numero; aggiungerne uno lascia invariati gli altri.

In **Contatto**, il link LinkedIn mostra il nome pubblico, se disponibile. Altrimenti è indicato come **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato; se puoi selezionare un dettaglio per vedere la fonte, un valore trovato che svuoti non ricompare. Se svuoti il nome, torna quello dei messaggi.

Per cambiare la foto, selezionala: **Carica un’immagine**, scegli una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e ingrandiscila o rimpiccioliscila con il cursore, la rotellina del mouse o un gesto a pizzico, finché l’intera foto non rientra. Le foto grandi scattate con il telefono vengono ridimensionate e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se sono la stessa persona e in cima a Persone viene indicato il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le riunisce, includendo messaggi, note, ruoli e progetti. **Non è la stessa** le mantiene separate. La tua scelta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che somiglia solo a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Inoltre, solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire persone con domini diversi, perché chiunque può usarlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto piccolo. Per un nome proprio da solo ("Sam" e "Sam Lee") serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando con domini diversi corrisponde solo il nome proprio, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata tramite una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona nella chat dice che è il suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono da lì. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono uniti automaticamente: vengono mostrati come coppia da controllare.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per unire due persone manualmente, apri la pagina di una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona unita, **Unita da** indica il motivo dell’unione e **Annulla** permette di separarle di nuovo: ognuna riavrà i numeri, le note e i dettagli che avevi inserito nella sua pagina.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona viene rimossa, insieme a ciò che la tua Machine sa di lei: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi due e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività dei compleanni di Facebook con il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a qualcuno viene respinta, il suo indirizzo mostra **Respinto** con la data, e viene mostrato prima un altro suo indirizzo. Se si conosce un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare.

Un’email conta come respinta quando il server di posta indica che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

Se un filtro nasconde una notifica di mancato recapito, l’email respinta viene comunque rilevata. La notifica resta fuori da Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi con la stessa casella di posta e uno viene respinto, una risposta successiva usa l’indirizzo funzionante e la relativa conversazione email. Anche se Persone non collega i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Ha lasciato un’organizzazione

La funzione è in prova, quindi potresti non vederla ancora. Quando una risposta automatica dice che una persona non lavora più lì, la sua pagina lo indica sotto il nome: **Ha lasciato Oak Ltd, ultimo giorno 12 Dec**. Seleziona la dicitura per vedere la fonte e leggere la risposta, oppure per indicare **Non corretto**. Se la risposta dice a chi scrivere al suo posto, il nome di quella persona compare come link accanto alla dicitura.

Un’email che stai per inviare a quell’indirizzo mostra la stessa dicitura: nell’attività, sopra l’email nella schermata di invio e in una risposta se la persona ha lasciato l’organizzazione dopo aver inviato quel messaggio. Puoi comunque inviarla. Una nuova bozza verrà indirizzata al nuovo indirizzo dopo che la persona ti avrà scritto da lì; una conversazione che hai già aperto manterrà il suo indirizzo.

Una vacanza o un congedo non conta e non crea mai un’attività. La dicitura scompare quando la persona scrive di nuovo da quell’indirizzo.

## Ruolo e foto

Alle persone con un indirizzo aziendale vengono associati un titolo professionale, una foto, un profilo LinkedIn e una città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, sotto Sicurezza: **Cerca i contatti di lavoro**.

Questa impostazione interrompe anche la lettura del sito web e la ricerca sul web prima di una prima riunione (vedi [Pronta per le tue riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, la pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le usa anche la preparazione delle riunioni, ma la descrizione solo se la persona non ha una biografia.

Le tue Connessioni si arricchiscono con le informazioni che hanno già letto: un titolo, un numero di telefono e il fuso orario da Slack; una biografia e un luogo da X; un titolo e una foto da LinkedIn; i titoli professionali da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il puntatore sopra la riga sotto il nome per vedere la fonte.

## Come fai a saperlo?

Seleziona un dettaglio nella pagina di una persona: nome, titolo, luogo, compleanno o indirizzo. Per un numero di telefono, un indirizzo email o un link, seleziona la parola che lo precede. Sul computer, una sottolineatura indica che puoi selezionarlo. Una riga indica da dove proviene, chi altro lo riporta e qual era il valore precedente.

**Tutte le fonti** elenca ogni valore una volta e indica chi lo riporta. **Leggi** apre il messaggio in cui è stato rilevato. Quando due fonti non concordano e non c’è modo di stabilire quale sia corretta, vengono mostrati entrambi i valori con la rispettiva fonte: seleziona quello corretto.

**Non corretto** rimuove definitivamente un valore, anche quando un’altra fonte lo ripete. Può comunque arrivare un nuovo valore, ma non un ruolo, un’organizzazione o un luogo precedente: seleziona **Modifica**, poi **Tutte le fonti**, per vederli. **Annulla** o l’inserimento manuale in **Modifica** lo ripristina. Funziona anche nella pagina di un’organizzazione.

La firma sotto le email inviate da una persona completa il suo titolo, i numeri di telefono, il sito web, LinkedIn e l’indirizzo. La tua Machine legge fino a 250 firme al mese, iniziando dalle persone che conosci meglio. Viene considerata la firma più recente e i dati inseriti da te hanno sempre la precedenza. Le informazioni condivise dai colleghi, come l’indirizzo dell’ufficio e il numero principale, compaiono nella pagina della loro organizzazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per servizio, solo per le persone già nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge, quando salvi, la foto del profilo di chi non ne ha una ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene condivisa insieme alla scheda della persona. Non vengono mai condivise le foto da Google Contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, corrispondono sempre a te, mai a una persona del tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e le relative fonti; puoi modificarli in **Impostazioni**, sotto Account. Per inviare il tuo contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Cosa rappresentano per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, per esempio un titolo. Il fatto che una persona dica di essere il tuo commercialista o cliente non basta: serve anche qualcosa dalla tua parte, come i tuoi messaggi o le riunioni con lei. Non serve che tu confermi. Se un ruolo non è corretto, puoi correggerlo con **Modifica** nella pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle tue modifiche.

Puoi trovare le persone anche con la ricerca e la chat: chiedi “cosa mi ha chiesto il mio commercialista?”. Se nessuno è ancora associato a quel ruolo, la Ricerca ti chiede chi è e conserva la tua scelta qui. Vedi [Fai una domanda](keyboard.md#ask-a-question).

## Cosa sa di una persona

I fatti che riguardano una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelli generali. **Aggiungi** permette di inserire un altro fatto con parole tue. Ogni fatto ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda** la persona lo rende di nuovo un fatto generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

Le correzioni restano. Sotto ogni fatto trovi la sua fonte: premi **Dalle tue note** per modificarlo.

L’ordinamento è in prova, quindi potresti non vederlo ancora. Salute e alimentazione vengono prima; il modo in cui scrivere alla persona ha un gruppo a sé, **Quando scrivi a**. Se due fatti non possono essere entrambi veri, il secondo compare sotto il primo: premi **Tieni il primo**, **Usa questo** oppure **Sono corretti entrambi**.

Un numero di conto bancario si trova sotto **Contatto**, alla voce **Banca**: vengono mostrate solo le ultime cifre e **Copia** copia il numero completo. Per togliere un numero sbagliato, seleziona **⋯**, **Rimuovi**.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile appena sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla subito: **Modifica**, **Rimuovi**, **Non riguarda** la persona o **Annulla** per ripristinare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** apre le altre.

Se la tua Machine ha aggiornato qualcuno oggi, nell’elenco Persone compare un piccolo punto e in cima all’elenco viene mostrato **4 persone aggiornate oggi**. Vedi [Il Graph](graph.md).

## Un’attività che riguarda una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che li riguarda. In un progetto, **Occupatene** affida l’intero progetto alla tua Machine come obiettivo da raggiungere (vedi [Obiettivi](dashboard.md)).
