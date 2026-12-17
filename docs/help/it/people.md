---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b48ad64e0788d95c
---
Tutte le persone con cui sei in contatto, dalle più vicine alle altre, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutte e tre le liste, ma ogni lista ha filtri propri: vedi [Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Usa **‹ Posta in arrivo** per tornare alla conversazione da cui hai aperto la pagina. Altrimenti, **‹ Persone** ti riporta all’elenco delle persone. Lo stesso link compare su computer e telefono.

La pagina inizia con foto, nome, ruolo, organizzazione e luogo della persona, seguiti da una riga che spiega come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con formule come "adesso", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata la data. Passaci sopra il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure seleziona **Copia**. Qui trovi anche il **Compleanno** e la fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Graph](graph.md#birthday).
- **Con te**: il tipo di rapporto, contatto di lavoro o personale, e l’eventuale Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più nuovo al più vecchio. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre il suo profilo in Slack oppure la conversazione più recente che avete avuto su Slack.
- Le **Persone** e i **Progetti** di cui fa parte, gli **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio se un’email di lavoro include il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se la pagina mostra **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, seleziona **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe in cima alla pagina di una persona: cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga. Di solito una volta al giorno, o entro poche ore se cambia qualcosa che la riguarda, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse. Se non c’è niente di specifico da dire, non viene mostrato alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

Seleziona **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** le restituisce il riepilogo.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe dal punto di vista dell’attività, Lavoro o Personale. Rimane sulla tua Machine; il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, ciascuna una sola volta. Le riunioni con note o trascrizione riportano **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge ciò che hanno condiviso i colleghi, indicando per ogni elemento chi l’ha condiviso. **Miei** mostra solo i tuoi elementi.

### Rispondere dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività, con il campo per scrivere in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inserita nella conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in alto e ogni messaggio su una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti rimangono aperti. Nelle conversazioni lunghe sono mostrati il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati su schede che puoi aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che tocchi viene evidenziato per un istante.

Nella Posta in arrivo su uno schermo largo, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci collegate a un profilo Graph aprono la rispettiva pagina. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca le persone che hanno scritto, dalla più recente alla meno recente, seguite dagli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali di chi l’ha inviato.

Nella Posta in arrivo, seleziona una riga o premi Invio per aprire la conversazione allo stesso modo. Su uno schermo largo, l’elenco rimane a sinistra e la conversazione si apre accanto. Usa le frecce Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o DM di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure seleziona **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Il messaggio compare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non li mostrano.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono centrate nel riquadro della conversazione. Se c’è spazio per tre colonne, **Info sulla conversazione** rimane visibile a destra e non compare quindi nel menu **⋮**. Una conversazione aperta in una finestra separata mostra comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è la parte di un indirizzo email prima di @, nella Posta in arrivo, nell’intestazione della conversazione e in **Info sulla conversazione** viene mostrato l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è presente un nome noto, viene mostrato quel nome.

Seleziona il nome o la foto di chi ha inviato un messaggio in chat, un nome nell’intestazione email o in **Info sulla conversazione**, oppure una menzione con @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per continuare a leggere da dove eri rimasto.

Se non esiste un profilo, il nome apre un menu con il suo indirizzo o numero, se disponibile. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non è nell’elenco attuale della Posta in arrivo. **Nuova attività** crea un’attività con il suo nome. Premi Invio o Spazio sul nome per selezionare la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è possibile raggiungerla, con **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo. Scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat rimangono sul messaggio più recente mentre vengono caricate le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui l’hai aperto.

Una risposta email funziona come in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Seleziona **Da** quando hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il relativo indirizzo oppure × per rimuoverlo. La firma e l’email citata, sotto **•••**, vengono inserite sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione sopra e la tua foto accanto. I nomi sono mostrati su una sola riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra intera.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza. L’icona del cestino lo elimina, con **Annulla** disponibile per alcuni secondi.

Sul telefono, o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e conserva il testo come bozza in fondo. Per eliminarla, seleziona **Scarta bozza** nel menu ⋮.

Per inviare un file, premi la graffetta: all’interno del campo WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi viene inserito sotto. Le email e le risposte Intercom accettano fino a cinque file e richiedono del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviata finché non premi Invia. Il menu **⋮** in alto a destra include **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere includono **Info sulla conversazione** e **Apri in**.

Nella Posta in arrivo e in una finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori dalla Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione si trova nella Posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene la posizione di lettura.

Il pulsante mostra **Invio…** appena lo premi. La conversazione rimane aperta e il messaggio compare in fondo. Seleziona **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per ritentare. Una risposta inviata rimane nella conversazione anche prima che l’app si sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta verificando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che sei passato a un’altra conversazione, compare un avviso che indica che non è stata inviata. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi altro messaggio che invii. Se **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, rimane in un’attività da cui puoi inviarlo.

**Rispondi** compare solo dove The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non lo prevedono.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al loro tipo, indicato nella rispettiva pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, i tuoi familiari e amici, e i familiari o gli amici per te (come una moglie o un padre), sono classificati come Personale, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph è già presente una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi rimane nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato al profilo.

## Modificare una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare nome, ruolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, tipo di rapporto e categoria Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note rimangono anche dopo un’unione. **Salva** conserva le modifiche; **Annulla** le annulla.

Su computer, se il nome è troppo lungo per l’intestazione di modifica, alla fine compare un’ellissi. Passaci sopra il puntatore o controlla il campo **Nome** per vederlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe del telefono e dell’email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome pubblico del profilo, se disponibile. Altrimenti è indicato come **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche rimangono anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare nuovamente il valore trovato. Se svuoti il nome, ricompare quello ricavato dai suoi messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un pizzico per ingrandirla o rimpicciolirla finché l’intera immagine rientra. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente in automatico. **Salva** mostra subito la nuova foto ovunque. Rimane sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la pagina chiede se si tratta della stessa persona e in cima alla sezione Persone viene mostrato il numero di possibili doppioni. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le associa, inclusi tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le tiene separate definitivamente. La scelta compare sulla coppia per un momento, poi la coppia scompare dall’elenco. L’elenco scompare quando non rimangono più persone da verificare.

Una persona con un indirizzo che assomiglia solo a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare due persone di domini diversi, perché chiunque può scrivere un nome. Due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per un nome proprio soltanto ("Sam" e "Sam Lee") serve un’ulteriore corrispondenza: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se tra domini diversi corrisponde solo il nome proprio, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio per una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che le appartiene, ti viene chiesto se unirle. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo il nome in comune non vengono associati automaticamente: vengono proposti per una verifica.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle indicate come **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, aprine una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. La pagina della persona unita indica il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯, seleziona **Elimina definitivamente…** e poi **Elimina**. La persona e tutte le informazioni che la tua Machine conserva su di lei verranno rimosse: il suo profilo, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono rimangono, ma senza il suo nome. Non verrà aggiunta di nuovo, neanche con un’importazione o un’attività sui compleanni Facebook che contiene il suo nome o indirizzo. L’operazione non può essere annullata.

## Email non recapitate

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo è indicato come **Non recapitata**, con la data, e viene mostrato prima un suo eventuale altro indirizzo. Se è noto un altro indirizzo, le nuove bozze non vengono mai inviate a quello non recapitato. Se è l’unico indirizzo, il riepilogo dell’invio ti avvisa, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email viene recapitata correttamente.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome della persona e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Così si disattiva anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparati per le tue riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni, la pagina mostra anche la biografia, da quanto tempo la persona ricopre il ruolo attuale e i due ruoli precedenti. Questi dati vengono usati anche per la preparazione delle riunioni; la biografia viene inclusa solo se la persona non ne ha una propria.

I tuoi contatti si arricchiscono anche di informazioni già lette: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Google Contacts e Salesflare; foto dei contatti da Salesflare, se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. L’importazione dei compleanni Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Le foto rimangono sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene condivisa insieme al profilo della persona. Non vengono condivise le foto di Google Contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non diventano mai persone nel Graph. Se cerchi te o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Un’importazione ignora la riga che ti riguarda.

Su di te elenca i tuoi indirizzi e la relativa fonte; puoi modificarli in **Impostazioni**, nella sezione Account. Per condividere il tuo contatto con un collega o un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto ha con te

I ruoli che la tua Machine rileva nei tuoi messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Non basta che una persona dica di essere il tuo commercialista o cliente: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni con lei. Non è necessario che tu confermi. Se un dato è sbagliato, correggilo con **Modifica** nella sua pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

I fatti su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelli generali. Seleziona **Aggiungi** per aggiungere un fatto con parole tue. Ogni fatto ha un menu:

- **Modifica** ti permette di modificarlo direttamente.
- **Non riguarda questa persona** lo trasforma di nuovo in un fatto generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, puoi correggerla direttamente con **⋯**: **Modifica**, **Rimuovi**, **Non riguarda questa persona** oppure **Annulla** per riportare un progetto allo stato precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine ha un piccolo punto nell’elenco delle persone; in cima all’elenco compare anche **Aggiornate 4 persone oggi** con i nomi. Vedi [Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
