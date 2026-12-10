---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ee1b98bceea2f0b
---
Tutte le persone con cui sei in contatto, a partire da quelle più vicine, dai tuoi messaggi e dalle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, che hanno filtri diversi: vedi [Il Graph](graph.md).

Una casella condivisa (info@, servizio clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## Pagina di una persona

La pagina inizia con foto, nome, titolo, organizzazione e luogo, seguiti da una riga che spiega come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti compare una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno di questi per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che rapporto hai con questa persona, se è un contatto di lavoro o personale e se fa parte della tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre il suo profilo in Slack o la conversazione più recente che hai avuto con lei.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, ad esempio un’email di lavoro con il suo indirizzo personale in Cc. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, richieste, programmi o promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, come una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono omesse: se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il numero di messaggi e si aprono insieme.

Puoi **Modifica**re il testo come preferisci. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** gli restituisce la scrittura.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe relative a quel to-do (Lavoro o Personale). Rimane sulla tua Machine: il tuo team non lo vede.

## Cronologia

Ogni pagina di persona e organizzazione ne ha una, in ordine dalla più recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi precedenti.

Le riunioni future sono in cima, nella sezione **In arrivo**, dalla più vicina; **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, ciascuna una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e così via.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in cima e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti si chiudono in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe sono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che tocchi viene evidenziato per qualche istante.

Nella Posta in arrivo su uno schermo ampio, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Ogni elemento apre la propria pagina. Indietro torna a Info sulla conversazione, nel punto in cui ti trovavi, e poi alla conversazione. Anche facendo clic sul nome del mittente in un’email si apre la sua pagina. Le persone che Graph non riconosce ancora sono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra in cima il proprio nome (un canale Slack come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca le persone che hanno scritto, dalla più recente, seguite dagli altri membri indicati dal servizio, in ordine alfabetico. Accanto a ogni messaggio compare la foto o le iniziali del mittente.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo ampio, l’elenco resta a sinistra e la conversazione si apre accanto; con Su e Giù puoi passare da una conversazione all’altra. Anche una conversazione a cui non puoi rispondere da qui si apre per la lettura, con una nota in fondo che spiega il motivo: per esempio, un tuo post in un canale Slack, dato che da qui puoi rispondere a una sola persona.

Se l’unico nome disponibile è ricavato dalla parte dell’indirizzo email prima della @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o Graph conosce già il nome, viene mostrato il nome.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è possibile raggiungerla, con **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto ci sono la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, l’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre vengono caricate le foto. Se stai leggendo messaggi precedenti quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco, nel punto in cui ti trovavi.

Una risposta a un’email ha l’aspetto di quelle di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere; il cursore si trova già nel campo di testo. L’icona prima dei nomi permette di passare da una modalità all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Su un computer, la risposta si apre in una scheda sotto l’ultimo messaggio, mentre la conversazione resta sopra, con la tua foto accanto. I destinatari sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra e contiene **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per qualche secondo.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** in ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima alla risposta a un’email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat, si sposta mentre scrivi. I file si possono inviare tramite WhatsApp ed email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi l’icona con le scintille (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**; per un messaggio a cui non puoi rispondere, trovi anche **Info sulla conversazione** e **Apri in**.

Dopo aver premuto il pulsante di invio, la conversazione resta aperta e il messaggio compare subito in fondo con "Invio in corso…" finché non viene inviato. Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Il messaggio resta nella conversazione quando la riapri, prima ancora che l’app si sincronizzi.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. In Attività compare come qualsiasi altro messaggio che invii. Se non è possibile impostare **Invia più tardi** o inoltrare un messaggio, resta in un’attività da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro Tipo, indicato nella pagina. Se hai scelto tu (**Modifica**), la tua scelta ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, così come le persone che sono tue familiari o amiche (una moglie, un padre), sono considerate personali, qualunque indirizzo usino per scrivere. Il tuo team non vede i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima a Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi resta nell’elenco anche se non ha ancora inviato messaggi. Il suo primo messaggio la collega alla pagina.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, titolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il rapporto che hai con lei e se è un contatto di lavoro o personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, **Annulla** le annulla.

Le modifiche restano anche quando i suoi dati vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai suoi messaggi.

Per cambiare la foto, fai clic su di essa: **Carica un’immagine**, scegli una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascina l’immagine per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un pizzico per ingrandire o rimpicciolire finché la foto non entra interamente. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa persona, la loro pagina chiede se sono la stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le associa, con tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le tiene separate definitivamente. Per un po’, la coppia mostra la tua risposta, poi scompare dall’elenco. Quando non ci sono più coppie da verificare, l’elenco scompare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare persone con domini diversi, perché chiunque può inserirlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di piccole dimensioni. Per associare un nome proprio da solo ("Sam" e "Sam Lee") serve altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio e i domini sono diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio di una riunione creata da una chat, oppure se l’indirizzo appartiene a una persona che conoscevi già e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: vengono proposti per la verifica.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Selezionando subito **Annulla**, le separi di nuovo tutte.

Per unire due persone manualmente, apri una delle due, poi scegli **⋯**, **Stessa persona di…** e l’altra persona. La pagina della persona unita spiega il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dati trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività per i compleanni di Facebook con il suo nome o indirizzo. L’eliminazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinto** con la data e viene data la precedenza a un suo altro indirizzo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei in una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email gli viene recapitata.

## Titolo professionale e foto

Le persone con un indirizzo aziendale ricevono un titolo professionale, una foto, il profilo LinkedIn e la città, cercati come [i dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio dell’azienda. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così si interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione interrompe anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni usa queste informazioni; la descrizione viene inclusa solo se la persona non ha una propria biografia.

Le informazioni sui tuoi contatti si arricchiscono con quelle già disponibili: titolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; titoli professionali da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se è salvata lì. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone vengono recuperate tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per persone già presenti nel tuo Graph. I gruppi WhatsApp condividono lo stesso limite giornaliero. Quando salvi l’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo delle persone senza foto ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, insieme alla scheda condivisa di una persona viene inviata una copia ridotta della sua foto di lavoro. Non vengono mai condivise le foto da Google Contacts, WhatsApp, Telegram o Facebook, né le foto che hai modificato o rimosso.

## Informazioni su di te

I tuoi indirizzi e numeri, inclusi gli alias, appartengono sempre a te, non a una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

La sezione Informazioni su di te elenca i tuoi indirizzi e la relativa fonte. Modificali in **Impostazioni**, nella sezione Account. Per inviare i tuoi recapiti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto che hai con le persone

I ruoli che la tua Machine rileva nei tuoi messaggi sono mostrati nella loro pagina, sotto **Per te**, solo con le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, ad esempio dai tuoi messaggi o dalle riunioni che avete avuto. Non devi confermare nulla. Se un ruolo è sbagliato, correggilo con **Modifica** nella pagina della persona o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine apprende dalle modifiche.

## Cosa sa di una persona

I fatti su una persona sono nella sua pagina, sotto **Informazioni note**; Apprendimento raccoglie quelli generali. **Aggiungi** permette di aggiungerne uno con parole tue. Ogni fatto ha un menu:

- **Modifica** lo modifica direttamente.
- **Non riguarda** la persona lo riporta tra i fatti generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, compresso subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga mostra la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona o **Annulla** per ripristinare la posizione precedente di un progetto. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Nell’elenco Persone, accanto a chi è stato aggiornato oggi dalla tua Machine compare un piccolo punto e in cima all’elenco trovi **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
