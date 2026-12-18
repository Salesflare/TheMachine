---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: ca907ca675d6b334
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: "ogni lunedì alle 9, riepiloga le trattative aperte" oppure "ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere". Poi tocca **Aggiungi**.

Se non specifichi un orario, la routine viene eseguita alle 8:00, secondo l’orologio della tua Machine. La prima volta che viene eseguita, le viene assegnato un nome breve.

Con **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di conservarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva secondo la frequenza scelta, **Cambia** prova formulazioni diverse o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può anche avviarsi quando arriva un messaggio. Inizia con "ogni volta che", poi indica cosa succede, una virgola e cosa fare: "ogni volta che un cliente segnala un bug, cerca segnalazioni già esistenti su GitHub e prepara un messaggio di risposta". Aggiungi una condizione con "solo se": "ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio".

Il test viene eseguito con **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fin dove è arrivata. Se i tuoi messaggi iniziano più avanti, come nel caso di una casella appena collegata, indica da dove partono. Puoi ripetere il test con **Verifica con la cronologia** sulla scheda della routine. La scheda mostra **Quando** e cosa succede, al posto della frequenza.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato e il risultato mostra cosa ha letto e cosa ha escluso. Non viene inviato né salvato nulla. **Provalo sul prossimo** usa un altro messaggio.

Per avviare una skill in questo modo, seleziona **Esegui quando…** nella skill, in Apprendimento > Skill. La scheda della routine mostra il nome della skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio ("su Slack", "via email") o una riunione ("un invito a una riunione"). Indica un indirizzo o un dominio ("chiunque abbia un indirizzo acme.com") per controllare solo quei mittenti. Indica un’azienda, Lavoro o Personale per limitare la ricerca a quell’area.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi importati al primo collegamento di un account, sui tuoi messaggi o su contenuti creati dalla tua Machine, come la bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno avviata: legge solo i messaggi di quell’area e usa solo ciò che la tua Machine ha imparato lì. Le bozze restano in attesa di un tuo intervento in un’attività, come per qualsiasi altra routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e la sua area. Solo quando le tue istruzioni richiedono una valutazione, come "segnala un bug", un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, così il costo resta basso.

I messaggi nella stessa conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto Slack conta come una conversazione; in un canale, invece, contano i thread. Una nuova risposta di un cliente in una conversazione Intercom conta come un nuovo messaggio e il piccolo modello legge quella risposta. Se un’esecuzione è ancora in attesa, include i nuovi messaggi.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando raggiungi il limite giornaliero, la scheda mostra In pausa per oggi e indica quanti messaggi sono stati esclusi. Se aumenti il limite, la routine riparte subito.

Con Nessun limite, continuano ad applicarsi il limite giornaliero dei messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Si applica anche il budget giornaliero di utilizzo della routine: quando si esaurisce, la routine resta in pausa fino al giorno dopo.

**Cambia quando** permette di passare da una frequenza alle istruzioni "ogni volta che ..." e viceversa. **Metti in pausa** interrompe i controlli; dopo **Riprendi**, la routine riparte dai messaggi che arrivano da quel momento.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta alla settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine. **Modifica** permette di cambiarle o di cambiare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare un messaggio con il numero di newsletter e cosa farebbe la routine, insieme a **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge come farebbe **Aggiungi** qui. Con **No, grazie** non viene più proposta, e lo stesso vale per un modello che avevi già aggiunto.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per annullare l’iscrizione, usa il link di disiscrizione con un clic della mailing list oppure, se l’invio è attivo, invia un’email di disiscrizione dal tuo indirizzo. Altrimenti, la tua Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se devi accedere, superare un CAPTCHA o fare una scelta, la riga spiega perché e mostra **Apri la pagina di disiscrizione**.

Se vuoi evitare che una mailing list crei attività, ma continuare a riceverne le email, scrivi "Da questa lista non serve creare attività" nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte e non annullano mai l’iscrizione al gruppo. Se il mittente non offre un modo per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta i messaggi nella cartella Posta indesiderata e Gmail li segna come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato quando apri la posta. Finché l’attività resta aperta, i nuovi messaggi spam si aggiungono alla stessa attività.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nella cartella spam. In questo caso, **Spam** apre un link per contrassegnare il messaggio in Gmail e la tua Machine ricorda che quel mittente è spam. Se non hai collegato un account di posta, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un messaggio che inizia con “Re:” conta come conversazione solo in un thread a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Se hai selezionato **Non è spam** per un mittente, in quella casella non ti verrà più chiesto. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella di posta, riesce a raggiungere di nuovo la casella, comparirà nella prossima attività con l’indicazione **Già segnato come spam** e l’opzione **Spam** già selezionata. Basta un tocco per confermare.

**Spam** sposta solo quella email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da zero. Anche i messaggi che hai spostato manualmente nella cartella spam aiutano a individuare email simili.

Non cambia nulla finché non confermi nell’attività o rispondi di sì in [Chat](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare dei mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è conclusa e mostra **Segna come fatto**.

**Riepilogo giornaliero** seleziona, una volta al giorno, le poche newsletter che vale la pena leggere e le raccoglie in un’unica attività. Per ognuna spiega in una riga perché è importante per te. Tocca una newsletter per leggere l’email oppure usa **Apri nella tua posta**. Vengono considerate solo le newsletter, mai le email di altre persone, le ricevute o i messaggi di mittenti da cui ti sei disiscritto. Sono escluse anche le email che hai già letto. Se non c’è nulla di interessante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** disponibili su ogni selezione. Gli argomenti usati per la selezione sono indicati nella scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × oppure aggiungine uno. Gli argomenti tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su quei contenuti, entro un limite giornaliero, così il costo resta basso. **Cambia quando** imposta l’orario. Se cambi le istruzioni, la routine funziona come qualsiasi altra routine, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi e a cui scrivi personalmente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel canale in cui parlate di solito, come la chat WhatsApp o il thread email, e nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata un’attività.

I compleanni provengono dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, che viene letto ogni mattina anche quando non è sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata autonomamente e dal campo data chiamato Birthday di una persona nel Graph. Se non è ancora stato trovato nessun compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa**: la tua Machine apre la pagina nel proprio browser, scorre finché non sono stati caricati tutti i mesi e legge il nome e la data di compleanno di ogni amico. Indica quanti compleanni ha trovato e quali persone corrispondono a quelle nel tuo Graph, in base a nome e cognome. Se più persone hanno lo stesso nome, vengono ignorate e indicate nell’elenco.

Solo con **Salva** i dati vengono aggiunti alla pagina di ogni persona: il compleanno e, se non ha ancora una foto, la foto profilo di Facebook. Un compleanno o una foto che hai già impostato restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene letta di nuovo automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve avere una sessione Facebook attiva. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. La tua Machine non accede mai al posto tuo.

Le persone che non sono presenti nel tuo Graph vengono conteggiate e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte in una volta, anche dopo aver toccato Salva. Per ciascuna aggiunge il nome e il compleanno, senza mai condividerli con una Fleet di lavoro. Se una persona è già presente nel tuo Graph o è stata eliminata definitivamente, viene ignorata. I promemoria dei compleanni vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente quelle persone, anche dopo aver usato **Importa di nuovo**.

**Abbonamenti e prove** legge le ricevute, le fatture e le notifiche di rinnovo una volta al mese e raccoglie gli abbonamenti in un’unica attività. Per ognuno indica il costo, la data del prossimo addebito e un avviso se sta per finire una prova o se il prezzo aumenta. Elenca solo gli abbonamenti di cui è sicura. Se non ne trova, non viene creata un’attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo di un abbonamento che hai scelto di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento o prepara una bozza con la richiesta di annullamento, che viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività quando un addebito di rinnovo o la fine di una prova è previsto entro 7 giorni.

Per completare l’operazione sul sito, ad esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: la tua Machine procede nel proprio browser, ma qualsiasi operazione che va oltre ciò che hai chiesto attende una tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda di tanto in tanto di farti sentire con una persona cara, solo quando c’è un motivo concreto. Nella scheda scegli chi includere da un breve elenco di persone con cui hai scambiato messaggi in entrambe le direzioni per mesi, oppure tocca **Qualcun altro** per cercare nel Graph chiunque altro per nome o indirizzo. Premi Invio per aggiungere il primo risultato e Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Rimuovi una persona con ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco previsto per il mese prossimo, vengono ricontrollate subito dopo quella data insieme ai messaggi più recenti. Viene creata un’unica attività con il motivo del promemoria e un breve messaggio preparato nel canale in cui parlate di solito, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

La routine invia al massimo due promemoria alla settimana e uno al mese per persona, e non ne invia a chi ha sentito di recente. Con **Non serve** su un promemoria, la routine aspetta più a lungo prima di riproporlo per quella persona, e ogni volta aspetta ancora di più.

Non invia mai notifiche e resta nell’area Personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (contenuti ricevuti sui tuoi account di lavoro o promesse e informazioni sul lavoro) e, se possibile, prepara i messaggi in una conversazione non lavorativa.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, puoi aggiungere altri filtri con parole tue, ad esempio “sotto i 300, entro 30 km, senza ‘per ricambi’”. Ogni ricerca è una routine separata, quindi aggiungila di nuovo per la prossima.

Ogni 3 ore la routine apre la ricerca nel browser della tua Machine e cerca annunci che non ha ancora visto. Prezzo, distanza e parole da escludere vengono controllati prima, con codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci migliori vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della tua Machine.

Finché l’attività resta aperta, le nuove occasioni si aggiungono in cima, il conteggio aumenta e ricevi una nuova notifica, perché le buone offerte finiscono in fretta. Quando segni l’attività come fatta, la prossima occasione crea una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine limita i controlli per contenere i costi e non disturbare: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione, con una pausa tra uno e l’altro, e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA e una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti tutti gli altri, così quelle successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo antirobot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser della tua Machine. Accedi o supera il controllo tu, da lì. La volta successiva la routine proverà di nuovo a leggere la pagina. La tua Machine non accede mai né supera i controlli al posto tuo e non contatta mai i venditori, non fa offerte e non compra.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o cambiare i filtri; **Cambia quando** permette di scegliere un’altra frequenza, ad esempio “ogni 6 ore”.

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e nota cosa acquisti più volte, come caffè, cibo per animali o vitamine. Quando è probabile che sia arrivato il momento di riacquistare un prodotto, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se la tua Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. La tua Machine non compra mai nulla al posto tuo.

La routine richiede almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto singolo o un intervallo insolito non crea un’attività. Per ora, controlla i negozi che usano Shopify. La tua IA legge solo le nuove email d’ordine di quei negozi, con una breve domanda per ogni esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso prodotto chiude l’attività aperta.

**Unire i puntini** legge affiancati i tuoi thread recenti una volta alla settimana, per individuare attività che emergono solo collegando conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e in un altro thread c’è la soluzione, oppure una data di famiglia coincide con una prenotazione.

Crea al massimo quattro attività alla settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Lavoro e Personale non vengono mai mescolati. Un collegamento poco convincente, una data già passata o un argomento già coperto da un’attività non creano una nuova attività. I thread già collegati non vengono collegati di nuovo. Se non emerge nulla di chiaro, la routine mostra **Niente di nuovo**.

Legge ogni thread una volta e lo ricontrolla solo quando arriva un nuovo messaggio, quindi in una settimana pone alla tua IA solo alcune brevi domande. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa creerebbe senza creare attività.

**Scoperte** cerca sul web una volta alla settimana informazioni che potrebbero cambiare il tuo modo di agire: un bando o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. È normale che non trovi nulla di utile: in tal caso non crea un’attività.

Lavoro e Personale vengono controllati separatamente e ogni scoperta crea un’attività discreta nell’area corrispondente, con una breve spiegazione e link alle fonti. Non cerca mai due volte la stessa cosa nella stessa settimana e non ti mostra mai due volte la stessa pagina. **Non serve**, con una spiegazione, aiuta a orientare le ricerche. Due indicazioni sullo stesso argomento lo escludono. **Fallo** su una scoperta permette solo di leggere e preparare una bozza: per iscriversi o inviare qualcosa serve la tua autorizzazione.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del tuo riepilogo e l’anno in corso o quello successivo, ad esempio “small software firm innovation grant”. Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le modifiche alle istruzioni orientano la ricerca, ma la routine continua a funzionare con il proprio codice e non modificano mai ciò che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca sul web già disponibile sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni originali, funziona con il proprio codice e non usa il tuo piano IA. Per esempio, Pulizia spam elenca prima con il codice i nuovi messaggi di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova; Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il nome, le istruzioni non cambiano. Se modifichi le istruzioni, la routine funziona come qualsiasi altra, seguendo le tue parole.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email. Se modifichi Compleanni, il risultato mostra al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario scelto, la tua Machine legge ciò che serve, come messaggi, riunioni e Graph, e pubblica il risultato nella pagina Routine. Ogni risultato mostra **Pronta**, **Niente di nuovo** con una spiegazione oppure **Non ha funzionato** con una spiegazione. Un’esecuzione che termina senza risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono pagine trovate nei contenuti letti o in una ricerca, indirizzi di pagine normali e siti conosciuti, mai un indirizzo inventato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo la tua conferma nell’attività.

Quando l’attività di una routine prevede la pubblicazione di un post o l’invio di un messaggio, la routine completa tutti i passaggi precedenti e mostra la bozza, ad esempio **Pubblicherò su X:**. Dopo un’esecuzione effettiva, la bozza diventa un’attività da approvare; il test mostra solo la bozza.

Il nome indica l’argomento e dove verrà pubblicato. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, ad esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se la tua Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà pubblicato il contenuto, ad esempio Lavoro per l’account X della tua azienda, quindi non ti verrà chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, scelte in base a ciò che fa la routine: legge per intero solo quelle pertinenti. I nomi delle skill usate sono indicati sotto **Usate:**. Una skill non può mai far inviare o modificare nulla a una routine.

Le routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve; **Mostra altro**, oppure un tocco sul risultato, lo apre per intero.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scrivere una ricetta per automatizzare la lettura delle stesse informazioni ogni volta, ad esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima con codice semplice, poi l’IA seleziona ciò che conta e lo riassume, usando meno token. Una ricetta si limita a leggere. Se smette di funzionare, la routine legge da sola e la corregge. La ricetta compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una volta sola, soltanto la più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa quando il tuo piano IA ha poca disponibilità, come tutti i processi in background. **Esegui ora** avvia subito la routine, prima di quelle programmate; il risultato compare sulla scheda quando è pronto. Se un’esecuzione si blocca o non può partire quel giorno, viene indicata come non riuscita e la routine riprova all’esecuzione successiva.

## Modifica o interrompila

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni; la frequenza e i risultati ottenuti restano invariati. **Cambia quando** permette di specificare una nuova frequenza con parole tue, ad esempio "ogni giorno feriale alle 8". Entrambe le opzioni mostrano **Salva** e **Annulla**. Sul computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine, e le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Fermane una per aggiungerne un’altra.

Quando usi **Chiedi modifiche** su un’attività della routine o scrivi nella chat, e la tua nota vale per tutte le esecuzioni, ad esempio "non usare mai emoji", l’attività propone **Cambia anche la routine**, sia nell’attività sia nella chat, sotto la risposta. Mostra cosa cambierà nelle istruzioni della routine, che verrà modificata solo se tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la correzione riguarda solo quella bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Per chi vuole più controllo, una routine può anche eseguire i comandi che scrivi sulla tua Machine. Apri il menu ⋯ e scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo quando una routine ne contiene già. **Recupera dati** esegue prima un comando, nella sua cartella (se non ne indichi una, usa la cartella home), per il numero di secondi specificato. L’output del comando viene passato all’esecuzione. Se non specifichi istruzioni, l’output diventa il risultato.

**Verifica** riceve il risultato come input al termine dell’esecuzione. Se il comando termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio restituito dal controllo. Anche un errore del comando Recupera dati viene mostrato allo stesso modo.

Ogni comando deve stare su una sola riga e viene eseguito senza shell: non puoi usare pipe o variabili. I passaggi di script sono personali e si configurano solo nella tua dashboard. Anche un test o **Provalo** esegue Recupera dati e lo indica, ma non invia né conserva nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli adatti, sotto **Suggerito**. Ogni job viene eseguito una volta, così puoi vedere un risultato reale.

La tua Machine conserva le correzioni che hai apportato al job ed esclude ciò che ha inviato o pubblicato. Se un job ha eseguito uno script o ha letto dati raccolti da un job con script, lo script viene aggiunto come Recupera dati. **Aggiungi** lo trasforma in una routine; con **No, grazie** non ti verrà più chiesto di quel job. Se un job ti ricordava di fare qualcosa, viene invece proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, per vedere risultati più recenti, ad esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva** e puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a ciò che fai

La tua Machine nota anche le attività che svolgi con una certa frequenza e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta, per almeno tre volte consecutive, ad esempio "riepiloga i ticket di assistenza aperti" ogni lunedì;
- un’email che invii con regolarità, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, ad esempio email della scuola o di un club al tuo partner: un riepilogo settimanale evita di inoltrarle ogni volta;
- la stessa richiesta a cui rispondi con regolarità, come l’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, ad esempio "Richiesto 4 volte di seguito" o "Inoltrate 6 email a Sam in 3 settimane", ed è già stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe essere un riepilogo per il team, un briefing prima di una chiamata settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: un riepilogo delle notizie basato solo sulle tue newsletter, mai un riepilogo generico. Se non trova nulla di adatto, non mostra suggerimenti.

La tua Machine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento alla settimana, senza inviare notifiche. Con **No, grazie**, il suggerimento non viene più riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, quindi Lavoro e Personale non vengono mescolati. Tutto resta sulla tua Machine. Se chiudi un’attività con regolarità, viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per "pagare l’affitto il primo del mese" e una routine per "ogni venerdì, dimmi quali trattative sono ferme".
