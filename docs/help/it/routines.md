---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola e con regolarità, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a1715788e2c97eb0
---
## Creane una

Apri **Routine** nella barra laterale e descrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina feriale, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario segue quello della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di confermare. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le parole usate, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con le opzioni **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge come fa **Aggiungi** qui. Se scegli **No, grazie**, non viene più proposta. Non viene riproposto neanche un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti usa il link di disiscrizione in un clic della mailing list oppure, se l’invio è attivo, invia una richiesta dal tuo indirizzo. Altrimenti, la tua Machine si disiscrive dalla pagina della lista usando il proprio browser. Se serve accedere, completare un CAPTCHA o scegliere un’opzione, dovrai farlo tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi soltanto evitare che una lista generi attività, senza smettere di riceverne le email, scrivi «Da questa lista non serve creare attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come Google Group, sono elencate sotto il nome di chi le ha scritte e non ti fanno mai disiscrivere dal gruppo. Se il mittente non ha una procedura di disiscrizione, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email di mittenti sconosciuti che sembrano spam. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata e Gmail lo contrassegna come spam. La routine controlla ogni ora, quindi di solito trovi lo spam già individuato. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non può spostare le email nella cartella spam. In quel caso, **Spam** mostra un link per contrassegnarle in Gmail e la tua Machine ricorda che il mittente è spam. Se non è collegato alcun account email, nel modello compare **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» indica una conversazione solo in una discussione a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come Google Group, vengono conteggiate sotto il nome di chi le ha scritte, mai sotto quello del gruppo.

Non ti verrà più chiesto cosa fare delle email di un mittente che hai contrassegnato con **Non è spam** in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella tua casella di posta, riesce a inviarti un’altra email, questa compare nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Ti basta toccare per confermare.

**Spam** sposta solo quella email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da zero. Anche le email che hai spostato manualmente nella cartella spam aiutano la routine a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non rispondi sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam, invece, le immagini dal web non vengono caricate, così il mittente non può vedere che l’hai aperta.

Non ti verrà più chiesto cosa fare dei mittenti per cui hai già scelto. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai scelto cosa fare per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona una volta al giorno, in un’unica attività, le poche newsletter che vale la pena leggere. Per ognuna spiega in una riga perché è importante per te. Tocca una newsletter per leggere l’email oppure usa **Apri nella tua posta**. La routine include solo newsletter, mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai email che hai già letto. Se non trova nulla di interessante, non crea un’attività.

Impara cosa ti interessa osservando cosa apri, contrassegni con una stella o archivi senza leggere, e usando **Altri così** e **Meno così** su ogni selezione. Gli argomenti che sceglie sono nella scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × o aggiungine uno. Gli argomenti tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi fa una breve domanda alla tua IA, con un limite giornaliero, per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le parole usate dalla routine, questa funzionerà come qualsiasi altra routine, usando le tue istruzioni.

**Compleanni** crea un’attività per ogni persona a cui sei legato che compie gli anni oggi: persone a cui scrivi personalmente, come amici, familiari e contatti abituali. Per ognuna prepara un breve augurio nella lingua della persona, nella chat o nella conversazione email che usi di solito, per esempio nella chat WhatsApp o nella discussione email. L’augurio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono cercati nei tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, che viene letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), nei tuoi contatti Google su una Machine ospitata autonomamente e nel campo Birthday di una persona nel Graph. Se non viene trovato alcun compleanno, il risultato indica **Ancora nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e la tua Machine apre la pagina nel proprio browser, scorre finché non carica tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e quali corrispondono alle persone del tuo Graph, in base al nome e al cognome. Se più persone hanno lo stesso nome, vengono ignorate e indicate nell’elenco.

Solo con **Salva** i compleanni vengono aggiunti alla pagina di ogni persona. Per chi non ha ancora una foto, viene aggiunta anche quella del profilo Facebook. I compleanni e le foto che imposti lì restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non rilegge la pagina automaticamente: per farlo, usa **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. In caso contrario, tocca **Accedi a Facebook** nell’attività ed effettua l’accesso. Una volta dentro, la pagina viene letta automaticamente. La tua Machine non effettua mai l’accesso al posto tuo.

Le persone che non sono nel tuo Graph vengono conteggiate e vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte insieme, anche dopo aver toccato Salva. Per ognuna vengono aggiunti il nome e il compleanno, senza condividerli con un Fleet di lavoro. Se una persona ha già un nome corrispondente nel Graph o è stata eliminata definitivamente, viene ignorata. I promemoria dei compleanni arrivano comunque solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente quelle persone, anche dopo aver usato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e gli avvisi di rinnovo, poi raccoglie gli abbonamenti in un’unica attività. Per ciascuno indica il costo, la data del prossimo addebito e segnala se sta per terminare una prova o se il prezzo è aumentato. Mostra solo quelli che riesce a identificare con certezza. Se non trova nulla, non crea un’attività.

Per ognuno, scegli **Tieni** o **Disdici**. Non ti verrà più chiesto di un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullarlo oppure prepara una bozza di richiesta. La richiesta viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività quando una prova o un rinnovo verrà addebitato entro 7 giorni.

Per completare l’operazione sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tua autorizzazione: la tua Machine procede nel proprio browser, mentre qualsiasi operazione che vada oltre la tua richiesta aspetta la tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti vivo con una persona a cui tieni, ma solo quando c’è un motivo concreto. Nella scheda, scegli da un breve elenco le persone con cui scambi messaggi personalmente, in entrambe le direzioni, da mesi. Rimuovi una persona con ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di preciso da dire: una novità che la persona ha condiviso, anche nel riepilogo della sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità riguarda una data futura, come un trasloco il mese prossimo, la routine la ricontrolla subito dopo quella data, tenendo conto dei messaggi più recenti. Crea un’unica attività con il motivo e un breve messaggio nella lingua della persona, nella chat o nella conversazione che usi di solito. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata alcuna attività.

Invia al massimo due promemoria a settimana e uno al mese per ogni persona, e non ne invia a chi hai sentito di recente. Se scegli **Non serve** su un promemoria, la routine aspetterà più a lungo prima di ricontattare quella persona, e aspetterà ancora più a lungo ogni volta che lo scegli.

Non invia mai notifiche e resta nell’area personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai su contenuti di lavoro, come quelli ricevuti sugli account di lavoro o promesse e fatti relativi al lavoro, e, quando possibile, prepara i messaggi in una conversazione personale.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, niente “per ricambi”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore apre la ricerca nel browser della tua Machine e controlla gli annunci che non ha ancora visto. Prima verifica il prezzo, la distanza e le parole che vuoi escludere, usando codice semplice.

Apre ogni nuovo annuncio che supera i controlli e la tua IA ne valuta le condizioni dalla foto e dalla descrizione, e il venditore dalle recensioni, dalla valutazione e dall’età dell’account. Le occasioni migliori vengono raccolte in un’unica attività, ciascuna con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della tua Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone offerte durano poco. Quando la segni come completata, la prossima occasione crea una nuova attività. Se un controllo non trova nulla di interessante, non cambia nulla.

La routine è progettata per essere leggera: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così quelle successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo per verificare che tu non sia un robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser della tua Machine. Accedi o completa il controllo tu stesso; la prossima esecuzione proverà di nuovo a leggere la pagina. La tua Machine non effettua mai l’accesso né supera i controlli al posto tuo, e non contatta mai i venditori, non fa offerte e non acquista.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o di cambiare i filtri. **Cambia quando** permette di impostare una frequenza diversa, per esempio «ogni 6 ore».

**Riordini** legge le conferme degli ordini online nella tua posta e individua cosa compri regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che un prodotto stia per finire, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se la tua Machine riesce a verificare che corrispondano. Altrimenti, apre la pagina del prodotto. Controlla i dettagli e paga sul sito del negozio. La tua Machine non acquista mai nulla al posto tuo.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari, quindi non crea attività per acquisti isolati o intervalli insoliti. Per ora legge gli ordini dei negozi che usano Shopify. A ogni esecuzione, la tua IA legge solo le nuove email di conferma degli ordini di quei negozi e fa una breve domanda. Queste attività non inviano notifiche e un nuovo ordine dello stesso prodotto chiude l’attività aperta.

**Unire i puntini** legge una volta a settimana le conversazioni recenti affiancate, per trovare elementi di lavoro che emergono solo mettendo insieme conversazioni diverse. Per esempio, tre clienti segnalano lo stesso bug e in un’altra conversazione c’è la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Lavoro e area personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività esistente copre già l’argomento, non viene creata alcuna attività. Le conversazioni già collegate non vengono collegate di nuovo. Se in una settimana non emerge nulla di chiaro, compare **Niente di nuovo**.

Legge ogni conversazione una volta e la rilegge solo quando arriva un nuovo messaggio, quindi in una settimana la tua IA elabora alcune brevi richieste. **Esegui ora** avvia subito un controllo. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Scoperte** cerca sul web, una volta a settimana, informazioni che potrebbero cambiare il tuo modo di agire: una sovvenzione o una scadenza adatta al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Tiene conto dei tuoi progetti, delle attività lasciate aperte per giorni, di ciò che ha imparato su di te e degli argomenti che ti interessano nel riepilogo. Non è raro che non trovi nulla: in quel caso non crea un’attività.

Lavoro e area personale vengono esaminati separatamente. Ogni risultato è un’attività discreta nella rispettiva area, con una breve spiegazione e i link alle fonti. La routine non cerca due volte la stessa cosa nella stessa settimana e non ti mostra due volte la stessa pagina. Se scegli **Non serve** e indichi un motivo, la aiuti a orientarsi; se lo fai due volte sullo stesso argomento, smette di proportelo. **Fallo** su un risultato serve solo a leggere e preparare una bozza: per iscriversi o inviare qualcosa aspetta la tua autorizzazione.

Le ricerche usano solo parole semplici in inglese, parole dagli argomenti del tuo riepilogo e l’anno corrente o il prossimo, per esempio «sovvenzione per l’innovazione per una piccola azienda software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi orientano la ricerca, ma la routine continua a usare il proprio codice e non cambiano mai cosa può inviare una ricerca.

Le ricerche passano dal servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite per il numero di ricerche e per l’uso dell’IA, e si interrompe quando lo raggiunge.

Finché una routine basata su un modello mantiene le istruzioni originali, funziona con il proprio codice e non usa il tuo piano IA. Per esempio, Pulizia spam elenca prima, usando il codice, le nuove email di mittenti sconosciuti e fa una breve domanda alla tua IA solo se ne trova. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi il nome, le istruzioni originali restano. Se modifichi le istruzioni, la routine funzionerà come qualsiasi altra, usando le tue parole.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività, con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e al massimo una bozza, non un’attività per persona. In **Modifica**, **Torna al modello** ripristina le istruzioni originali.

## Come funziona una routine

All’orario stabilito, la tua Machine legge ciò che serve, come messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con la spiegazione oppure **Non ha funzionato** con il motivo. Un’esecuzione che termina senza un risultato è considerata non riuscita, mai completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e i siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca: indirizzi di pagine normali e siti conosciuti, mai indirizzi inventati per trasmettere ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo che confermi nell’attività corrispondente.

Se il compito di una routine prevede un post o un messaggio, la routine svolge tutto fino a quel passaggio e mostra la bozza, per esempio **Da pubblicare su X:**. Dopo un’esecuzione effettiva, la bozza diventa un’attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se la tua Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina dove puoi farlo tu.

L’attività viene creata nell’area dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda. Non ti viene mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, scelte in base a ciò che fa la routine. Legge per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai sì che una routine invii o modifichi qualcosa.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono compressi in un’anteprima breve. **Mostra altro**, oppure un tocco sul risultato, lo apre.

Ogni esecuzione ricorda il risultato precedente e può quindi indicare cosa è cambiato.

Dopo un’esecuzione riuscita, la tua Machine può scrivere per sé una ricetta per le operazioni di lettura che si ripetono, come quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima usando codice semplice, poi l’IA seleziona ciò che conta e lo riassume, usando meno token. Una ricetta si limita a leggere. Se smette di funzionare, l’esecuzione procede da sola e la corregge. La ricetta compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni in cui non viene eseguita

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, solo quella più recente. Ogni data viene elaborata una volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e attendono quando l’utilizzo del tuo piano IA è basso, come tutti i processi in background. **Esegui ora** avvia subito la routine, prima di quelle pianificate. Il risultato compare sulla scheda quando è pronto. Se un’esecuzione si blocca o non riesce a partire quel giorno, viene indicata come non riuscita e la routine riprova all’esecuzione successiva.

## Modifica o interrompi la routine

Le opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, senza modificare l’orario né i risultati già ottenuti. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer puoi anche premere Esc o fare clic fuori per annullare.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta com’era finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se usi **Chiedi modifiche** sull’attività di una routine o scrivi nella sua chat, e la tua nota riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare sull’attività e nella chat, sotto la risposta. Puoi vedere cosa cambierà nelle istruzioni della routine, che verranno modificate solo quando tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la modifica riguarda solo quella bozza, non viene proposta alcuna modifica alla routine.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare una routine e la tua Machine si occupa del resto.

Se hai più esperienza, puoi anche far eseguire alla routine i tuoi comandi sulla tua Machine: dal menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue un comando per primo, nella relativa cartella o, se non ne indichi una, nella cartella home. Il comando può durare al massimo il numero di secondi impostato. L’output viene passato all’esecuzione, che lo usa per lavorare. Se non aggiungi istruzioni, l’output diventa il risultato.

**Verifica** usa il risultato come input dopo l’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio di verifica. Se non riesce un comando Recupera dati, il risultato è lo stesso.

Un comando deve stare su una riga e viene eseguito senza shell: niente pipe o variabili. I passaggi di script sono tuoi e si configurano solo nella tua dashboard. Anche un’esecuzione di prova e **Provalo** eseguono Recupera dati e lo indicano, ma non inviano né conservano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job pianificati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine, sotto **Suggerito**, quelli adatti. Ognuno è stato eseguito una volta, quindi puoi vedere un risultato reale.

Mantiene le tue correzioni al job e omette ciò che ha inviato o pubblicato. Se un job eseguiva uno script o leggeva dati raccolti da uno script, lo include come Recupera dati. **Aggiungi** lo trasforma in una routine, mentre **No, grazie** impedisce che quel job venga proposto di nuovo. Un job che ti ricordava di fare qualcosa viene invece proposto in Attività come attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi altra routine usando **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un weekend tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Possono esserci al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a quello che fai

La tua Machine individua anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta ripetuta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le comunicazioni della scuola e delle attività extrascolastiche al tuo partner. Un riepilogo settimanale gli evita di inoltrarle;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo per il team, un breve aggiornamento prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: un riepilogo di notizie basato solo sulle newsletter che ricevi, mai un riepilogo generico. Se non trova attività adatte, non propone nulla.

La ricerca avviene al massimo una volta al giorno e genera al massimo un nuovo suggerimento a settimana, senza notifiche. **No, grazie** impedisce che il suggerimento venga riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così Lavoro e area personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono arenate».
