---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1844115a2493243c
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella di posta condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le scrivi.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la località della persona, poi una riga che spiega come siete in contatto («Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott»). Il contatto recente è indicato con «proprio ora», «3 ore fa», «ieri» o «3 giorni fa»; per i contatti più vecchi viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Più sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno** e la sua origine (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che tipo di rapporto avete, se è un contatto di Lavoro o Personale e a quale Fleet di famiglia o Fleet appartiene, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre la persona in Slack o la conversazione più recente che avete avuto su Slack.
- Le **Persone** e i **Progetti** di cui fa parte, gli elementi **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio se un’email di lavoro è in copia a un indirizzo personale. Succede anche quando una persona con cui chatti prenota una chiamata usando il link che le hai inviato e l’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Alcune brevi righe in cima alla pagina di una persona: decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe non vengono mostrate. Se non c’è nulla di specifico da dire, il riepilogo non compare. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il numero di messaggi e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative al lato dell’attività corrispondente, Lavoro o Personale. Resta sulla tua Machine; il tuo team non può vederlo.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi precedenti.

Le riunioni future sono in cima, sotto **In arrivo**, in ordine dalla più vicina. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi ha partecipato, una sola volta per persona. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono solo tue: Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi ha condiviso ciascun elemento; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca o dalla Posta in arrivo, con il campo per scrivere in fondo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e così via. Un’email a cui puoi rispondere si apre nella conversazione, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una lunga conversazione email si apre con il messaggio più recente in cima e mostra il primo e l’ultimo messaggio. Fai clic su **messaggi precedenti** tra i due per vedere gli altri.

Fai clic sulla foto o sul nome in una chat per aprire la persona in Graph. Fai clic sulla riga sotto il nome o sotto l’oggetto di un’email per aprire **Info sulla conversazione**: le persone, le organizzazioni, i progetti e le attività associati. Ogni elemento apre la propria pagina; con Indietro torni alla conversazione. Anche il nome di un mittente in una conversazione email apre la sua pagina. Le persone che Graph non conosce ancora vengono mostrate senza link.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio mentre è selezionata, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto; con Su e Giù puoi spostarti tra le conversazioni.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante di invio rotondo per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di un’app di posta. L’oggetto è in alto e la conversazione viene prima, così puoi leggerla. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto la conversazione per scrivere. Usa la freccia accanto a **A** per aggiungere Cc e Ccn. Rimuovi una persona con la sua × oppure digita un indirizzo per aggiungerla. La firma viene inserita sotto il testo e l’email a cui rispondi viene citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o nella barra degli strumenti di un’email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto. Ogni file appare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene inserito sotto. Le email possono avere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione originale, con l’email e i suoi allegati sotto il testo. Rimuovi un allegato con la relativa ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Apri in** per aprire il messaggio nell’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere ha l’opzione **Apri in**.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio che invii. Se non è possibile inviarlo, resta in un’attività, così puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro tipo, indicato nella pagina. La scelta che fai tu con **Modifica** ha la precedenza. Altrimenti, i tuoi familiari e amici, e le persone che sono tuoi familiari o amici (come una moglie o un padre), sono contatti personali, qualunque sia l’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Usa **Nuova persona** in cima a Persone o **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio verrà associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto che avete e se è un contatto di Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** memorizza le modifiche, **Annulla** le annulla.

Le modifiche restano anche quando i dati della persona vengono cercati di nuovo e dopo aver usato **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: **Carica un’immagine**, scegli una foto trovata per la persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la pagina chiede se si tratta della stessa persona e in cima a Persone viene indicato il numero di possibili duplicati. **Rivedi** le apre nella sezione **Stessa persona?**. **Unisci** le riunisce, con tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le tiene separate definitivamente. La risposta viene mostrata per qualche istante sulla coppia, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare persone di domini diversi, perché chiunque può digitarlo: due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di dimensioni ridotte. Per associare solo un nome di battesimo («Sam» e «Sam Lee») serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Quando tra domini diversi corrisponde solo il nome di battesimo, come per «Sam» e «Sam Lee», le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di battesimo tra una riunione creata da una chat e un’altra persona, oppure se l’indirizzo appartiene a qualcuno che conoscevi già e solo la persona in chat dice che è suo, ti viene chiesto di verificare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o quello di una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono uniti automaticamente: sono proposti per la verifica.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta sola, tranne quelle contrassegnate con **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, apri la pagina di una delle due, poi **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona risultante, sotto **Unita da**, trovi il motivo dell’unione e l’opzione **Annulla** per separarle.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e ciò che la tua Machine sa di lei vengono rimossi: la sua scheda, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. Non è possibile annullare l’operazione.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinta** con la data; in cima viene mostrato un suo altro indirizzo. Se si conosce un altro indirizzo, le nuove bozze non vengono mai inviate a quello respinto. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email si considera respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così si disattiva anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova la persona, la sua pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni usa queste informazioni; la descrizione viene inclusa solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono con quelle già disponibili: ruolo, numero di telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere da dove provengono le informazioni.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ha una foto quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene inclusa nella scheda condivisa della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Informazioni su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai trattati come persone nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. L’importazione esclude la tua riga.

La pagina Informazioni su di te elenca i tuoi indirizzi e la relativa origine. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto avete

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei messaggi o nelle riunioni che hai con quella persona. Non devi confermare nulla. Se un dato è sbagliato, correggilo con **Modifica** nella pagina della persona o con **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

I fatti relativi a una persona sono nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelli generali. **Aggiungi** permette di aggiungerne un altro con parole tue. Ogni fatto ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda** quella persona per trasformarlo di nuovo in un fatto generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, in una sezione compressa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha cambiato o imparato: un ruolo, dove lavora una persona, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** quella persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un piccolo punto nell’elenco Persone e viene indicata da **4 persone aggiornate oggi** in cima all’elenco. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda.
