---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: bcce58e2784dc22c
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ma ognuno ha i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome oppure descrivi chi cerchi, per esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco quando ne viene rilevato il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Il nome di un servizio, come LinkedIn o Slack, non viene mai usato come nome della persona.

## Pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località della persona, oltre a una riga che riassume i vostri contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un recapito per chiamare o scrivere, oppure **Copia**. Qui trovi anche **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo della persona per te, il tipo di contatto, Lavoro o Personale, e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non trovi una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante di invito è sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più nuovo. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre la persona in Slack oppure la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Succede anche quando qualcuno con cui chatti prenota una chiamata dal link che gli hai inviato e il nome dell’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riassumono decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla sua fonte: i messaggi di uno stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione delle riunioni usa queste informazioni, ma solo le righe relative al tipo di attività, Lavoro o Personale. Il riepilogo resta sulla tua Machine e il team non può vederlo.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla voce più recente: email, riunioni e i relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica le voci precedenti.

Le riunioni future compaiono in alto sotto **In arrivo**, dalla più vicina. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, ogni persona una sola volta. Se sono disponibili note o una trascrizione, trovi **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono tue: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia mostra anche ciò che hanno condiviso i tuoi colleghi, con il nome di chi ha condiviso ogni voce; **Miei** mostra solo le tue.

### Rispondere dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è ben visibile in alto e ogni messaggio è mostrato come una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono ripiegati in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Se la conversazione è lunga, vengono mostrati il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarle anche sotto **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che premi si evidenzia brevemente.

In Posta in arrivo, sugli schermi ampi, le Info sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Le Info sulla conversazione mostrano con chi stai parlando, il numero o l’indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la rispettiva pagina. Indietro ti riporta alla conversazione e a tutte le informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome, per esempio un canale Slack come #nome. I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Le Info sulla conversazione elencano prima le persone di cui sono stati rilevati messaggi, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, seleziona o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo ampio, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in basso trovi il motivo.

In un [canale Slack o DM di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nel thread con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

Quando se ne conosce lo stato, i messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads). Le altre app non li mostrano.

Nella visualizzazione affiancata di Posta in arrivo, la conversazione email e la risposta sono al centro del riquadro. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e quindi non compare nel menu **⋮**. Una conversazione aperta in una finestra separata continua a mostrare **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte di un indirizzo email prima del simbolo @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Un nome visualizzato dalla fonte o un nome già noto nel Graph viene comunque mostrato come nome.

Seleziona il nome o la foto di chi ha inviato un messaggio in chat, un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure una menzione con @ che The Machine riconosce. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere da dove avevi lasciato.

Se non c’è un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale già esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** avvia un’attività con il nome della persona. Premendo Invio o Spazio sul nome, il focus passa alla prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è raggiungibile, con **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona, l’icona dell’app e il nome della persona, con il nome dell’app sotto. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere i messaggi precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio aggiunge una nuova riga e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui l’hai aperto.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure × per rimuoverlo. La firma e l’email citata, sotto **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I destinatari sono mostrati su una riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra. Include anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino la elimina e puoi usare **Annulla** per qualche secondo.

Sul telefono, o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro ti riporta alla conversazione e salva il testo come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. I file possono essere inviati con WhatsApp, Intercom ed email; le altre chat consentono di inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp consente un solo file per messaggio e il testo che scrivi viene inserito sotto. Un’email o una risposta Intercom può includere fino a cinque file e deve contenere del testo.

Premi **Inoltra** sotto la conversazione email per inviarla a qualcun altro. Verrà inviata come nuova email, non nella stessa conversazione, con il messaggio e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi l’icona con le stelline (**Crea una bozza per me**) per generare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** nell’app corrispondente, come WhatsApp o Gmail, e **Invia più tardi**. Se non puoi rispondere a un messaggio, trovi anche **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione è presente nella tua Posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e alla posizione di lettura in cui ti trovavi.

Dopo aver premuto il pulsante, compare subito **Invio…**. La conversazione resta aperta e il messaggio appare in fondo. Seleziona **Annulla** accanto a **In attesa di invio** per [interromperlo](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova**. La risposta inviata resta nella conversazione anche prima che l’app si sincronizzi.

Se apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta in **In attesa di altri**. Quando la tua Machine deve leggere cosa è successo dopo la risposta, l’attività indica che la risposta è stata inviata e che sta verificando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che sei passato a un’altra conversazione, compare un avviso. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, oltre ai familiari o agli amici per te, come una moglie o un padre, sono considerati contatti personali, indipendentemente dall’indirizzo da cui scrivono. Il team non vedrà mai i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella scheda. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio verrà associato alla scheda.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, il ruolo della persona per te e il tipo di contatto, Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Su computer, se il nome è troppo lungo per l’intestazione di modifica, alla fine compare un’ellissi. Passaci sopra il puntatore o guarda il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza della pagina. Le righe di telefono e email lasciano spazio al pulsante per rimuoverle.

In **Contatto**, il link LinkedIn mostra il nome pubblico del profilo, se disponibile. Altrimenti è indicato come **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ingrandire o rimpicciolire finché la foto non entra per intero. Le foto grandi scattate con il telefono vengono ridimensionate e orientate nel verso giusto. **Salva** mostra subito la nuova foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le associa, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate. La tua scelta viene mostrata per qualche istante sulla coppia, poi la coppia scompare dall’elenco. L’elenco scompare quando non resta più nulla da verificare.

Una persona con un indirizzo che sembra solo simile a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per unire due persone con domini diversi, perché chiunque può scrivere un nome: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Se corrisponde solo il nome, come tra "Sam" e "Sam Lee", serve un altro dato: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome, ma i domini sono diversi, come tra "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome con quello di una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto se unirle. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo il nome in comune non vengono uniti automaticamente: vengono proposti come possibile corrispondenza.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Seleziona subito **Annulla** per separarle di nuovo.

Per unire due persone manualmente, apri una delle due, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. La pagina della persona risultante mostra il motivo dell’unione sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli cercati, i messaggi solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività per i compleanni di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto**, con la data. Se è disponibile un altro indirizzo, viene mostrato per primo. Le nuove bozze non vengono mai inviate a un indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo disponibile, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta comunica che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando riesci a inviarle un’email.

Se un filtro nasconde una notifica di mancato recapito, l’email viene comunque considerata respinta. La notifica non compare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi diversi usando la stessa casella di posta e uno dei due viene respinto, un messaggio successivo userà l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non collega i due indirizzi, [quando invii di nuovo un’email puoi vedere quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Alle persone con un indirizzo aziendale vengono associati il ruolo, la foto, il profilo LinkedIn e la città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare questa funzione, vai in **Impostazioni**, nella sezione Sicurezza, e disattiva **Cerca i contatti di lavoro**.

In questo modo si interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Pronto per le tue riunioni](calendar.md#ready-for-your-meetings)).

Se trova informazioni sulla persona, la pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Le usa anche la preparazione delle riunioni, ma mostra la descrizione solo se la persona non ha una biografia.

Le informazioni sui tuoi contatti si arricchiscono con quelle già lette: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; e, quando Salesflare ne ha una, la foto del contatto. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone vengono recuperate tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono lo stesso limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene condivisa insieme alla scheda della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Informazioni su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati una persona nel Graph. Se cerchi te oppure aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; l’importazione ignora la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare i tuoi recapiti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo ruolo per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle parole che indicano il ruolo, per esempio un titolo. Dire di essere il tuo commercialista o cliente non basta: servono anche elementi dalla tua parte, come i tuoi messaggi o le riunioni con quella persona. Non deve aspettare una tua conferma. Se il ruolo non è corretto, correggilo con **Modifica** nella pagina della persona oppure con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

Puoi trovare le persone anche con la ricerca e la chat: chiedi, per esempio, “che cosa mi ha chiesto il mio commercialista?”. Se nessuno ha ancora quel ruolo, la Ricerca ti chiede chi intendi e salva qui la tua scelta. Vedi [Fare una domanda](keyboard.md#ask-a-question).

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; **Apprendimento** raccoglie quelle generali. **Aggiungi** ti permette di aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di modificarla direttamente.
- **Non riguarda** la persona: l’informazione torna generale e compare sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione chiusa appena sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga mostra la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** permette di sistemarla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per ripristinare la posizione precedente di un progetto. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Nell’elenco Persone, accanto a chi è stato aggiornato oggi sulla tua Machine compare un piccolo punto. In cima all’elenco, **4 persone aggiornate oggi** mostra i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, un’organizzazione o un progetto, avvia un’attività che li riguarda. In un progetto, **Occupatene** affida l’intero progetto alla tua Machine, come obiettivo verso cui lavorare (vedi [Obiettivi](dashboard.md)).
