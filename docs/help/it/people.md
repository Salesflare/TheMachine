---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 04d108ab276957d6
---
Tutte le persone con cui sei in contatto, a partire dalle più vicine, dai tuoi messaggi e dalle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: con **Mostra come persona** aggiungi qualcuno all’elenco. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome o descrivi chi cerchi, per esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, servizio clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le scrivi.

Una persona appare nell’elenco quando viene rilevato il suo nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome viene rilevato. Non viene mai usato il nome del servizio (LinkedIn, Slack).

## La pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o **Calendario**, oppure **Persone** se l’hai aperta dall’elenco. Funziona allo stesso modo su computer e telefono.

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località della persona, oltre a una riga che riassume i tuoi contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente viene indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra per vedere la data esatta. Più sotto trovi:

- **Contatto**: i numeri di telefono e gli indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il rapporto che hai con la persona, se è un contatto di lavoro o personale, e la tua Fleet di famiglia o Fleet, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante di invito si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui è proprietaria o che ha modificato più di recente, dal più nuovo al meno recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre la persona in Slack o la conversazione più recente che avete avuto lì.
- Le **Persone** e i **Progetti** di cui fa parte, gli elementi **In sospeso tra voi** (promesse reciproche, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Succede anche se una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi poche righe su ciò che è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine riscrive il riepilogo quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito lo aggiorna una volta al giorno; entro poche ore quando cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono omesse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi di una stessa giornata condividono una data con il relativo conteggio e si aprono insieme.

Puoi **Modifica**re il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** lo ripristina.

La preparazione alle riunioni usa il riepilogo, ma solo le righe relative alla categoria dell’attività, Lavoro o Personale. Il riepilogo resta sulla tua Machine: il team non lo vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e i relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione trovi i partecipanti, ciascuno una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team**, sopra la Cronologia, aggiunge ciò che hanno condiviso i colleghi e indica chi ha condiviso ciascun elemento; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come conversazione, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività, con il campo per scrivere in basso. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto. Sotto trovi **Rispondi**, **Rispondi a tutti** e **Inoltra**. La risposta viene inviata in quella conversazione, con i campi **A** e **Oggetto** già compilati.

Nella conversazione email, l’oggetto appare grande in alto e ogni messaggio è mostrato in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono ridotti a una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati compaiono in schede che puoi aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi anche trovarla in **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che tocchi viene evidenziato brevemente.

In Posta in arrivo su uno schermo largo, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Più sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e a qualsiasi informazione che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome, per esempio un canale Slack come #nome. I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in basso trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione, oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando è noto il loro stato. Le altre app non mostrano questi segni.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono al centro del riquadro della conversazione. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e non compare nel menu **⋮**. Una conversazione aperta in una finestra separata ha comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima della @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per continuare a leggere da dove eri rimasto.

Se non c’è un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o la barra spaziatrice sul nome, viene selezionata la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è possibile raggiungerla, con **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona accanto all’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre vengono caricate le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per tornare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco nel punto in cui l’avevi lasciato.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere; il cursore è già nel campo di testo. L’icona prima dei nomi consente di passare da una modalità all’altra. Se hai più indirizzi, scegli **Da**. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere l’indirizzo o la × per rimuoverlo. La firma e l’email citata, dietro **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio; la conversazione resta sopra e accanto alla risposta compare la tua foto. I nomi sono su un’unica riga: fai clic per modificare i campi A, Cc e Ccn.

Il menu all’inizio consente di passare da Rispondi a Rispondi a tutti e Inoltra. Include anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con la possibilità di **Annulla** per qualche secondo.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, la freccia indietro ti riporta alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima alla risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; le altre chat permettono di inviare solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo.

WhatsApp consente di allegare un file per messaggio; il testo che scrivi viene inserito sotto. Un’email o una risposta Intercom può includere fino a cinque file e deve contenere del testo.

Premi **Inoltra** sotto la conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione, con l’email e i relativi allegati sotto il tuo testo. Per rimuovere un allegato, tocca la ×.

Premi l’icona scintilla (**Crea una bozza per me**) per generare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere, il menu contiene **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione è nella tua Posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene il punto in cui stavi leggendo.

Il pulsante mostra **Invio…** appena lo premi. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interromperlo](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione anche prima che l’app la sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la rimette **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che hai cambiato conversazione, compare un avviso. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se una risposta programmata con **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo dove The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, la famiglia e gli amici, e le persone per cui sei un familiare o un amico (una moglie, un padre), sono classificati come Personale, a prescindere dall’indirizzo da cui scrivono. Il team non vede i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima a Persone oppure **+** nella barra superiore sul telefono. Inserisci il nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la scheda esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato alla sua scheda.

## Modificare una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare il nome, il ruolo, l’organizzazione, la località, il profilo LinkedIn, i numeri di telefono, gli indirizzi email, il rapporto che hai con la persona e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Su computer, se il nome è troppo lungo per l’intestazione, viene abbreviato con i puntini di sospensione. Passaci sopra o controlla il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe per telefono ed email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link a LinkedIn mostra l’handle pubblico, se disponibile. Altrimenti compare **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche vengono mantenute anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascina la foto per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzico per rimpicciolirla finché non entra tutta nel riquadro. Le foto grandi scattate con il telefono vengono ridotte automaticamente e orientate correttamente. **Salva** applica subito la nuova foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due schede potrebbero appartenere alla stessa persona, nella pagina ti viene chiesto se si tratta della stessa persona. In cima a Persone compare anche il numero di possibili duplicati. **Rivedi** li apre sotto **Stessa persona?**. **Unisci** li riunisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** li mantiene separati. La tua scelta compare per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che assomiglia solo a uno che conosci, per esempio acme-corp.example rispetto a acmecorp.example, non viene mai proposta come stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire due persone di domini diversi, perché chiunque può inserirlo. Due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se conoscono le stesse persone o partecipano a un piccolo progetto. Per un nome proprio soltanto ("Sam" e "Sam Lee") serve un’ulteriore corrispondenza: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio tra domini diversi, per esempio "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio in una riunione creata da una chat, o se l’indirizzo appartiene a una persona che conoscevi già e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono uniti automaticamente: vengono mostrati come possibile corrispondenza.

**Unisci tutti** unisce tutte le coppie nell’elenco in una volta sola, tranne quelle che hai contrassegnato con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra persona. La pagina risultante indica il motivo dell’unione sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona viene rimossa insieme a ciò che la tua Machine sa su di lei: la scheda, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi due e le relative note.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook che riporta il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto**, con la data; se è noto un altro suo indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene consegnata.

Se un filtro nasconde una notifica di mancato recapito, l’email respinta viene comunque conteggiata. La notifica resta fuori da Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da una stessa casella usando due indirizzi e uno viene respinto, il messaggio successivo usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non collega i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare la ricerca, vai in **Impostazioni**, nella sezione Sicurezza, e disattiva **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

L’opzione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Pronto per le tue riunioni](calendar.md#ready-for-your-meetings)).

Quando trova informazioni, la pagina mostra anche la descrizione, da quanto tempo la persona ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione alle riunioni usa queste informazioni, ma mostra la descrizione solo se la persona non ha una biografia.

I tuoi contatti si arricchiscono anche con le informazioni già disponibili: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti WhatsApp e Telegram vengono acquisite tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una, quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene associata alla scheda condivisa della persona. Le foto da Google Contacts, WhatsApp, Telegram o Facebook, così come quelle che hai modificato o rimosso, non vengono condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai trattati come quelli di un’altra persona nel Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni ignorano la tua riga.

Su di te elenca i tuoi indirizzi e la relativa provenienza. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto che hai con una persona

I ruoli che la tua Machine individua nei messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. La persona che dice di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni con lei. Non serve che tu intervenga. Se il ruolo è sbagliato, **Modifica** nella sua pagina lo corregge, oppure puoi usare **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

Puoi cercare le persone e trovarle in chat anche in base al ruolo: chiedi, per esempio, “cosa mi ha chiesto il mio commercialista?”. Vedi [Fare una domanda](keyboard.md#ask-a-question).

## Cosa sa su una persona

I fatti relativi a una persona sono nella sua pagina, sotto **Informazioni note**; Apprendimento contiene quelli generali. **Aggiungi** ti permette di aggiungere un fatto con parole tue. Ogni fatto ha un menu:

- **Modifica** lo aggiorna direttamente.
- **Non riguarda** la persona lo trasforma di nuovo in un fatto generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione compressa subito sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo menu **⋯** ti permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Se la tua Machine ha aggiornato qualcuno oggi, nell’elenco Persone compare un piccolo punto accanto al nome e in cima all’elenco appare **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda. In un progetto, **Occupatene** affida l’intero progetto alla tua Machine come obiettivo da raggiungere (vedi [Obiettivi](dashboard.md)).
