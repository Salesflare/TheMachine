---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola con una certa cadenza, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 536b45578efd6bea
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi seleziona **Aggiungi**.

Se non indichi un orario, viene eseguita alle 8:00. L’orario si basa sull’ora della tua Machine. La prima esecuzione le assegna un nome breve.

Prima di attivarla, **Aggiungi** esegue una prova, così puoi vedere il risultato. Non viene inviato né salvato nulla. Poi **Aggiungi** la mantiene attiva con la cadenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo alla pagina Routine, sotto **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività appare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con le opzioni **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come farebbe **Aggiungi** qui. **No, grazie** significa che non verrà proposta di nuovo. Lo stesso vale per un modello che avevi già rifiutato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter del giorno precedente. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link con un clic della mailing list oppure invia l’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, la Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se la pagina richiede un accesso, un captcha o una scelta, devi occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare le attività create da una mailing list senza smettere di ricevere le sue email? Nella chat di una delle email scrivi «Da questa lista non serve creare attività».

Le ricevute, gli ordini e le email di avviso sui pagamenti vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre un’opzione per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con email di mittenti sconosciuti che sembrano spam. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo contrassegna come spam. La routine controlla ogni ora, quindi di solito trova lo spam prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Un account Gmail collegato in sola lettura, come su una Machine ospitata, non può spostare le email nello spam. In quel caso, **Spam** mostra un link per contrassegnare l’email in Gmail e la Machine ricorda che il mittente è spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Per «sconosciuto» si intende un mittente a cui non hai mai scritto. Un «Re:» viene considerato una conversazione solo in una discussione a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Nella casella di posta, i mittenti per cui hai scelto **Non è spam** non vengono più segnalati. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella di posta, riesce di nuovo a raggiungere quella casella, appare nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da capo. Le email che hai spostato manualmente nello spam aiutano anche a riconoscere messaggi simili.

Non cambia nulla finché non confermi nell’attività o non rispondi di sì in [Chatta](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. In Pulizia spam, le immagini dal web non vengono caricate, quindi il mittente non può sapere che l’hai aperta.

I mittenti per cui hai già deciso non vengono segnalati di nuovo. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona, una volta al giorno e in un’unica attività, i contenuti delle newsletter che vale la pena leggere. Per ciascuno spiega in una riga perché ti interessa. Toccalo per leggere l’email oppure seleziona **Apri nella tua posta**. La routine considera solo le newsletter, mai le email di persone, le ricevute o i mittenti da cui ti sei disiscritto, e mai i contenuti che hai già letto. Se non trova nulla di interessante, non crea un’attività.

Impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** su ogni selezione. Gli argomenti usati per le selezioni sono sulla scheda della routine, sotto **Più su** e **Meno su**. Rimuovine uno con × oppure aggiungine uno tu. Quelli tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su di essa, entro un limite giornaliero, per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le istruzioni, la routine viene eseguita come una qualsiasi altra, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel luogo in cui comunichi di solito, per esempio nella chat WhatsApp o nella conversazione email, e nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi dei compleanni di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata da te e da un campo data chiamato Birthday associato a una persona nel Graph. Se nessuna di queste fonti contiene ancora un compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e la Machine apre la pagina nel proprio browser, scorre finché non carica tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e quali corrispondono a persone nel tuo Graph in base al nome e al cognome. Se più persone hanno lo stesso nome, vengono saltate e indicate nell’elenco.

Solo **Salva** li aggiunge alla pagina di ogni persona: il compleanno e, se la persona non ha ancora una foto, la sua immagine del profilo Facebook. Un compleanno o una foto che hai già impostato non vengono modificati, e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, seleziona **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. La Machine non effettua mai l’accesso al posto tuo.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti insieme, anche dopo aver selezionato Salva: ognuno viene aggiunto con nome e compleanno, senza mai essere condiviso con una Fleet di lavoro. Vengono ignorati i nomi già presenti nel tuo Graph e quelli di persone che avevi eliminato definitivamente. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Seleziona **Annulla** nell’attività per rimuovere esattamente quelle persone, anche dopo aver selezionato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: costo, data del prossimo addebito e un avviso quando termina una prova o aumenta il prezzo. Elenca solo gli abbonamenti che riesce a identificare con certezza. Se non ne trova, non crea un’attività.

Per ciascuno, scegli **Tieni** o **Disdici**. Gli abbonamenti che tieni non vengono segnalati di nuovo, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure una bozza in cui chiedi di annullarlo. L’email viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra controlla ogni giorno e crea un’attività se una prova o un rinnovo verrà addebitato entro 7 giorni.

Per completare l’operazione sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tua autorizzazione: la Machine la esegue nel proprio browser, ma aspetta la tua conferma per qualsiasi cosa che vada oltre la richiesta (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con qualcuno a cui tieni, ma solo quando c’è un motivo concreto. Nella scheda, scegli le persone da includere da un breve elenco di contatti con cui comunichi direttamente, in entrambe le direzioni e da mesi, oppure tocca **Qualcun altro** per cercare per nome o indirizzo chiunque nel tuo Graph. Premi Invio per aggiungere il primo risultato, Esc per chiudere. I contatti di lavoro e i colleghi non vengono mostrati. Rimuovi una persona con ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di preciso da dire: una novità che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. Viene creata un’unica attività con il motivo e una breve bozza di messaggio nella conversazione che usi di solito, nella lingua della persona. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Vengono inviati al massimo due promemoria a settimana e uno al mese per persona. Non ne ricevi uno per chi hai sentito di recente. Se selezioni **Non serve** su un promemoria, la routine aspetta più a lungo prima di segnalare di nuovo quella persona, e allunga l’attesa ogni volta.

La routine non invia notifiche e rimane personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (ciò che arriva sui tuoi account di lavoro o una promessa o un fatto di lavoro) e, se possibile, prepara la bozza in una conversazione non lavorativa.

**Occasioni di seconda mano** controlla le ricerche su siti dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito usando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver selezionato **Aggiungi**. Se vuoi, aggiungi filtri a parole tue, come «sotto i 300, entro 30 km, senza “per ricambi”». Ogni ricerca è una routine distinta, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore apre la ricerca nel browser della Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole da escludere, con codice semplice.

Ogni nuovo annuncio che supera i filtri viene aperto e la tua IA ne valuta le condizioni dalla foto e dalla descrizione, e il venditore dalle recensioni, dalla valutazione e dall’età dell’account. Le occasioni migliori vengono raccolte in un’unica attività, ognuna con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della Machine.

Mentre l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni durano poco. Quando la contrassegni come completata, la prossima occasione crea una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è prudente e contenuta nei costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo anti-robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser della Machine. Accedi o supera il controllo tu; l’esecuzione successiva leggerà di nuovo la pagina. La Machine non accede né supera i controlli al posto tuo e non contatta, rilancia o acquista mai nulla da un venditore.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o cambiare i filtri; **Cambia quando** permette di scegliere un’altra cadenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua i prodotti che acquisti regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di ricomprarne uno, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre il [carrello del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se la Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla i dettagli e paga sul sito del negozio. La Machine non acquista mai nulla al posto tuo.

Per creare un’attività servono almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto isolato o una pausa insolita non ne genera una. Al momento la routine legge i negozi che usano Shopify. Per ogni esecuzione, la tua IA legge solo le nuove email d’ordine provenienti da quei negozi, con una breve domanda. Queste attività non inviano notifiche e un nuovo ordine dello stesso prodotto chiude quella aperta.

**Unire i puntini** legge una volta a settimana le tue conversazioni recenti affiancate, cercando attività che emergono solo mettendo insieme conversazioni diverse. Per esempio, tre clienti segnalano lo stesso bug e un’altra conversazione contiene la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Lavoro e personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività esistente copre già l’argomento, non viene creata un’attività. Le conversazioni già collegate non vengono collegate di nuovo. Se in una settimana non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni conversazione una volta e la rilegge solo quando arriva un nuovo messaggio, quindi in una settimana la tua IA riceve solo alcune brevi domande. **Esegui ora** la avvia subito. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

**Scoperte** cerca sul web una volta a settimana qualcosa che potrebbe cambiare il tuo modo di agire: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività lasciate aperte per giorni, su ciò che ha imparato su di te e sui tuoi interessi nel riepilogo. Spesso non trova nulla; in quel caso non crea un’attività.

Lavoro e personale vengono esaminati separatamente. Ogni scoperta crea un’attività discreta nella rispettiva area, con una breve spiegazione e link alle fonti. La routine non cerca due volte la stessa cosa nella stessa settimana né ti mostra due volte la stessa pagina. Se selezioni **Non serve** e ne indichi il motivo, orienti le ricerche; due risposte sullo stesso argomento bastano per interromperle. **Fallo** su una scoperta si limita a leggere e preparare una bozza: per registrarsi o inviare qualcosa aspetta la tua autorizzazione.

Le ricerche inviano solo parole semplici in inglese, parole dai temi del tuo riepilogo e l’anno corrente o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le istruzioni modificate orientano le ricerche, ma la routine continua a usare il proprio codice e non cambiano mai ciò che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca web già disponibile sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché una routine di un modello mantiene le istruzioni del modello, usa il proprio codice senza il tuo piano IA. Per esempio, Pulizia spam elenca prima con il codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il nome, le istruzioni restano quelle. Se modifichi le istruzioni, la routine viene eseguita come una qualsiasi altra, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, il risultato include al massimo una bozza, non un’attività per persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’ora stabilita, la tua Machine legge ciò che le serve, come messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) oppure **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, gli indirizzi di pagine semplici e i siti noti, mai un indirizzo creato per trasferire ciò che hanno letto. Solo un modello modifica le email, e solo ciò che confermi nella relativa attività.

Quando il compito di una routine prevede un post o un messaggio, la routine fa tutto fino a quel passaggio e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione effettiva, la bozza diventa un’attività da approvare; una prova mostra solo il risultato.

Il nome indica l’argomento e dove viene pubblicato, mentre **Dalla tua routine** apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Pubblica dal risultato. Se la Machine non può farlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà pubblicata, per esempio Lavoro per l’account X della tua azienda, quindi non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, scelte in base al compito della routine: vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla alla routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. Se il risultato è lungo, viene ridotto a un’anteprima breve. Seleziona **Mostra altro** o tocca l’anteprima per aprirlo.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato.

Dopo un’esecuzione riuscita, la tua Machine può creare autonomamente una procedura per le operazioni di lettura che si ripetono, come quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima con codice semplice; poi l’IA seleziona ciò che conta e lo scrive, usando meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione procede autonomamente e la corregge. La procedura appare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta solo quella più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e attendono quando l’utilizzo del tuo piano IA è basso, come tutti i processi in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni programmate; il risultato appare sulla scheda quando è pronto. Se un’esecuzione si blocca o non può partire quel giorno, viene indicata come non riuscita e la successiva ci riprova.

## Modificarla o interromperla

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** permette di cambiare il nome e le istruzioni; la cadenza e i risultati precedenti restano invariati. **Cambia quando** permette di scegliere una nuova cadenza a parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Da computer puoi annullare anche premendo Esc o facendo clic all’esterno.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non selezioni **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine, e le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se selezioni **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione è disponibile nell’attività e nella chat, sotto la risposta. Mostra quali istruzioni cambieranno e la routine viene aggiornata solo quando selezioni **Cambiala**. **Lasciala così** la mantiene invariata. Se la modifica riguarda solo quella bozza, non viene proposta alcuna opzione.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi a parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Se hai più esperienza, puoi anche fare eseguire alla routine i tuoi comandi sulla tua Machine: dal menu ⋯ seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella relativa cartella (la tua cartella home se non ne indichi una) e per un massimo di secondi specificato. L’output viene fornito alla routine per essere elaborato. Se non aggiungi istruzioni, l’output diventa il risultato.

**Verifica** usa il risultato come input dopo l’esecuzione. Se il comando termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio restituito dal controllo. Lo stesso accade se non riesce un comando Recupera dati.

Ogni comando occupa una riga e viene eseguito senza shell: niente pipe o variabili. I passaggi di script sono tuoi e si impostano solo nel dashboard. Anche un’esecuzione di prova o **Provalo** esegue Recupera dati e te lo segnala; non invia né conserva comunque nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dai tuoi job OpenClaw

Se in precedenza avevi creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli adatti, sotto **Suggerito**. Ognuno è stato eseguito una volta, quindi puoi vedere un risultato reale.

Mantiene le tue correzioni al job ed esclude ciò che è stato inviato o pubblicato. Se un job eseguiva uno script o leggeva i dati raccolti da un job con script, li aggiunge come Recupera dati. **Aggiungi** lo trasforma in una routine; **No, grazie** fa sì che il job non venga più proposto. Se un job ti ricordava di fare qualcosa, viene invece proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi modificarlo dal menu ⋯ con **Modifica** e **Cambia quando**, come qualsiasi routine. **Esegui di nuovo** lo esegue subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se selezioni **Disattiva**; puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## Da quello che fai

La tua Machine nota anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta, almeno tre volte di seguito, per esempio «riepiloga le richieste di assistenza aperte» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le email della scuola e delle attività dei figli al tuo partner: un riepilogo settimanale evita di inoltrarle una per una;
- la stessa richiesta a cui rispondi con regolarità, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è già stato eseguito una volta per mostrarti un risultato reale. Può trattarsi di un riepilogo del team, di un breve resoconto prima di una riunione settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: un riepilogo delle notizie riguarda solo le newsletter che ricevi tu, mai notizie generiche. Se non trova nulla di adatto, non propone nulla.

Controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** impedisce che quel suggerimento venga riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, quindi Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi con regolarità viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono fermate».
