---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungerle, modificarle, unirle o eliminarle.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: eb342b5dd8aba342
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai messaggi e alle riunioni. Newsletter, ricevute e altre comunicazioni automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ma ognuno ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco quando arriva il suo nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome diventa disponibile. Non viene mai usato il nome del servizio, come LinkedIn o Slack.

## La pagina di una persona

Usa **‹ Posta in arrivo** per tornare alla conversazione da cui hai aperto la pagina. Altrimenti, **‹ Persone** ti riporta all’elenco delle persone. Lo stesso link compare su computer e telefono.

In cima trovi la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, oltre a una riga che riassume i vostri contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più lontani compare la data. Passaci sopra il cursore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un dato per chiamare o scrivere, oppure **Copia** per copiarlo. Qui compare anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il rapporto che hai con la persona, il tipo di contatto, Lavoro o Personale, e la tua Fleet di famiglia o Fleet, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante d’invito si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più recente al meno recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con la persona. **Slack** la apre in Slack o apre la conversazione Slack più recente con lei.
- Persone e progetti di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completato** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio se un’email di lavoro include il suo indirizzo in CC. Oppure se la persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi poche righe su ciò che è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore se cambia qualcosa, come una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono tralasciate; se non c’è niente di specifico da dire, il riepilogo non compare. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data e mostrano il numero di messaggi. Si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** lo ripristina.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe relative a quel to-do, Lavoro o Personale. Resta sulla tua Machine e il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona e di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in cima mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi ha partecipato, una volta sola per persona. Se ha note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi. **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella relativa conversazione, con l’ultimo messaggio aperto. Sotto trovi **Rispondi**, **Rispondi a tutti** e **Inoltra**. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in cima e ogni messaggio in una scheda, con il più recente in alto. I messaggi meno recenti sono chiusi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati compaiono come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarle anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che tocchi si evidenzia per un momento.

In Posta in arrivo su uno schermo largo, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata a parte. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (con **Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci con un profilo Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in cima, per esempio un canale Slack come #nome. I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente alla meno recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprire la conversazione allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nel thread con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando se ne conosce lo stato. Le altre app non mostrano questi segni.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono al centro del riquadro. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e quindi non compare nel menu **⋮**. Una conversazione aperta in una finestra separata continua ad avere **Info sulla conversazione** nel menu.

Se l’unico nome disponibile deriva dalla parte dell’indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Un nome visualizzato dalla fonte o un nome noto nel Graph compare comunque come nome.

Fai clic sul nome o sulla foto di un mittente sopra un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ che The Machine riconosce. Se c’è un profilo, si apre nel Graph. Torna indietro per continuare a leggere da dove avevi interrotto.

Se non c’è un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale già esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premi Invio o Spazio sul nome per selezionare la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In cima trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere i messaggi precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata a parte. Tocca la freccia indietro in alto a sinistra oppure usa il comando Indietro del telefono per tornare all’elenco da cui l’avevi aperto.

La risposta email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto ad **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I nomi sono su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra. Contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva quello che hai scritto come bozza; l’icona del cestino la elimina, con l’opzione **Annulla** disponibile per alcuni secondi.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva quello che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** dal menu ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o Intercom oppure in cima alla risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo viene inserito sotto. Un’email o una risposta Intercom può includere fino a cinque file e deve contenere anche del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la relativa ×.

Premi l’icona scintilla (**Crea una bozza per me**) per preparare una bozza che puoi modificare. Non viene inviata finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app, per esempio WhatsApp o Gmail, e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere include **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra di una conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione è nella tua Posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione, mantenendo la posizione di lettura.

Dopo aver premuto il pulsante, compare subito **Invio…**. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione anche prima che l’app completi la sincronizzazione.

Se apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se la risposta non è stata salvata dopo che hai cambiato conversazione, compare un avviso che indica che non è stata inviata. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se una risposta con **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività e puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, la tua famiglia e i tuoi amici, così come i familiari o gli amici per te, per esempio una moglie o un padre, sono classificati come Personale, a prescindere dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungi una persona

Scegli **Nuova persona** in cima a Persone oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato al suo profilo.

## Modifica una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, il rapporto che hai con la persona e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Sul computer, se un nome lungo non entra nell’intestazione di modifica, viene troncato con i puntini di sospensione. Passaci sopra il cursore o guarda il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe dei numeri di telefono e degli indirizzi email lasciano spazio al pulsante per rimuoverli.

In **Contatto**, il link LinkedIn mostra il nome utente pubblico, se disponibile. Altrimenti compare **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dati vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai suoi messaggi.

Per cambiare la foto, fai clic su di essa: **Carica un’immagine**, scegli una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e regola lo zoom con il cursore, la rotellina del mouse o un gesto di avvicinamento o allontanamento delle dita, finché la foto non rientra tutta. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** aggiorna la foto ovunque. La foto resta sulla tua Machine.

## Unisci due persone

Quando due persone potrebbero essere la stessa, nella loro pagina viene chiesto se si tratta della stessa persona e in cima a Persone viene indicato il numero di possibili doppioni. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le unisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate. La tua risposta compare sulla coppia per un momento, poi la coppia scompare dall’elenco. L’elenco scompare quando non restano più coppie da verificare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare due persone che usano domini diversi, perché chiunque può scriverlo. Due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se hanno persone in comune o fanno parte di un progetto piccolo. Un nome proprio da solo, come "Sam" e "Sam Lee", richiede altri elementi: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se tra domini diversi corrisponde solo il nome proprio, come "Sam" e "Sam Lee", la coppia viene proposta solo se ha lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio a una riunione prenotata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo il nome non vengono associati automaticamente: vengono mostrati come una coppia da verificare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta sola, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla**, subito dopo, le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle due pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra persona. La pagina della persona unita indica il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Elimina una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la sua scheda, gli indirizzi, i dati trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività per i compleanni di Facebook che include il suo nome o indirizzo. L’operazione non può essere annullata.

## Email non recapitata

Quando un’email inviata a qualcuno non viene recapitata, il suo indirizzo viene contrassegnato come **Non recapitata** con la data e un altro suo indirizzo compare per primo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email viene recapitata correttamente.

Se un filtro nasconde una notifica di mancato recapito, il problema viene comunque registrato. La notifica non compare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi usando la stessa casella e uno dei due non ha funzionato, un messaggio di follow-up usa l’indirizzo funzionante e la relativa conversazione email. Anche se Persone non associa i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Le persone con un indirizzo aziendale ricevono un ruolo, una foto, il profilo LinkedIn e la città, cercati come i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per le foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare la ricerca, apri **Impostazioni** e, in Sicurezza, scegli **Cerca i contatti di lavoro**.

Così disattivi anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la lettura dei siti web prima di una prima riunione e la ricerca sul web (vedi [Pronto per le riunioni](calendar.md#ready-for-your-meetings)).

Quando trova queste informazioni, The Machine mostra anche la descrizione della persona, la data d’inizio del ruolo attuale e i due ruoli precedenti. Le usa anche per preparare le riunioni, ma mostra la descrizione solo se la persona non ne ha una propria.

I dati dei tuoi contatti si arricchiscono con le informazioni già lette: ruolo, telefono e fuso orario da Slack; descrizione e luogo da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; foto del contatto da Salesflare, se il servizio ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone vengono recuperate tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Quando salvi l’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di chi non ne ha una ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene inclusa nella scheda condivisa della persona. Le foto da Contatti Google, WhatsApp, Telegram o Facebook, così come quelle che hai cambiato o rimosso, non vengono condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai associati a qualcuno nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Un’importazione salta la riga che ti riguarda.

Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, alla voce Account. Per inviare il tuo contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividere un contatto](share-contact.md).

## Il rapporto che hai con una persona

I ruoli che la tua Machine ricava dai messaggi compaiono nella pagina della persona, sotto **Per te**, con le sole parole che indicano il ruolo, come un titolo. Dire che qualcuno è il tuo commercialista o un tuo cliente non basta: servono anche elementi dalla tua parte, come i tuoi messaggi o le riunioni con quella persona. Non serve aspettare che tu lo confermi. Se il dato è sbagliato, puoi correggerlo con **Modifica** nella pagina o con **⋯** sulla riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa su una persona

I dati sulla persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelli generali. **Aggiungi** permette di aggiungerne un altro con parole tue. Ogni dato ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda questa persona** lo rende di nuovo un dato generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione chiusa appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha cambiato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una voce è sbagliata, il relativo **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda questa persona** oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Nell’elenco Persone, un puntino indica chi ha ricevuto aggiornamenti dalla tua Machine oggi. In cima all’elenco, **Aggiornate 4 persone oggi** indica chi sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che li riguarda. In un progetto, **Occupatene** affida l’intero progetto alla tua Machine come obiettivo da raggiungere (vedi [Obiettivi](dashboard.md)).
