---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2056ed69c6a019dd
---
Tutte le persone con cui sei in contatto, dalle più recenti, in base ai tuoi messaggi e alle riunioni. Newsletter, ricevute e altri invii non aggiungono nessuno finché non rispondi. Li trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la località, seguiti da una riga che spiega come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: i numeri di telefono e gli indirizzi email. Tocca uno di questi per chiamare o scrivere, oppure **Copia**. Qui trovi anche la data del **Compleanno** e la sua origine (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di lavoro o personale e se fa parte della tua Fleet di famiglia o della tua Fleet, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre il suo profilo in Slack o la chat più recente che avete su Slack.
- Le **Persone** e i **Progetti** di cui fa parte, le cose **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio quando un’email di lavoro è in copia al suo indirizzo personale. Oppure quando una persona con cui chatti prenota una chiamata usando il link che le hai inviato e la sua azienda o il suo cognome corrispondono.

Se compare il messaggio **Impossibile caricare la pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riassumono decisioni, richieste, piani o promesse, con i nomi delle persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che la riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe non vengono incluse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data con il numero di messaggi e si aprono insieme.

Puoi **Modifica**rlo per usare le tue parole. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il riepilogo scritto da The Machine.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative al tipo di attività (Lavoro o Personale). Rimane sulla tua Machine e il tuo team non la vede.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente alla meno recente. Include email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, nella sezione **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione viene indicato chi ha partecipato, con ogni persona elencata una sola volta. Se ci sono note o una trascrizione, viene mostrato **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo le informazioni consentite dalle tue regole di condivisione. In una pagina, **Team** sopra la cronologia mostra le informazioni condivise dai colleghi, indicando chi le ha condivise; **Miei** mostra solo le tue.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al loro tipo, indicato sulla pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, i membri della tua famiglia e i tuoi amici, così come i familiari o gli amici per te (una moglie, un padre), sono considerati persone personali, a prescindere dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina invece di aggiungerla. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi rimane nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio la collega al resto.

## Modificare una persona

**Modifica**, in cima alla pagina, ti permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il suo ruolo per te e se è una persona di lavoro o personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo un’unione. **Salva** conferma le modifiche, **Annulla** le scarta.

Le modifiche restano anche quando i suoi dati vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, seleziona una foto trovata per quella persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, sulla loro pagina compare una domanda. In cima alla sezione Persone trovi il numero di possibili doppioni. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le riunisce, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La tua scelta compare per un po’ sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Inoltre, solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare due persone su domini diversi, perché chiunque può inserirlo. Due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se hanno in comune le stesse persone o un piccolo progetto. Per associare due persone che hanno in comune solo il nome ("Sam" e "Sam Lee") serve qualcos’altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, nella sezione [I tuoi indirizzi](settings.md#your-addresses).

Quando l’unica corrispondenza è il nome (per esempio "Sam" e "Sam Lee") e i domini sono diversi, le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome e la riunione è stata creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi ma solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno solo un nome in comune non vengono associati automaticamente: vengono mostrati come una coppia da verificare.

**Unisci tutti** unisce contemporaneamente tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Tocca **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, apri una delle pagine, poi tocca **⋯**, **Stessa persona di…** e scegli l’altra persona. Sulla pagina della persona unita, sotto **Unite da**, trovi i motivi dell’unione e l’opzione **Annulla** per separarle.

## Eliminare definitivamente una persona

Apri il menu ⋯ sulla sua pagina e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dati trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. L’eliminazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinta** con la data, e un altro suo indirizzo viene mostrato per primo. Se si conosce un altro indirizzo, le nuove bozze non vengono mai inviate a quello respinto. Se è l’unico indirizzo, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta comunica che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona ti scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene consegnata.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come descritto in [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Questo interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

L’opzione interrompe anche la lettura del sito web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni usano queste informazioni, ma mostrano la descrizione solo se la persona non ha una propria biografia.

Le informazioni sui tuoi contatti si arricchiscono anche con i dati che hanno condiviso: il ruolo, il numero di telefono e il fuso orario da Slack; la biografia e la località da X; il titolo e la foto da LinkedIn; i ruoli da Google Contacts e Salesflare; e la foto del contatto da Salesflare, se è salvata lì. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 al giorno per ciascuna app, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Quando salvi un’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di chi non ne ha una ([Routine](routines.md)). Tutto rimane sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene aggiunta alla scheda condivisa della persona. Non vengono mai condivise le foto da Google Contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai aggiunti come persone nel tuo Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre la sezione **Su di te**. Le importazioni escludono la tua riga.

La sezione Su di te mostra i tuoi indirizzi e la loro origine. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo ruolo per te

I ruoli che la tua Machine rileva nei messaggi compaiono sulla pagina della persona, sotto **Per te**, insieme alle parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non è necessario che tu confermi. Se qualcosa non va, **Modifica** sulla sua pagina corregge il ruolo oppure puoi toccare **⋯** sulla riga in **Modifiche recenti**. The Machine impara dalle modifiche.

## Cosa sa su una persona

Le informazioni sulla persona si trovano nella sua pagina, sotto **Informazioni note**; quelle generali si trovano in Apprendimento. Tocca **Aggiungi** per aggiungerne una con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** la persona la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** ti permette di intervenire direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le restanti.

Nell’elenco Persone, accanto a chi è stato aggiornato oggi dalla tua Machine compare un piccolo punto. In cima all’elenco, **4 persone aggiornate oggi** indica chi sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
