---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8e72a089933355cf
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ma ciascuno ha i suoi filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome del negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con foto, nome, titolo, organizzazione e luogo della persona, e una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con espressioni come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passa il mouse sulla data per vedere quella esatta. Più sotto trovi:

- **Contatto**: telefoni e indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, insieme alla fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo che ha per te, il tipo di contatto (Lavoro o Personale) e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre la persona in Slack o la chat più recente che hai con lei su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio un’email di lavoro e il suo indirizzo personale in copia. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrispondono.

Se la pagina mostra **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, richieste, programmi o promesse, con i nomi delle persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore se cambia qualcosa che la riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono tralasciate. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla sua fonte: i messaggi dello stesso giorno condividono una data e il numero di messaggi, e si aprono insieme.

Usa **Modifica** per scrivere a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** glielo restituisce.

La preparazione delle riunioni usa queste informazioni, ma solo le righe relative al lato dell’attività (Lavoro o Personale). Restano sulla tua Machine e il team non le vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni su Intercom (con **Apri in Intercom**), chat su WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, nella sezione **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, ciascuna una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**. Selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team**, sopra la Cronologia, aggiunge i contenuti condivisi dai colleghi e indica chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca o dalla Posta in arrivo, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili. Un’email a cui puoi rispondere si apre nella sua conversazione, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta viene inserita nella conversazione, con i campi **A** e **Oggetto** già compilati.

Una lunga conversazione email si apre con il messaggio più recente in cima e mostra il primo e l’ultimo messaggio. Seleziona **messaggi precedenti** tra i due per vedere gli altri.

Tocca un punto qualsiasi in cima a una chat o a un’email, come in WhatsApp, per aprire **Info sulla conversazione**: prima le attività, poi le persone, le organizzazioni e i progetti. Ogni elemento apre la propria pagina; torna indietro per rientrare nella conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che Graph non conosce ancora vengono mostrate senza link.

In una chat di gruppo, in un canale o in un’email inviata a più persone, in cima viene mostrato il gruppo, non la foto di un singolo membro. Le informazioni del gruppo elencano chi ha scritto. La foto o le iniziali del mittente compaiono accanto a ogni messaggio.

Nella Posta in arrivo, seleziona una riga o premi Invio per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto; usa i tasti Su e Giù per passare da una conversazione all’altra.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo e i messaggi più recenti sono in fondo. Scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, ogni messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di quella di un’app di posta. L’oggetto è in alto e la conversazione viene prima del campo di risposta, così puoi leggerla. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto la conversazione per scrivere. Usa la freccia accanto ad **A** per aggiungere Cc e Ccn. Rimuovi una persona con × oppure inserisci un indirizzo per aggiungerla. La firma viene inserita sotto il testo e l’email a cui rispondi viene citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o nella barra degli strumenti dell’email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat lascia il posto al campo di testo mentre scrivi. I file si possono inviare su WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file viene mostrato sopra il campo, con una × per rimuoverlo. Su WhatsApp puoi allegare un solo file per messaggio, e il testo che scrivi viene inserito sotto. In un’email puoi allegarne fino a cinque.

Premi **Inoltra** sotto la conversazione email per inviarla a un’altra persona. Viene creata una nuova email, non un messaggio nella conversazione, con l’email originale e i suoi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Se non puoi rispondere a un messaggio, nel menu trovi comunque **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. In Attività appare come gli altri messaggi che invii. Se non può essere inviato, resta in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al loro tipo, indicato nella pagina. Se hai scelto tu il tipo (**Modifica**), la tua scelta ha la precedenza. Altrimenti, le persone della tua famiglia e i tuoi amici, e chi è tuo familiare o amico (tua moglie, tuo padre), sono classificati come Personale, indipendentemente dall’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Usa **Nuova persona** in cima alla sezione Persone o **+** nella barra in alto sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio la collega agli altri dati.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, titolo, organizzazione, luogo, LinkedIn, telefoni e indirizzi email, il ruolo che ha per te e il tipo di contatto, Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** applica le modifiche, mentre **Annulla** le lascia come sono.

Le modifiche restano anche quando i dati vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una delle foto trovate per la persona o **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** mostra i casi sotto **Stessa persona?**. **Unisci** le collega, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate in modo definitivo. La tua risposta viene mostrata per un momento nella coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più casi da esaminare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare persone su due domini diversi, perché chiunque può inserirlo. Due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per associare un nome proprio a un nome e cognome ("Sam" e "Sam Lee") serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio, con domini diversi, per esempio "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata in una riunione prenotata da una chat, o se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono associati automaticamente: vengono invece segnalati per una verifica.

**Unisci tutti** unisce tutte le coppie nell’elenco in una sola volta, tranne quelle che hai contrassegnato con **Non è la stessa**. Seleziona subito **Annulla** per separarle di nuovo.

Per unire due persone manualmente, apri la pagina di una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona risultante trovi i motivi dell’unione sotto **Unita da**, con **Annulla** per separarle.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la scheda, gli indirizzi, i dati trovati, i messaggi tra voi due e le note che la riguardano.

Le attività che la coinvolgono restano, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività dei compleanni di Facebook con il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo viene contrassegnato come **Respinto** con la data; se è disponibile un altro suo indirizzo, questo viene mostrato per primo. Se è noto un altro indirizzo, le nuove bozze non vengono mai inviate a quello respinto. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta dice che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email gli viene consegnata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati ruolo, foto, LinkedIn e città, come per i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per trovare una foto, Gravatar riceve l’hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Disattiva questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

In questo modo si disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Preparazione delle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni delle riunioni usano queste informazioni, ma la descrizione solo se la persona non ne ha una propria.

Le informazioni sui tuoi contatti si arricchiscono anche con i dati già letti da altri servizi: ruolo, telefono e fuso orario da Slack; descrizione e luogo da X; titolo professionale e foto da LinkedIn; ruoli da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se Salesflare ne conserva una. Passa il mouse sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono importate tramite la sincronizzazione di WhatsApp e il collegamento alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona senza foto quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene inclusa nella scheda condivisa della persona. Le foto di Google Contacts, WhatsApp, Telegram o Facebook, e le foto che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai considerati una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Durante un’importazione, la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e la relativa origine. Modificali in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il ruolo che ha per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme solo alle parole che indicano il ruolo, per esempio un titolo. Dire che qualcuno è il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei messaggi o nelle riunioni che hai con questa persona. Non devi confermare nulla. Se il ruolo è sbagliato, **Modifica** nella sua pagina lo corregge; puoi anche selezionare **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento raccoglie quelle generali. Usa **Aggiungi** per aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** la modifica direttamente.
- **Non riguarda** questa persona per renderla di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiusa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** questa persona oppure **Annulla** per ripristinare la posizione precedente di un progetto. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un piccolo punto nell’elenco Persone; in cima all’elenco, **4 persone aggiornate oggi** indica quali. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
