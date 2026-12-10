---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: daa701b14e5e2599
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, fammi il riepilogo delle trattative aperte» oppure «ogni mattina feriale, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario segue quello della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi **Aggiungi** la avvia con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

Nella parte inferiore di Routine, sotto **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30. Pulizia spam viene eseguita ogni ora, Occasioni di seconda mano ogni 3 ore e Abbonamenti e prove una volta al mese. La scheda mostra il testo della routine, come per tutte le altre. Con **Modifica** puoi cambiarne il testo o il nome.

Quando ricevi molte newsletter e Pulizia newsletter è disattivata, cioè almeno 25 in una settimana da almeno 5 mittenti, sopra le tue attività compare una riga che indica quante ne hai ricevute e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo se hai spostato manualmente nello spam almeno 5 email in una settimana. **Attiva** la aggiunge come fa qui **Aggiungi**. Con **No, grazie** la routine non viene più proposta. Non vengono riproposti nemmeno i modelli che avevi già rifiutato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, la routine usa il link di disiscrizione in un clic oppure, se l’invio è attivo, invia un’email di disiscrizione dal tuo indirizzo. Altrimenti, la tua Machine si disiscrive dalla pagina della lista nel proprio browser. Se la pagina richiede un accesso, un captcha o delle scelte, dovrai occupartene tu: la riga spiega perché e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare di ricevere attività da una lista, ma continuare a riceverne le email? Nella chat di una di quelle email scrivi «Non serve creare attività per questa lista».

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non ha un’opzione di disiscrizione, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email di mittenti sconosciuti che sembrano spam. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo contrassegna come spam. La routine controlla ogni ora, così di solito lo spam è già stato individuato quando arrivi. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** mostra un link per contrassegnare l’email come spam in Gmail e la tua Machine ricorda che il mittente è spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è considerato sconosciuto se non gli hai mai scritto. Un «Re:» viene considerato una conversazione solo in una discussione a cui hai scritto. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, sono attribuite a chi le ha scritte, mai al gruppo.

Se scegli **Non è spam** per un mittente, non ti verrà più chiesto di valutarlo in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella tua casella di posta, riesce a inviarti di nuovo un’email, la ritrovi nell’attività successiva con l’indicazione **Già segnato come spam** e l’opzione **Spam** già selezionata. Basta un tocco per confermare.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate da zero ogni volta. Anche le email che hai spostato tu nello spam aiutano la routine a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Con Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che hai aperto l’email. Non ti verrà chiesto di nuovo di valutare i mittenti su cui hai già deciso. Se in un giorno non ci sono newsletter o spam, non viene creata nessuna attività e queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona, una volta al giorno e in un’unica attività, le poche email delle newsletter che meritano la tua attenzione. Per ognuna spiega in una riga perché è rilevante per te. Tocca un’email per leggerla oppure usa **Apri nella tua posta**. La routine considera solo le newsletter: mai le email di persone, le ricevute o le email dei mittenti da cui ti sei disiscritto. Esclude anche quelle che hai già letto. Se non trova nulla di interessante, non crea un’attività.

La routine impara cosa ti interessa da quello che apri, aggiungi ai preferiti o archivi come non letto, e da **Altri così** e **Meno così** su ogni selezione. Gli argomenti che usa per scegliere si trovano nella scheda della routine, sotto **Più su** e **Meno su**. Tocca × per rimuovere un argomento o aggiungine uno. Gli argomenti tratteggiati sono stati imparati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, con un limite massimo, per contenere i costi. Con **Cambia quando** puoi impostare l’orario. Una volta modificato il testo, la routine funziona come qualsiasi altra e segue le tue istruzioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi e con cui comunichi direttamente, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nel posto in cui parli di solito con quella persona, per esempio nella sua chat WhatsApp o nella vostra conversazione email, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non ci sono compleanni, non viene creata nessuna attività.

I compleanni provengono dai tuoi calendari: gli eventi compleanno e il calendario Compleanni di Google, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook. Possono provenire anche dai tuoi contatti Google su una Machine ospitata da te e da un campo data chiamato Birthday per una persona nel Graph. Se non è ancora presente nessun compleanno, il risultato mostra **Nessun compleanno disponibile** e spiega come aggiungerne uno.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e la tua Machine apre la pagina nel proprio browser, scorre finché non ha caricato tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e chi corrisponde a una persona nel tuo Graph in base a nome e cognome. I nomi associati a più di una persona vengono saltati e segnalati.

Solo con **Salva** i dati vengono salvati nella pagina di ciascuna persona: il compleanno e, se non ha ancora una foto, la sua immagine del profilo Facebook. Un compleanno o una foto che hai già aggiunto non vengono modificati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non importa di nuovo i dati da sola: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve avere una sessione Facebook attiva. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. La tua Machine non accede mai al posto tuo.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver toccato Salva: per ognuno crea una scheda con nome e compleanno, che non viene mai condivisa con una Fleet di lavoro. Se il nome è già presente nel Graph o apparteneva a una persona che hai eliminato definitivamente, viene saltato. I promemoria di compleanno vengono comunque creati solo per le persone con cui comunichi.

Con **Annulla** nell’attività rimuovi esattamente le persone aggiunte, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e le notifiche di rinnovo e riunisce gli abbonamenti in un’unica attività. Per ognuno mostra il costo, la data del prossimo addebito e un avviso se una prova termina o il prezzo aumenta. Elenca solo gli abbonamenti che riesce a identificare con certezza. Se non ne trova, non crea un’attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo degli abbonamenti che hai scelto di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per disdire oppure prepara un messaggio in cui chiedi di annullare l’abbonamento. Il messaggio parte solo quando lo invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività se una prova o un rinnovo comporta un addebito entro 7 giorni.

Per completare l’operazione sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La tua richiesta vale come autorizzazione: la tua Machine procede nel proprio browser e aspetta la tua conferma per qualsiasi operazione che vada oltre la richiesta (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, solo se c’è un motivo concreto. Nella scheda puoi scegliere chi includere da un breve elenco di persone con cui comunichi direttamente da mesi, in entrambe le direzioni. Tocca × per rimuovere una persona.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima volta che avete parlato e c’è qualcosa di specifico da dire: una novità che ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità riguarda una data futura, come un trasloco il mese prossimo, la routine la ricontrolla subito dopo quella data, tenendo conto degli ultimi messaggi. Crea un’unica attività con il motivo e un breve messaggio preparato nel posto in cui parli di solito con quella persona, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non c’è niente da dire, non viene creata nessuna attività.

La routine invia al massimo due promemoria a settimana, uno al mese per persona, e nessuno per le persone con cui hai parlato di recente. Se tocchi **Non serve** su un promemoria, aspetterà più a lungo prima di proporti di nuovo quella persona, e ogni volta aspetterà ancora di più.

Non invia mai notifiche e resta personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai su attività lavorative, cioè su ciò che è arrivato ai tuoi account di lavoro o su promesse e fatti di lavoro, e prepara il messaggio fuori dal lavoro, se hai una conversazione personale con quella persona.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, come «sotto i 300, entro 30 km, senza “per pezzi di ricambio”». Ogni ricerca è una routine a sé, quindi aggiungi una nuova routine per ogni ricerca.

Ogni 3 ore la tua Machine apre la ricerca nel proprio browser e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole escluse, usando codice semplice.

Apre ogni nuovo annuncio che supera questi controlli. La tua IA valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, ciascuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della tua Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi di nuovo una notifica, perché le offerte interessanti vanno a ruba. Quando la completi, la prossima occasione crea una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è pensata per essere leggera e non invadente: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così quelle successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo anti-robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per vedere la pagina nel browser della tua Machine. Accedi o completa il controllo da lì. Alla successiva esecuzione, la routine riproverà a leggere la pagina. La tua Machine non accede mai né supera i controlli al posto tuo. Non contatta mai i venditori, non fa offerte e non compra.

Con **Modifica ricerca** nella scheda della routine puoi cambiare l’indirizzo o i filtri. Con **Cambia quando** puoi scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua ciò che compri regolarmente, come caffè, cibo per animali o vitamine. Quando probabilmente è il momento di ricomprare qualcosa, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre il [checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se la tua Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla e paga sul sito del negozio. La tua Machine non compra mai niente al posto tuo.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari. Un acquisto singolo o un intervallo insolito non crea un’attività. Al momento controlla i negozi che usano Shopify. A ogni esecuzione, la tua IA legge solo le nuove email d’ordine di questi negozi e pone una breve domanda. Queste attività non inviano mai notifiche. Se ordini di nuovo il prodotto, l’attività aperta viene chiusa.

Finché una routine di un modello mantiene il testo del modello, viene eseguita con il proprio codice, senza usare il piano IA. Per esempio, Pulizia spam elenca con codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi il nome, la routine mantiene queste impostazioni. Una volta modificato il testo, funziona come qualsiasi altra routine e segue le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, ricevi il risultato e al massimo una bozza, non un’attività per ogni persona. In **Modifica**, **Torna al modello** ripristina il testo originale.

## Cosa fa una routine

All’orario previsto, la tua Machine legge ciò che le serve, come i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con una spiegazione, oppure **Non ha funzionato** con una spiegazione. Un’esecuzione che termina senza risultato viene considerata non riuscita, mai completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che hanno letto o in una ricerca, gli indirizzi diretti di pagine e i siti più noti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo ciò che confermi nella relativa attività.

Se il compito di una routine prevede di pubblicare un post o inviare un messaggio, la routine fa tutto fino a quel passaggio e mostra la bozza, per esempio **Pubblicherà su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. Sotto il nome, **Dalla tua routine** apre la routine. Il pulsante indica il passaggio da svolgere, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se la tua Machine non può pubblicare al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà inviata, per esempio Lavoro per l’account X della tua azienda, così non ti verrà chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine: vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Tocca **Mostra altro** o il risultato per aprirlo.

A ogni esecuzione, la routine conosce il risultato precedente e può indicare cosa è cambiato.

Dopo un’esecuzione riuscita, la tua Machine può creare una procedura per le letture che si ripetono sempre nello stesso modo, come le email o le modifiche di GitHub da controllare. Le esecuzioni successive usano prima quella procedura, con codice semplice, e l’IA seleziona solo ciò che conta e lo scrive, usando meno token. La procedura si limita a leggere. Se smette di funzionare, la routine legge autonomamente e la corregge. La procedura si trova sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, non vengono accumulate le esecuzioni saltate: ne viene eseguita una sola, quella più recente. Ogni data viene eseguita una volta sola, anche dopo il riavvio.

Le routine vengono eseguite una alla volta e attendono quando l’uso del tuo piano IA è limitato, come tutti i processi in background. **Esegui ora** avvia subito la routine. Il risultato compare nella scheda quando è pronto.

## Modifica o interrompi la routine

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e il compito, ma lascia invariati la frequenza e i risultati già ottenuti. **Cambia quando** imposta una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su computer puoi anche annullare premendo Esc o facendo clic all’esterno.

In **Modifica**, **Provalo** esegue una volta il nuovo testo e mostra il risultato lì. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** nella scheda. Le routine in pausa si trovano sotto **In pausa**, in fondo alle tue routine. Le esecuzioni saltate mentre erano in pausa non partono in seguito. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Ferma una routine per aggiungerne un’altra.

Quando usi **Chiedi modifiche** sull’attività di una routine o scrivi nella sua chat, e la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Ti mostra cosa cambierebbe nel testo della routine, che cambia solo quando tocchi **Cambiala**. Con **Lasciala così** non cambia nulla. Se la correzione riguarda solo quella bozza, non viene proposta nessuna opzione.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare la routine e la tua Machine si occupa del resto.

Se hai esperienza, puoi anche far eseguire alla routine i tuoi comandi sulla tua Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** li mostra solo quando la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella, o nella tua cartella home se non ne indichi una, per un massimo di secondi pari al limite impostato. L’output viene passato all’esecuzione perché lo usi. Se non hai specificato un testo, l’output diventa il risultato.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se termina con un errore, la routine mostra **Non ha funzionato** e il messaggio restituito dalla verifica. Se non riesce a eseguire un comando di Recupera dati, mostra lo stesso messaggio.

Un comando deve stare su una sola riga e viene eseguito senza shell: non puoi usare pipe o variabili. Gli script sono tuoi e vengono impostati solo nella tua dashboard. Anche un’esecuzione di prova e **Provalo** eseguono Recupera dati e lo indicano. Non inviano né conservano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dalle tue attività di OpenClaw

Se in precedenza avevi creato processi pianificati in OpenClaw, la tua Machine li legge, senza modificarli, e propone quelli adatti come routine sotto **Suggerito**. Ogni processo è stato eseguito una volta, così puoi vedere un risultato reale.

La tua Machine conserva le correzioni che hai apportato al processo e tralascia ciò che è stato inviato o pubblicato. Se un processo eseguiva uno script o leggeva dati raccolti da uno script, li aggiunge come Recupera dati. **Aggiungi** lo trasforma in una routine. Con **No, grazie** non ti verrà più chiesto di usare quel processo. Se un processo ti ricordava di fare qualcosa, viene proposto invece come attività ricorrente in Attività.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine usando **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** avvia il processo con il testo attuale, così puoi vedere risultati aggiornati, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il processo viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## Dalle tue abitudini

La tua Machine rileva anche le attività di lavoro che svolgi regolarmente e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta, almeno tre volte di seguito, per esempio «fammi il riepilogo delle richieste di assistenza aperte» ogni lunedì;
- un’email che invii regolarmente, come il resoconto settimanale al tuo team;
- newsletter ed email di aggiornamento che ricevi ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, come le email della scuola e delle attività a cui partecipano i tuoi figli che inoltri al partner: un riepilogo settimanale le evita;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è stato eseguito una volta per mostrarti un risultato reale. Può trattarsi del riepilogo di un team, di un breve resoconto prima di una riunione settimanale, di un riepilogo delle richieste di assistenza o di sviluppo, di un aggiornamento sui tuoi dati o di un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili, come un riepilogo delle notizie basato solo sulle tue newsletter, mai un riepilogo generico. Se non trova nulla di adatto, non propone niente.

Controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Con **No, grazie** il suggerimento non viene più riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Se completi regolarmente un’attività, viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono arenate».
