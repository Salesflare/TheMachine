---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 71506a80bed96b89
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi seleziona **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00, in base all’orologio della tua Machine. La prima volta che viene eseguita, riceve un nome breve.

**Aggiungi** esegue prima una prova, così puoi vedere il risultato prima di salvarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può essere eseguita anche quando ricevi un messaggio. Inizia con «ogni volta che», poi descrivi cosa succede, aggiungi una virgola e indica cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se è già stato segnalato e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che avrebbero avviato la routine, senza eseguire nulla. Se la posta in arrivo è molto trafficata, controlla gli ultimi centinaia di messaggi e indica fin dove è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da dove iniziano. Seleziona di nuovo **Verifica con la cronologia** sulla scheda per ripetere il controllo. Sulla scheda compaiono **Quando** e la descrizione di cosa succede, al posto della frequenza.

**Provala sull’ultima** la esegue davvero sul messaggio più recente trovato e mostra il risultato, compreso cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skills. Sulla scheda compare il nome della skill.

La routine controlla email e chat, a meno che tu non indichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quelli. Indica un’azienda, Work o Personal per restare in quell’ambito.

Controlla solo i messaggi ricevuti dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui dati iniziali di un account appena collegato, sui tuoi messaggi o su ciò che ha creato The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze vengono mostrate in un’attività, come per qualsiasi routine.

Prima vengono eseguiti i controlli semplici: tipo di messaggio, mittente e ambito. Solo quando le tue istruzioni richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una conversazione avviano una sola esecuzione, e una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione, mentre per un canale contano le discussioni. Una nuova risposta di un cliente in una conversazione su Intercom conta come un nuovo messaggio e viene letta dal piccolo modello. Se un’esecuzione è ancora in attesa, include i nuovi messaggi.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. **Cambia quando** include l’opzione Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando hai esaurito le esecuzioni giornaliere, sulla scheda compare In pausa per oggi e viene indicato quanti messaggi sono stati esclusi. Aumentando il limite, la routine riparte subito.

Con Nessun limite, restano validi il limite giornaliero di messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Vale anche il budget giornaliero di utilizzo di ogni routine: quando si esaurisce, la routine viene messa in pausa fino al giorno dopo.

**Cambia quando** permette di passare da una frequenza a un’istruzione del tipo «ogni volta che…». **Metti in pausa** interrompe i controlli. Dopo aver selezionato **Riprendi**, la routine riparte dai nuovi messaggi in arrivo.

## Modelli

In fondo a Routine, nella sezione **Modelli**, seleziona **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta e poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine. Seleziona **Modifica** per cambiarle o modificare il nome.

Se ricevi molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare un messaggio che indica quante ne sono arrivate e cosa farebbe la routine, con le opzioni **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo se in una settimana hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge, come fa **Aggiungi** qui. Seleziona **No, grazie** per non ricevere più la proposta. Non verranno più proposti nemmeno i modelli che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito (lavoro e personale), con le newsletter del giorno precedente. Per ognuna puoi selezionare **Tieni** o **Disiscriviti**. Per disiscriverti, viene usato il link per la disiscrizione con un clic, oppure viene inviata una email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della lista usando il proprio browser. Se la pagina richiede l’accesso, un captcha o altre scelte, la riga indica il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi solo evitare che una lista crei attività, ma continuare a ricevere le sue email, scrivi «Da questa lista non serve creare attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre una procedura per disiscriversi, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email di mittenti sconosciuti che sembrano spam. Per ognuna puoi selezionare **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata, mentre Gmail lo contrassegna come spam. Il controllo avviene ogni ora, quindi di solito lo spam è già stato individuato quando apri l’attività. Mentre l’attività è aperta, il nuovo spam viene aggiunto alla stessa attività.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nella cartella spam. In questo caso, **Spam** apre un link per contrassegnare l’email come spam in Gmail e The Machine ricorda il mittente come spam. Se non è collegato alcun account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un messaggio che inizia con «Re:» conta come conversazione solo in una discussione a cui hai scritto. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà più chiesto cosa fare con un mittente per cui hai selezionato **Non è spam** in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella di posta, riesce a raggiungerla di nuovo, viene aggiunto all’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono ricontrollate ogni volta. Anche le email che hai spostato manualmente nella cartella spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o rispondi sì in [Chat](talk-live.md). Tocca il mittente per leggere prima l’email: resta non letta e non cambia nulla. Puoi leggere una newsletter mentre si caricano le immagini. Con Pulizia spam, le immagini dal web non vengono caricate, quindi il mittente non può vedere che l’hai aperta.

Non ti verrà più chiesto cosa fare con i mittenti per cui hai già scelto. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai scelto cosa fare con tutti i mittenti, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona, una volta al giorno, i pochi contenuti delle newsletter che vale la pena leggere e li raccoglie in un’unica attività. Ogni elemento indica in una riga perché ti interessa. Toccalo per leggere l’email oppure seleziona **Apri nella tua posta**. Solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non trova nulla di interessante, non crea un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** su ogni elemento. Gli argomenti che seleziona sono indicati sulla scheda della routine, sotto **Più su** e **Meno su**. Rimuovine uno con × oppure aggiungine uno. Gli argomenti tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su ciascuna, entro un limite giornaliero per contenere i costi. **Cambia quando** imposta l’orario. Quando modifichi le istruzioni, la routine funziona come qualsiasi altra routine, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni contatto stretto che compie gli anni oggi: persone a cui scrivi personalmente, come amici, familiari e contatti abituali. Per ognuno prepara un breve messaggio di auguri nel canale che usi di solito, per esempio nella chat WhatsApp o nella discussione email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono presi dai tuoi calendari (gli eventi dei compleanni di Google e il calendario Compleanni, controllati ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in autonomia e da un campo data chiamato Birthday di una persona nel Graph. Se nessuna di queste fonti contiene un compleanno, il risultato indica **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni su Facebook. Tocca **Importa**: The Machine apre la pagina nel proprio browser, scorre finché non sono stati caricati tutti i mesi e legge il nome e la data di compleanno di ogni amico. Indica quanti compleanni ha trovato e quali corrispondono a persone nel tuo Graph, confrontando nome e cognome. I nomi associati a più persone vengono ignorati e segnalati.

Solo selezionando **Salva** i dati vengono aggiunti alla pagina di ogni persona: il compleanno e, se la persona non ha già una foto, la sua immagine del profilo Facebook. I compleanni e le immagini che hai già impostato restano invariati, e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene letta di nuovo automaticamente. Per farlo, seleziona **Importa di nuovo** nell’attività. Il browser deve essere collegato a Facebook. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. Seleziona **Aggiungi … come contatti personali** per aggiungerli tutti insieme, anche dopo aver selezionato Salva: vengono aggiunti nome e compleanno, senza condividerli con una Fleet di lavoro. Il sistema ignora i nomi già presenti nel tuo Graph e quelli delle persone che hai eliminato definitivamente. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Selezionando **Annulla** nell’attività, vengono rimosse esattamente quelle persone, anche dopo aver selezionato **Importa di nuovo**.

**Abbonamenti e prove** controlla una volta al mese ricevute, fatture e avvisi di rinnovo, e raccoglie i tuoi abbonamenti in un’unica attività. Indica il costo, la data del prossimo addebito e segnala se sta per terminare una prova o se il prezzo è aumentato. Elenca solo gli abbonamenti di cui è sicura. Se non trova nulla, non crea un’attività.

Per ogni abbonamento, seleziona **Tieni** o **Disdici**. Non ti verrà più chiesto di un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. Selezionando **Disdici**, viene mostrata la pagina per annullare l’abbonamento oppure una bozza di richiesta di disdetta, che viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno se una prova o un rinnovo verrà addebitato entro 7 giorni. In tal caso, crea un’attività.

Per completare l’operazione sul sito, per esempio per passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine esegue l’operazione nel proprio browser e ti chiede di confermare qualsiasi azione che vada oltre la tua richiesta (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona a cui tieni, solo quando c’è un motivo concreto. Sulla scheda, scegli chi includere da un breve elenco di persone con cui comunichi personalmente in entrambe le direzioni da mesi. Oppure tocca **Qualcun altro** per cercare nel Graph un’altra persona per nome o indirizzo. Premi Invio per aggiungere il primo risultato, Esc per chiudere. I contatti di lavoro e i colleghi non vengono mostrati. Rimuovi una persona con ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora da mantenere o un messaggio a cui non hai mai risposto.

Se una notizia riguarda una data futura, come un trasloco il mese prossimo, viene ricontrollata subito dopo quella data, insieme ai messaggi più recenti. Viene creata un’unica attività, con il motivo e un breve messaggio preparato nel canale che usi di solito, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Vengono inviati al massimo due promemoria a settimana e uno al mese per persona. Non ne viene inviato nessuno a una persona con cui hai parlato di recente. Selezionando **Non serve** su un promemoria, la routine aspetta più a lungo prima di ricordartelo di nuovo. Ogni volta, aspetta ancora più a lungo.

La routine non invia mai notifiche e resta in Personal: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (ciò che è arrivato sui tuoi account Work, o una promessa o un fatto di lavoro) e, se possibile, prepara la bozza in una conversazione al di fuori del lavoro.

**Occasioni di seconda mano** controlla le ricerche sui siti di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver selezionato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, come «sotto i 300, entro 30 km, senza “per pezzi di ricambio”». Ogni ricerca è una routine separata, quindi aggiungila di nuovo per crearne un’altra.

Ogni 3 ore la routine apre la ricerca nel browser della Machine e cerca annunci che non ha ancora visto. Prezzo, distanza e parole da escludere vengono controllati prima, con codice semplice.

Ogni nuovo annuncio idoneo viene aperto e la tua IA ne valuta le condizioni dalla foto e dalla descrizione, e il venditore dalle recensioni, dalla valutazione e da quanto è vecchio l’account. Gli annunci più interessanti vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e una valutazione in una riga. Tocca un annuncio per aprirlo nel browser della Machine.

Mentre l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il numero aumenta e ricevi un’altra notifica, perché le occasioni migliori spariscono in fretta. Quando la contrassegni come completata, la prossima occasione avvia una nuova attività. Se una ricerca non trova nulla di interessante, non cambia nulla.

La routine limita l’impatto sui siti e i costi: esegue una sola ricerca per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le ricerche. Ogni controllo consiste in una breve domanda alla tua IA e include una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti tutti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo per robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per vedere la pagina nel browser della Machine. Accedi o completa il controllo tu stesso. Alla prossima esecuzione, la pagina verrà letta di nuovo. The Machine non accede mai né completa controlli al tuo posto, e non contatta mai i venditori, non fa offerte e non compra.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. **Cambia quando** imposta una frequenza diversa, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua ciò che acquisti più volte, come caffè, cibo per animali o vitamine. Quando è probabile che sia il momento di riacquistare un prodotto, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al tuo posto.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari, quindi non crea attività per acquisti una tantum o con intervalli insoliti. Al momento controlla i negozi che usano Shopify. La tua IA legge solo le nuove email d’ordine di quei negozi, con una breve domanda per esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso prodotto chiude l’attività ancora aperta.

**Unire i puntini** confronta le discussioni recenti una volta a settimana per individuare attività che emergono solo mettendo insieme discussioni diverse. Per esempio, tre clienti segnalano lo stesso bug e un’altra discussione contiene la soluzione, oppure una data in famiglia coincide con una prenotazione.

La routine crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Work e Personal non vengono mai mescolati. Se il collegamento è debole, la data è già passata o l’attività è già coperta da un’altra attività, non viene creata nulla. Le discussioni già collegate una volta non vengono ricollegate. Se in una settimana non emerge nulla di chiaro, compare **Niente di nuovo**.

Ogni discussione viene letta una volta e riletta solo quando arriva un nuovo messaggio, quindi alla settimana vengono poste alla tua IA solo poche brevi domande. **Esegui ora** avvia subito la routine. Seleziona **Provalo** in **Modifica** per vedere cosa creerebbe, senza creare attività.

**Scoperte** cerca sul web una volta a settimana novità che potrebbero cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. La ricerca si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. Spesso non trova nulla e in quel caso non crea un’attività.

Work e Personal vengono controllati separatamente. Ogni scoperta diventa un’attività discreta nell’ambito corrispondente, con una breve spiegazione e i link alle fonti. La routine non cerca la stessa cosa due volte nella stessa settimana e non ti mostra due volte la stessa pagina. Selezionando **Non serve** e aggiungendo un motivo, puoi orientare la ricerca. Due risultati sullo stesso argomento la fermano. Selezionando **Fallo** su una scoperta, la routine si limita a leggere e preparare una bozza. Per registrarsi o inviare qualcosa, aspetta la tua autorizzazione.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del tuo riepilogo e l’anno corrente o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le istruzioni che modifichi orientano la ricerca, ma la routine continua a usare il proprio codice e non cambiano mai ciò che una ricerca può inviare.

Le ricerche usano il servizio di ricerca web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA, e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni originali, funziona con il proprio codice, senza usare il tuo piano IA. Per esempio, Pulizia spam elenca prima con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una sola breve domanda solo se ne trova qualcuna. Restare in contatto pone domande solo sulle una o due persone selezionate. Se cambi il nome, le istruzioni restano invariate. Quando modifichi le istruzioni, la routine funziona come qualsiasi altra routine, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email. Se modifichi Compleanni, la routine mostra il risultato e al massimo una bozza, non un’attività per ogni persona. Seleziona **Torna al modello** in **Modifica** per ripristinare le istruzioni originali.

## Cosa fa una routine

All’orario impostato, la tua Machine legge ciò che le serve, come i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) o **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza un risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate nei contenuti letti o tramite una ricerca, gli indirizzi di pagine semplici e i siti noti, ma mai un indirizzo creato apposta per trasmettere ciò che hanno letto. Solo un modello modifica le email, e solo dopo che hai confermato nell’attività.

Se il lavoro di una routine termina con un post o un messaggio, la routine esegue tutto fino a quel passaggio e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione reale, la bozza viene mostrata come attività da approvare. Una prova mostra solo il risultato.

Il nome indica l’argomento e la destinazione. Seleziona **Dalla tua routine** sotto il nome per aprire la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il post, ma non lo pubblica. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività inizia nell’ambito dell’account da cui verrà inviata, per esempio Work per l’account X della tua azienda, quindi non ti chiede mai di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine. Vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima. Seleziona **Mostra altro** o tocca l’anteprima per aprirli.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare da sola una ricetta per le operazioni di lettura che si ripetono, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le controllano prima con codice semplice. L’IA seleziona solo ciò che conta e lo riassume, usando meno token. Una ricetta si limita a leggere. Se smette di funzionare, la routine legge da sola e la corregge. La ricetta è visibile sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, solo l’ultima. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa se l’utilizzo del tuo piano IA è limitato, come per tutte le attività in background. **Esegui ora** avvia la routine subito, prima delle esecuzioni programmate. Il risultato compare sulla scheda quando è pronto. Se un’esecuzione si blocca o non riesce a partire quel giorno, viene indicata come non riuscita e la volta successiva la routine ci riprova.

## Modificare o interrompere una routine

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, ma mantiene la frequenza e i risultati ottenuti finora. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Sul computer, puoi annullare anche premendo Esc o facendo clic fuori.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine non cambia finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non selezioni **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Ferma una routine per aggiungerne un’altra.

Quando selezioni **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Ti mostra le modifiche alle istruzioni della routine, che cambiano solo se selezioni **Cambiala**. Seleziona **Lasciala così** per non modificarla. Se correggi solo la bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare una routine e la tua Machine si occuperà del resto.

Se hai più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne contiene già. **Recupera dati** esegue prima un comando, nella sua cartella (oppure nella cartella home se il campo è vuoto) e per il numero massimo di secondi indicato. Ciò che il comando stampa viene passato alla routine. Se non ci sono istruzioni, il testo stampato diventa il risultato.

Se due esecuzioni consecutive non riescono per lo stesso motivo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non è possibile accedervi o se manca una pagina di ricerca. In tal caso, ti avvisa una volta e aspetta. Apri la routine per risolvere il problema. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Le routine che hai messo in pausa restano in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e il risultato **Niente di nuovo** non mettono una routine in pausa. **Provalo** non conta tra i due tentativi non riusciti.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito dal controllo. Anche un comando Recupera dati non riuscito viene segnalato allo stesso modo.

Ogni comando deve essere su una riga ed è eseguito senza shell: non puoi usare pipe o variabili. Gli script sono configurati solo da te, nella tua dashboard. Anche una prova o **Provalo** esegue Recupera dati e lo segnala, ma non invia né salva nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe solo leggere.

## Dalle tue attività di OpenClaw

Se in passato hai creato attività programmate in OpenClaw, la tua Machine le legge, senza modificarle, e propone quelle adatte come routine sotto **Suggerito**. Ogni attività è stata eseguita una volta, quindi puoi vedere un risultato reale.

La routine mantiene le tue correzioni all’attività ed esclude ciò che ha inviato o pubblicato. Se un’attività eseguiva uno script o leggeva i dati raccolti da uno script, li importa come Recupera dati. **Aggiungi** crea una routine. Seleziona **No, grazie** per non ricevere più proposte per quell’attività. Se un’attività ti ricordava di fare qualcosa, viene proposta nella sezione Attività come attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo esegue subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un weekend tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. L’attività viene disattivata solo se selezioni **Disattiva**. Puoi riattivarla in OpenClaw. Seleziona **Tienilo** per lasciare attive entrambe.

## In base alle tue attività

La tua Machine nota anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di fila, come «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii con regolarità, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le email della scuola o del club che inoltri al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesta 4 volte di fila» o «Inoltrate 6 email a Sam in 3 settimane». È stato eseguito una volta, quindi puoi vedere un risultato reale. Potrebbe essere un riepilogo del team, un breve aggiornamento prima di una chiamata settimanale, un riepilogo dell’assistenza o del team di sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: un riepilogo di notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non propone nulla.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Seleziona **No, grazie** per non ricevere più quel suggerimento. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, quindi Work e Personal non vengono mescolati. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
