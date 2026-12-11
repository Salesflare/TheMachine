---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1e0a27f5153e6248
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai messaggi e alle riunioni. Newsletter, ricevute e altre email inviate in massa non aggiungono nessuno finché non rispondi. Si trovano sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, seguiti da una riga che indica come siete in contatto («Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott»). Il contatto recente è indicato come «proprio ora», «3 ore fa», «ieri» o «3 giorni fa»; per i contatti più vecchi viene mostrata una data. Passaci sopra il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo che ha per te, se è un contatto di lavoro o personale e la tua Fleet di famiglia o Fleet, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre il suo profilo su Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro in copia conoscenza all’indirizzo personale. Lo stesso succede quando qualcuno con cui chatti prenota una chiamata dal link che gli hai inviato lì e la sua azienda o il suo cognome corrisponde.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi poche righe su cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga. Di solito una volta al giorno; entro poche ore quando cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono omesse; se non c’è niente di specifico da dire, non c’è alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione alle riunioni lo usa, ma solo con le righe relative alla categoria dell’attività, Lavoro o Personale. Resta sulla tua Machine: il team non lo vede.

## Cronologia

Ogni pagina di una persona e di un’organizzazione ha una cronologia, in ordine dal più recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, nella sezione **In arrivo**, dalla più vicina in poi; **Mostra tutti i prossimi** mostra le altre. In una riunione sono indicate le persone presenti, ciascuna una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia mostra anche ciò che hanno condiviso i colleghi, con il nome di chi ha condiviso ogni elemento; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è mostrato in grande in alto e ogni messaggio è visualizzato come una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono ridotti a una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che premi viene evidenziato per un momento.

In Posta in arrivo su uno schermo largo, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Ogni elemento apre la propria pagina e il pulsante Indietro torna a Info sulla conversazione, al punto in cui eri, e poi alla conversazione. Puoi aprire il mittente anche facendo clic sul suo nome in una conversazione email. Le persone che Graph non conosce ancora sono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone da cui sono arrivati messaggi, dalla più recente in poi, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla nello stesso modo. Su uno schermo largo l’elenco resta a sinistra e la conversazione si apre accanto. Usa le frecce Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

Se l’unico nome disponibile è ricavato dalla parte dell’indirizzo email prima della @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o Graph contiene già un nome noto, viene mostrato il nome.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione viene mostrato subito insieme a Caricamento… e a **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli più vecchi. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco, nello stesso punto in cui l’avevi lasciato.

Una risposta email ha l’aspetto di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona prima dei nomi permette di passare da una modalità all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure la × per rimuoverlo. La firma e l’email citata, dietro **•••**, sono sotto il testo.

Su un computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I nomi sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra. Contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva quello che hai scritto come bozza; l’icona del cestino la scarta. Puoi usare **Annulla** per alcuni secondi.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva quello che hai scritto come bozza in fondo. Per scartarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp oppure in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat, si sposta mentre scrivi. I file vengono inviati con WhatsApp o email; le altre chat inviano solo testo. Ogni file compare sopra il campo con una × per rimuoverlo. WhatsApp consente un file per messaggio, e il testo che scrivi viene inserito sotto. Per un’email puoi allegare fino a cinque file.

Premi **Inoltra** sotto la conversazione email per inviarla a qualcun altro. Viene inviata come nuova email, non nella stessa conversazione, con il messaggio e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza da modificare. Non viene inviata finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**; anche i messaggi a cui non puoi rispondere hanno qui **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione è nella posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser torna alla pagina da cui provieni.

Dopo aver premuto Invia, la conversazione resta aperta e il messaggio compare subito in basso a destra, con «Invio in corso…» finché non viene inviato. Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Il messaggio resta nella conversazione quando la riapri, prima che l’app stessa lo sincronizzi.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non è possibile programmare **Invia più tardi** o un inoltro, viene creato un’attività da cui puoi inviarlo.

**Rispondi** compare solo dove The Machine può inviare la risposta. Non è disponibile per riunioni, notifiche e messaggi condivisi dai colleghi.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro tipo, indicato nella rispettiva pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, familiari e amici tuoi, o persone che sono familiari o amici per te (una moglie, un padre), sono classificati come personali, a prescindere dall’indirizzo da cui scrivono. Il team non vede i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima alla sezione Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già qualcuno di simile, il modulo lo mostra per primo, così puoi aprire la scheda esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta anche se non ci sono ancora messaggi. Il suo primo messaggio la collega.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il ruolo che ha per te e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo le fusioni. **Salva** conserva le modifiche, **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai suoi messaggi.

Per cambiare la foto, fai clic su di essa: **Carica un’immagine**, scegli una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascina la foto per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ingrandirla o ridurla finché non entra tutta. Le foto grandi scattate con il telefono vengono ridimensionate e ruotate correttamente. **Salva** mostra subito la nuova foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, nella loro pagina viene chiesto se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili doppioni. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le unisce, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La risposta resta visibile per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non resta nulla da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example invece di acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare due persone con domini diversi, perché chiunque può inserirlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di piccole dimensioni. Per associare un nome proprio da solo («Sam» e «Sam Lee») serve altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio ma i domini sono diversi, come «Sam» e «Sam Lee», le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio e si tratta di una riunione creata da una chat, oppure se l’indirizzo appartiene a una persona che conoscevi già e solo la persona nella chat dice che è il suo, ti verrà chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: vengono mostrati come una domanda.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle contrassegnate con **Non è la stessa**. **Annulla**, subito dopo, le separa di nuovo tutte.

Per unire due persone manualmente, apri la pagina di una delle due, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita, il motivo è indicato sotto **Unita da**, con l’opzione **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività dei compleanni di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinta** con la data e, se è noto, viene usato prima un suo altro indirizzo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, un avviso compare nella schermata di invio, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta dice che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così facendo si interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

L’interruttore disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova una persona, nella sua pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. La preparazione alle riunioni usa queste informazioni; la descrizione viene usata solo se la persona non ne ha una propria.

Le informazioni sui tuoi contatti vengono arricchite con quelle già disponibili: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Google Contacts e Salesflare; foto di un contatto da Salesflare se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone vengono recuperate tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per persone già presenti nel tuo Graph. I gruppi WhatsApp condividono quel limite giornaliero. L’importazione dei compleanni di Facebook aggiunge, al momento del salvataggio, la foto profilo di una persona che non ne ha una ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene inclusa nella scheda condivisa della persona. Le foto da Google Contacts, WhatsApp, Telegram o Facebook, e quelle che hai cambiato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, corrispondono sempre a te, mai a una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**; un’importazione salta la tua riga.

Su di te elenca i tuoi indirizzi e la relativa fonte; puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare a un collega o a un amico il tuo contatto, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il ruolo che ha per te

I ruoli che la tua Machine ricava dai tuoi messaggi sono mostrati nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire che qualcuno è il tuo commercialista o cliente non basta: servono anche elementi dal tuo lato, come i tuoi messaggi o le riunioni che avete avuto. Non è necessario aspettare che te lo chieda. Se il ruolo non è corretto, **Modifica** nella sua pagina lo aggiorna oppure puoi usare **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

Le informazioni sulla persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** permette di aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di cambiarla direttamente.
- **Non riguarda** la persona la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiuse subito sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un’informazione o un aggiornamento di un progetto. Ogni riga riporta la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, **⋯** permette di modificarla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona o **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Nell’elenco Persone, accanto a chi è stato aggiornato oggi dalla tua Machine compare un piccolo punto; in cima all’elenco trovi anche **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
