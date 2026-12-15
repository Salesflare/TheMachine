---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola con regolarità, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: c8e833890b9be29a
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: "ogni lunedì alle 9, riepiloga le mie trattative aperte" oppure "ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere". Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario si basa sull’ora della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di tenere la routine. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova parole diverse o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può essere eseguita anche quando arriva un messaggio. Inizia con "ogni volta che", poi indica cosa succede, una virgola e cosa fare: "ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono già segnalazioni e prepara un messaggio di follow-up". Aggiungi una condizione con "solo se": "ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio".

Il test è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata. Non viene eseguito nulla. Se la posta in arrivo è piena, controlla gli ultimi qualche centinaio di messaggi e indica fino a quando è riuscita ad arrivare. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando. **Verifica con la cronologia** sulla scheda della routine ripete il test. La scheda mostra **Quando** e cosa succede, al posto della frequenza.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato e il risultato mostra cosa ha letto e cosa ha tralasciato. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** in Impostazioni > Skills. Sulla scheda viene indicato il nome della skill.

La routine controlla email e chat, a meno che le tue parole non indichino un servizio ("su Slack", "via email") o una riunione ("un invito a una riunione"). Indica un indirizzo o un dominio ("chiunque abbia un indirizzo su acme.com") per controllare solo quelli. Indica un’azienda, Work o Personal per restare in quell’ambito.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, su ciò che arriva la prima volta che colleghi un account, sui tuoi messaggi o su contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze restano in attesa in un’attività, come per qualsiasi routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo quando le tue parole richiedono una valutazione, per esempio "segnala un bug", un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una stessa conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione, mentre un canale viene suddiviso in base ai thread. Una nuova risposta del cliente in una conversazione Intercom conta come un nuovo messaggio e il piccolo modello legge quella risposta. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando esaurisci le esecuzioni giornaliere, la scheda mostra In pausa per oggi e conta i messaggi tralasciati. Aumentando il limite, la routine riparte subito.

Con Nessun limite, restano validi il limite giornaliero di messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Si applica anche il budget giornaliero di utilizzo di ogni routine: quando si esaurisce, la routine viene messa in pausa fino al giorno dopo.

**Cambia quando** alterna una frequenza alle istruzioni del tipo "ogni volta che...". **Metti in pausa** interrompe i controlli; dopo **Riprendi**, la routine riparte dai messaggi che arrivano da quel momento.

## Modelli

In fondo a Routine, sotto **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine. Con **Modifica** puoi cambiarle o modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente almeno 5 email nello spam. **Attiva** la aggiunge, come fa **Aggiungi** qui. Se selezioni **No, grazie**, non verrà più proposta. Lo stesso vale per un modello che avevi già.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link per annullare l’iscrizione con un clic oppure, se l’invio è attivo, l’email di disiscrizione inviata dal tuo indirizzo. Altrimenti The Machine si disiscrive dalla pagina della newsletter usando il proprio browser. Se la pagina richiede l’accesso, un captcha o altre scelte, devi occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi solo evitare che una lista generi attività, ma continuare a ricevere le sue email, scrivi "Da questa lista non devono mai arrivare attività" nella chat di una delle email.

Le ricevute, gli ordini e le notifiche di pagamento vengono ignorati. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non ha una procedura per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email di mittenti sconosciuti che sembrano spam. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata e Gmail lo segna come spam. La routine controlla ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Mentre l’attività è aperta, lo spam nuovo viene aggiunto alla stessa.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso **Spam** apre un link per segnalarle in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account email, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Per mittente sconosciuto si intende una persona a cui non hai mai scritto. Un "Re:" conta come conversazione solo in un thread in cui hai scritto. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Non ti verrà chiesto di nuovo se hai già selezionato **Non è spam** per un mittente in quella casella. Se un mittente che hai segnato come spam, nell’attività o nella casella, riesce a raggiungerla di nuovo, l’email appare nell’attività successiva con l’indicazione **Già segnato come spam** e **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email inviate tramite un gruppo o una mailing list vengono valutate da capo ogni volta. Anche le email che hai spostato tu nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non rispondi di sì in [Parla](talk-live.md). Tocca un mittente per leggere prima l’email: resterà come non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. In Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona una volta al giorno, in un’unica attività, alcune newsletter che potrebbero interessarti. Per ognuna spiega in una riga perché è rilevante per te. Toccala per leggere l’email oppure usa **Apri nella tua posta**. Solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è nulla di interessante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi come non letto, e dalle opzioni **Altri così** e **Meno così** su ogni elemento. Gli argomenti usati per la selezione sono indicati sulla scheda della routine, sotto **Più su** e **Meno su**. Rimuovili con × o aggiungine di tuoi. Gli argomenti tratteggiati sono stati dedotti dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno per contenere i costi. **Cambia quando** imposta l’orario. Se modifichi le istruzioni, la routine viene eseguita in base a esse, come qualsiasi altra routine.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve augurio nella chat che usi di solito con quella persona, per esempio la sua chat WhatsApp o il thread email, nella sua lingua. L’augurio parte solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata un’attività.

I compleanni provengono dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, che viene letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in proprio e da un campo data chiamato Birthday su una persona nel Graph. Se nessuna di queste fonti contiene ancora un compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerla.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e chi corrisponde a persone nel tuo Graph in base al nome e al cognome. Se più persone hanno lo stesso nome, vengono ignorate e incluse nell’elenco.

Solo **Salva** li aggiunge alla pagina di ogni persona: il compleanno e, se non ha ancora una foto, la sua immagine del profilo Facebook. Il compleanno o la foto che hai impostato lì restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non rilegge la pagina da sola: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Le persone che non sono presenti nel tuo Graph vengono conteggiate e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte insieme, anche dopo aver toccato Salva: ognuna con nome e compleanno, mai condivisi con una Fleet di lavoro. Se il nome è già presente nel tuo Graph, o apparteneva a una persona che hai eliminato in modo permanente, viene ignorato. I promemoria di compleanno restano disponibili solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente quelle persone, anche dopo aver usato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso quando finisce una prova o aumenta il prezzo. Elenca solo quelli di cui è sicura. Se non ne trova, non viene creata un’attività.

Per ogni abbonamento scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo di mantenere quelli che tieni, a meno che il prezzo non cambi. **Disdici** apre la pagina per annullare l’abbonamento oppure prepara una bozza in cui chiedi di annullarlo. La bozza parte solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività se una prova o un rinnovo viene addebitato entro 7 giorni.

Per completare l’operazione sul sito, per esempio per passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta è la tua autorizzazione: The Machine esegue l’operazione nel proprio browser e ti chiede conferma per qualsiasi azione che non hai richiesto (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, solo quando c’è un motivo concreto. Nella scheda, scegli le persone da includere da un breve elenco di contatti con cui comunichi tu, in entrambe le direzioni e da mesi. Oppure tocca **Qualcun altro** per cercare per nome o indirizzo chiunque nel tuo Graph. Premi Invio per aggiungere il risultato principale o Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Rimuovi una persona con ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che hanno condiviso, anche nel riepilogo sulla loro pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le novità con una data futura, come un trasloco previsto per il mese prossimo, vengono ricontrollate appena dopo quella data, insieme ai messaggi più recenti. L’attività indica il motivo e contiene un breve messaggio preparato nella chat che usi di solito con quella persona, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

La routine invia al massimo due promemoria a settimana e uno al mese per persona. Non ne invia a chi hai sentito di recente. Se selezioni **Non serve** su un promemoria, la routine aspetta più a lungo prima di proporti di nuovo quella persona, e ogni volta allunga ulteriormente l’attesa.

Non invia mai notifiche e resta nell’ambito Personal: non viene mai condivisa con una Fleet di lavoro, non si basa mai su attività lavorative, come contenuti arrivati sui tuoi account Work o promesse e fatti legati al lavoro, e prepara i messaggi in una conversazione personale, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di prodotti di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, come "meno di 300, entro 30 km, niente ‘per ricambi’". Ogni ricerca è una routine separata, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore la routine apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole da escludere, usando codice semplice.

Apre ogni nuovo annuncio che supera i filtri e la tua IA ne valuta le condizioni dalla foto e dalla descrizione, e il venditore dalle recensioni, dalla valutazione e dall’età dell’account. Le occasioni migliori finiscono in un’unica attività, ognuna con foto, titolo, prezzo e un verdetto di una riga. Toccane una per aprire l’annuncio nel browser di The Machine.

Mentre l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi di nuovo una notifica, perché le offerte migliori vanno a ruba. Quando segni l’attività come completata, la prossima occasione avvia una nuova attività. Se un controllo non trova nulla di interessante, non cambia nulla.

La routine limita le operazioni per restare leggera e contenere i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione, con una pausa tra uno e l’altro, e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna come già visti quelli restanti, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo ant robot o impedisce la lettura, l’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o completa il controllo da lì: la routine rileggerà la pagina alla prossima esecuzione. The Machine non accede mai né risolve i controlli al tuo posto e non contatta venditori, non fa offerte e non compra.

Con **Modifica ricerca** sulla scheda della routine puoi inserire un nuovo indirizzo o cambiare i filtri. **Cambia quando** imposta un’altra frequenza, per esempio "ogni 6 ore".

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli acquisti ricorrenti, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di riordinarli, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, quando The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina del prodotto. Controlla e paga sul sito del negozio. The Machine non compra mai nulla al tuo posto.

Servono almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto isolato o un intervallo insolito non genera un’attività. Per ora la routine legge i negozi che usano Shopify. La tua IA legge solo le nuove email d’ordine di quei negozi e pone una breve domanda per esecuzione. Queste attività non inviano mai notifiche. Quando ordini di nuovo il prodotto, l’attività aperta viene chiusa.

**Unire i puntini** mette a confronto una volta a settimana i tuoi thread recenti e cerca attività che emergono solo collegando thread diversi. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi collegati e una bozza o un piano pronto. Gli ambiti Work e Personal non vengono mai uniti. Un collegamento poco attendibile, una data già passata o un’attività che copre già la questione non generano nuove attività. I thread già collegati una volta non vengono collegati di nuovo. Se in una settimana non emerge nulla di chiaro, la routine mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi una settimana richiede alla tua IA poche brevi domande. **Esegui ora** avvia subito la routine. Con **Provalo** in **Modifica** vedi cosa creerebbe, senza creare attività.

**Scoperte** cerca sul web una volta a settimana novità che potrebbero cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti alla tua attività, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. È normale che non trovi nulla: in quel caso non viene creata un’attività.

Gli ambiti Work e Personal vengono controllati separatamente e ogni scoperta diventa un’attività discreta nell’ambito corrispondente, con una breve spiegazione e link alle fonti. La routine non cerca due volte la stessa cosa nella stessa settimana e non ti mostra due volte la stessa pagina. Se selezioni **Non serve** e ne indichi il motivo, la ricerca si orienta di conseguenza. Due scoperte sullo stesso argomento la fermano. Con **Fallo** su una scoperta, la routine si limita a leggere e preparare una bozza: per registrarti o inviare qualcosa aspetta la tua autorizzazione.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del tuo riepilogo e riferimenti temporali a quest’anno o al prossimo, per esempio "finanziamento per l’innovazione per una piccola azienda di software". Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi orientano la ricerca, ma la routine continua a usare il proprio codice e non cambiano mai cosa può inviare una ricerca.

Le ricerche usano il servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA, e si ferma quando lo raggiunge.

Finché una routine di un modello mantiene le istruzioni del modello, usa il proprio codice e non il tuo piano IA. Per esempio, Pulizia spam elenca prima in codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi le istruzioni, la routine viene eseguita in base a esse, come qualsiasi altra routine.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, ottieni il risultato e al massimo una bozza, non un’attività per ogni persona. In **Modifica**, **Torna al modello** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario previsto, la tua Machine legge ciò che serve, come messaggi, riunioni e Graph, e inserisce il risultato nella pagina Routine. Ogni risultato mostra **Pronta**, **Niente di nuovo** con il motivo oppure **Non ha funzionato** con il motivo. Un’esecuzione che termina senza risultato viene conteggiata come non riuscita, mai come completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano né modificano nulla. Aprono pagine trovate nei contenuti letti o in una ricerca, indirizzi di pagine normali e siti noti. Non aprono mai indirizzi creati per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo la tua conferma nell’attività.

Quando il lavoro di una routine prevede la pubblicazione di un post o l’invio di un messaggio, la routine esegue i passaggi precedenti e mostra la bozza, per esempio **Post che verrebbe pubblicato su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. Sotto trovi **Dalla tua routine**, che apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non lo pubblica. Pubblicalo dal risultato. Se The Machine non può pubblicarlo al tuo posto, il pulsante apre la pagina in cui puoi farlo.

L’attività viene assegnata all’ambito dell’account da cui partirà, per esempio Work per l’account X della tua azienda, così non ti verrà chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, scelte in base a ciò che fa la routine: vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima. Tocca **Mostra altro** o il risultato per aprirlo.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scrivere una ricetta per automatizzare la lettura che si ripete ogni volta, per esempio quali email o modifiche su GitHub controllare. Nelle esecuzioni successive, la ricetta viene usata per prima e in codice semplice. L’IA seleziona solo ciò che conta e lo scrive, usando meno token. La ricetta si limita a leggere. Se smette di funzionare, la routine legge da sola e la corregge. La ricetta appare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni senza esecuzioni

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita solo la più recente, una volta. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa se l’utilizzo del tuo piano IA è basso, come per tutte le attività in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni pianificate. Quando il risultato è pronto, appare sulla scheda. Se una routine si blocca o non riesce ad avviarsi quel giorno, viene indicata come non riuscita e la prossima esecuzione riprova.

## Modifica o interruzione

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni; la frequenza e i risultati precedenti restano invariati. **Cambia quando** imposta una nuova frequenza in parole tue, per esempio "ogni giorno feriale alle 8". Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer puoi annullare anche premendo Esc o facendo clic fuori.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra lì il risultato. La routine resta invariata fino a quando non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Per aggiungerne un’altra, fermane una.

Quando usi **Chiedi modifiche** nell’attività di una routine, o scrivi nella sua chat, e la tua nota riguarda tutte le esecuzioni, per esempio "non usare mai emoji", l’attività propone **Cambia anche la routine**, nell’attività e nella chat sotto la risposta. Mostra le modifiche alle istruzioni della routine, che cambiano solo se tocchi **Cambiala**. **Lasciala così** non apporta modifiche. Se la correzione riguarda solo quella bozza, non viene proposta alcuna modifica.

## Avanzate: passaggi di script

Non serve scrivere uno script: spiega con parole tue cosa deve fare una routine e la tua Machine si occupa del resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯ seleziona **Avanzate: passaggi di script**. **Modifica** li mostra solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella o, se non ne indichi una, nella cartella home, per il numero di secondi indicato. Il testo prodotto viene usato dall’esecuzione. Se non scrivi altre istruzioni, quel testo diventa il risultato.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio prodotto dal controllo. Anche un comando Recupera dati non riuscito mostra lo stesso messaggio.

Un comando deve stare su una riga e viene eseguito senza shell: niente pipe o variabili. Gli script sono tuoi e si configurano solo sul tuo pannello di controllo. Le esecuzioni di prova, incluso **Provalo**, eseguono anche Recupera dati e lo indicano, ma non inviano né conservano nulla. Una routine non invia mai nulla, quindi i passaggi di script devono limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in precedenza avevi programmato job in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli adatti sotto **Suggerito**. Ogni job è stato eseguito una volta, così puoi vedere un risultato reale.

La routine mantiene le correzioni che hai apportato al job ed esclude ciò che il job ha inviato o pubblicato. Se un job eseguiva uno script, o leggeva dati raccolti da uno script, li riporta come Recupera dati. **Aggiungi** lo trasforma in una routine. **No, grazie** fa sì che la routine non proponga più quel job. Se un job ti ricordava di fare qualcosa, su Attività viene proposto invece come attività ricorrente.

Prima di aggiungere un suggerimento, **Modifica** e **Cambia quando** nel menu ⋯ permettono di cambiarlo come qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali per mostrare risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base alle tue attività

La tua Machine nota anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di fila, per esempio "riepiloga i ticket di assistenza aperti" ogni lunedì;
- un’email che invii con regolarità, per esempio un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, per esempio quelle della scuola e delle attività extrascolastiche al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi con regolarità, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio "Richiesta 4 volte di fila" oppure "6 email inoltrate a Sam in 3 settimane", ed è stato eseguito una volta per mostrarti un risultato reale. Può essere il riepilogo del team, un breve rapporto prima della riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

La routine propone solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo di notizie basato solo sulle newsletter che ricevi, mai uno generico. Se non trova nulla di adatto, non mostra suggerimenti.

Controlla al massimo una volta al giorno e aggiunge al massimo un nuovo suggerimento a settimana, senza notifiche. **No, grazie** fa sì che quel suggerimento non venga riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così Work e Personal non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi con regolarità viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per "pagare l’affitto il primo del mese" e una routine per "ogni venerdì, dimmi quali trattative si sono arenate".
