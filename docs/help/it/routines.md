---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a4464241bbed8708
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non specifichi un orario, la routine viene eseguita alle 8:00. Fa fede l’orologio della tua Machine. Alla prima esecuzione, le viene assegnato un nome breve.

Prima **Aggiungi** esegue una prova, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può anche avviarsi quando arriva un messaggio. Inizia con «ogni volta che», poi descrivi cosa succede, aggiungi una virgola e scrivi cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se è già stato segnalato e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova viene eseguita con **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata, senza eseguire nulla. Se la posta in arrivo è molto trafficata, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fino a che punto è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da dove iniziano. **Verifica con la cronologia** sulla scheda la esegue di nuovo. Sulla scheda, **Quando** e la descrizione di cosa succede prendono il posto della frequenza.

Controlla email e chat, a meno che tu non indichi un servizio («su Slack», «via email») o le riunioni («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quelli. Specifica un’azienda, Work o Personal per restare in quell’area.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, su ciò che arriva inizialmente da un account appena collegato, sui tuoi messaggi o su qualsiasi contenuto creato da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno avviata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze vengono mostrate in un’attività, come per qualsiasi routine.

Prima vengono applicati controlli semplici: il tipo di messaggio, chi l’ha inviato e la sua area. Solo quando le tue istruzioni richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una stessa conversazione avviano una sola esecuzione, e una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto Slack conta come una conversazione; un canale viene suddiviso in base ai thread. Una nuova risposta di un cliente in una conversazione Intercom conta come un nuovo messaggio e viene letta dal piccolo modello. Se un’esecuzione è ancora in attesa, prende in considerazione anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. **Cambia quando** offre queste opzioni in Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando hai esaurito le esecuzioni giornaliere, la scheda indica In pausa per oggi e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Con Nessun limite, restano comunque validi il limite giornaliero di messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Si applica anche il budget giornaliero di utilizzo della singola routine: quando si esaurisce, la routine viene messa in pausa fino al giorno successivo.

**Cambia quando** permette di passare da una frequenza alle istruzioni «ogni volta che…». **Metti in pausa** interrompe i controlli; dopo **Riprendi**, la routine riparte dai messaggi successivi.

## Modelli

In fondo a Routine, **Modelli** permette di attivare con **Aggiungi** una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di cambiare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge, proprio come **Aggiungi** qui. Se tocchi **No, grazie**, non viene più proposta. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link di disiscrizione con un clic della mailing list oppure, se è attivo l’invio, invia dal tuo indirizzo un’email di disiscrizione. Altrimenti, The Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se devi accedere, superare un CAPTCHA o scegliere un’opzione, te ne occupi tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare di creare attività per una mailing list, ma continuare a riceverne le email? Scrivi «Questa lista non richiede attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre un metodo di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo segnala come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato quando apri la posta. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** mostra un link per segnalarle in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un «Re:» conta come conversazione solo in un thread a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Non ti verrà chiesto di nuovo se hai scelto **Non è spam** per un mittente in quella casella. Se un mittente che hai segnalato come spam, nell’attività o nella posta, riesce di nuovo a raggiungere quella casella, apparirà nella prossima attività come **Già segnato come spam**, con **Spam** già selezionato. Ti basta un tocco per confermare.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate di nuovo ogni volta. Anche le email che hai spostato tu nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non rispondi di sì in [Parla](talk-live.md). Tocca un mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Per Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo cosa fare per i mittenti per cui hai già deciso. Se in un giorno non ci sono newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come fatto**.

**Riepilogo giornaliero** raccoglie in un’unica attività, una volta al giorno, le poche parti delle newsletter che vale la pena leggere. Per ognuna, una riga spiega perché potrebbe interessarti. Tocca una voce per leggere l’email oppure usa **Apri nella tua posta**. Considera solo le newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è niente di interessante, non viene creata alcuna attività.

Impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** per ogni suggerimento. Sulla scheda della routine, le categorie selezionate sono indicate sotto **Più su** e **Meno su**. Puoi rimuoverne una con × o aggiungerne di tue. Quelle tratteggiate sono state individuate dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su ciascuna, con un limite giornaliero per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le istruzioni, la routine funziona come qualsiasi altra, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nel canale in cui comunichi di solito, per esempio la chat WhatsApp o il thread email, nella lingua della persona. Il messaggio parte solo quando lo invii. Se quel giorno non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono presi dai tuoi calendari (gli eventi compleanno di Google e il calendario Compleanni, letto ogni mattina anche se non sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday associato a una persona nel Graph. Se non è ancora stato trovato nessun compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine la apre nel proprio browser, scorre la pagina finché non sono stati caricati tutti i mesi e legge il nome e la data di compleanno di ogni amico. Ti mostra quanti ne ha trovati e chi corrisponde alle persone nel tuo Graph per nome e cognome. I nomi associati a più di una persona vengono ignorati e inseriti nell’elenco.

Solo **Salva** li conserva, nella pagina di ogni persona: la data di compleanno e la foto del profilo Facebook, se la persona non ha ancora una foto. Le date di compleanno e le foto che imposti lì restano invariate. Una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al posto tuo.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver toccato Salva: per ognuno vengono aggiunti il nome e la data di compleanno, senza mai condividerli con una Fleet di lavoro. I nomi già presenti nel tuo Graph, o appartenuti a persone che hai eliminato definitivamente, vengono ignorati. I promemoria di compleanno continuano a essere creati solo per le persone a cui scrivi.

**Annulla** nell’attività rimuove esattamente quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge ogni mese le ricevute, le fatture e le notifiche di rinnovo, poi raccoglie gli abbonamenti in un’unica attività: per ognuno indica il costo, la prossima data di addebito e un avviso se sta per terminare una prova o se il prezzo aumenta. Elenca solo quelli di cui è sicura. Se non ne trova, non viene creata alcuna attività.

Per ognuno, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo per quelli che tieni, a meno che il prezzo non cambi. **Disdici** mostra la pagina di disdetta o una bozza che chiede di annullare l’abbonamento; la bozza parte solo quando la invii. Tra un controllo e l’altro, verifica ogni giorno se una prova o un rinnovo comporterà un addebito entro 7 giorni e, in tal caso, crea un’attività.

Per completare l’operazione sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine esegue l’operazione nel proprio browser e ti chiede conferma per qualsiasi azione che vada oltre ciò che hai chiesto (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona a te vicina, solo quando c’è un motivo concreto. Nella scheda, scegli le persone da includere da un breve elenco di contatti con cui comunichi direttamente, in entrambe le direzioni e da mesi, oppure tocca **Qualcun altro** per cercare nel tuo Graph chiunque altro, per nome o indirizzo. Invio aggiunge il risultato migliore; Esc chiude. I contatti di lavoro e i colleghi non compaiono. Tocca × per rimuovere una persona.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che hanno condiviso, anche nel riepilogo sulla loro pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità riguarda una data futura, come un trasloco il mese prossimo, viene ricontrollata subito dopo quella data, insieme ai messaggi più recenti. Per ogni occasione viene creata un’attività con il motivo e una breve bozza nel canale in cui comunichi di solito, nella lingua della persona. Il messaggio parte solo quando lo invii. Se non c’è niente da dire, non viene creata alcuna attività.

Invia al massimo due promemoria a settimana e uno per persona al mese, e non ne invia nessuno a chi hai sentito di recente. Se tocchi **Non serve** su un promemoria, per quella persona passa più tempo prima del successivo, e l’intervallo aumenta ogni volta.

Non invia mai notifiche e resta nell’area personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai su attività lavorative (ciò che è arrivato sui tuoi account di lavoro o una promessa o un fatto sul lavoro) e, se possibile, prepara le bozze in una conversazione fuori dal lavoro.

**Occasioni di seconda mano** controlla una ricerca su un sito di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «sotto i 300, entro 30 km, senza “da riparare”». Ogni ricerca ha una routine dedicata, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e le parole da escludere, con semplici regole di codice.

Apre ogni nuovo annuncio che supera i controlli. La tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci migliori vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi annunci vengono aggiunti in cima, il conteggio aumenta e ricevi di nuovo una notifica, perché le buone occasioni vanno a ruba. Segna l’attività come completata e il prossimo annuncio ne avvia una nuova. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è moderata e poco costosa: legge i risultati della ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA e una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo antirobot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera il controllo tu stesso; la routine riproverà alla prossima esecuzione. The Machine non accede né supera controlli al posto tuo e non contatta mai i venditori, non fa offerte e non acquista.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. **Cambia quando** permette di scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e rileva gli acquisti che ripeti, come caffè, cibo per animali o vitamine. Quando è probabile che ti serva di nuovo un articolo, crea un’attività che ne indica il nome, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il checkout del negozio](shop.md) con lo stesso articolo e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina dell’articolo. Controlla l’ordine e paga sulla pagina del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo a intervalli regolari. Un acquisto occasionale o un intervallo insolito non crea un’attività. Per ora, legge i negozi che usano Shopify. Per ogni esecuzione, la tua IA legge le nuove email d’ordine di questi negozi e pone una sola breve domanda. Queste attività non inviano mai notifiche. Se ordini di nuovo l’articolo, l’attività aperta viene chiusa.

**Unire i puntini** esamina una volta a settimana i tuoi thread recenti, mettendoli a confronto per trovare attività che emergono solo collegando conversazioni diverse. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Le aree lavoro e personale non vengono mai mescolate. Se il collegamento è poco chiaro, la data è già passata o l’argomento è già incluso in un’attività, non ne viene creata una. I thread già collegati non vengono riutilizzati. Se in una settimana non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi in una settimana pone alla tua IA solo poche brevi domande. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Scoperte** cerca sul web, una volta a settimana, informazioni che potrebbero cambiare il tuo modo di agire: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema presente nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. È normale non trovare nulla; in quel caso non viene creata alcuna attività.

Le aree lavoro e personale vengono esaminate separatamente. Ogni scoperta crea un’attività senza urgenza nella rispettiva area, con una breve spiegazione e i link alle fonti. Non cerca due volte la stessa cosa in una settimana e non ti mostra mai due volte la stessa pagina. **Non serve**, insieme a un motivo, aiuta a indirizzare le ricerche. Due indicazioni sullo stesso argomento interrompono le ricerche su quel tema. **Fallo** su una scoperta avvia solo la lettura e la preparazione di una bozza; per iscriversi o inviare qualcosa, ti chiede prima l’autorizzazione.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del tuo riepilogo e l’anno in corso o quello successivo, come «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Modificando le istruzioni, puoi influenzare cosa cerca, ma la routine continua a usare il proprio codice, che non modifica mai i dati inviati a una ricerca.

Le ricerche passano dal motore di ricerca web già disponibile sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello conserva le istruzioni originali, funziona con il proprio codice e non usa il tuo piano IA. Pulizia spam, per esempio, elenca prima nel codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi il nome, le istruzioni restano invariate. Se modifichi le istruzioni, la routine funziona come qualsiasi altra, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, ottieni il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che serve, per esempio i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) o **Non ha funzionato** (con il motivo). Se un’esecuzione termina senza un risultato, viene considerata non riuscita, mai completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano, rispondono, pubblicano o modificano nulla. Aprono le pagine trovate nei contenuti letti o in una ricerca, gli indirizzi di pagine semplici e i siti più noti. Non aprono mai un indirizzo inventato per inserirci ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo la tua conferma nell’attività.

Se il compito di una routine termina con un post o un messaggio, la routine esegue tutto il lavoro fino a quel passaggio e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo una vera esecuzione, la bozza diventa un’attività da approvare; una prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Pubblica il contenuto dal risultato. Se The Machine non può farlo al posto tuo, il pulsante apre la pagina in cui puoi procedere.

L’attività viene creata nell’area dell’account da cui partirà, per esempio Work per l’account X della tua azienda, così non ti chiede mai di spostarla.

Un’esecuzione può usare le tue [skill](skills.md) attive, selezionate in base al compito della routine: vengono lette per intero solo quelle pertinenti. Il risultato le indica sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le routine sono raccolte sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve; **Mostra altro**, o un tocco sul risultato, lo apre.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato nel frattempo.

Dopo un’esecuzione riuscita, la tua Machine può creare una ricetta per le operazioni di lettura che si ripetono ogni volta, per esempio quali email o modifiche di GitHub controllare. Nelle esecuzioni successive, prima applica la ricetta con semplici regole di codice; poi l’IA sceglie ciò che conta e lo scrive, usando meno token. La ricetta si limita a leggere. Se smette di funzionare, l’esecuzione procede da sola con la lettura e la corregge. La trovi sotto **Avanzate: passaggi di script**, nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta la più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa se il budget di utilizzo del tuo piano IA è basso, come per tutte le attività in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni programmate. Il risultato appare sulla scheda quando è pronto. Se un’esecuzione si blocca o non riesce a partire quel giorno, viene indicata come non riuscita e la successiva ci riprova.

## Modifica o interrompi

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** permette di cambiare il nome e le istruzioni; la frequenza e i risultati già ottenuti restano invariati. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni offrono **Salva** e **Annulla**. Sul computer puoi annullare anche premendo Esc o facendo clic fuori.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Quando usi **Chiedi modifiche** nell’attività di una routine, o scrivi nella sua chat, e la nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**, sia nell’attività che nella chat, sotto la risposta. Mostra cosa cambierebbe nelle istruzioni della routine, che cambia solo quando tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la correzione riguarda solo quella bozza, non viene proposta alcuna modifica.

## Avanzate: passaggi di script

Non serve uno script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Per gli utenti esperti, una routine può anche eseguire i tuoi comandi sulla tua Machine: nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella, oppure nella cartella home se il campo è vuoto, per il numero di secondi specificato al massimo. Ciò che stampa viene passato all’esecuzione. Se non ci sono istruzioni, ciò che stampa è il risultato.

**Verifica** riceve il risultato come input al termine dell’esecuzione. Se termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio del controllo. Anche un comando Recupera dati non riuscito mostra lo stesso messaggio.

Un comando deve stare su una sola riga ed è eseguito senza shell: niente pipe o variabili. I passaggi di script sono tuoi e si impostano solo dal tuo dashboard. Anche una prova e **Provalo** eseguono Recupera dati e lo indicano; non inviano né conservano nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli compatibili, sotto **Suggerito**. Ognuno è già stato eseguito una volta, quindi puoi vedere un risultato reale.

Mantiene le tue correzioni al job ed esclude ciò che ha inviato o pubblicato. Se un job ha eseguito uno script o ha letto dati raccolti da un job con script, lo aggiunge come comando Recupera dati. **Aggiungi** lo trasforma in una routine; **No, grazie** impedisce di proporti di nuovo quel job. Se un job ti ricordava di fare qualcosa, viene invece proposto in To-dos come attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine usando **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Possono essere in attesa al massimo tre suggerimenti. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a quello che fai

La tua Machine nota anche le attività che svolgi con regolarità e te le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta, tre o più volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii con regolarità, per esempio un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui gli altri scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, per esempio le email della scuola o del club al tuo partner: un riepilogo settimanale per quella persona evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Può essere un riepilogo del team, una nota preparatoria prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: un riepilogo di notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non propone niente.

Controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** impedisce che il suggerimento venga riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, quindi le aree lavoro e personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che chiudi con regolarità viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
