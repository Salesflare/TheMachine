---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 6a600b66594e1c12
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina feriale, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario è quello impostato sulla tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di confermare. Non viene inviato né salvato nulla. Poi **Aggiungi** la mantiene attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla se ci sono segnalazioni simili su GitHub e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

Il test è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero attivata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi qualche centinaio di messaggi e indica fino a quando è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da dove partono. Tocca **Verifica con la cronologia** sulla scheda per ripetere il test. La scheda mostra **Quando** e cosa succede, al posto della frequenza.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato e mostra il risultato, cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** nella sezione Apprendimento > Skill. La scheda indica il nome della skill.

La routine controlla email e chat, a meno che tu non indichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quei messaggi. Indica un’azienda, Work o Personal per limitare il controllo a quell’area.

Controlla solo i messaggi arrivati dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi che arrivano quando colleghi un account per la prima volta, sui tuoi messaggi o su quelli creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno avviata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze vengono mostrate in un’attività, come per qualsiasi altra routine.

Prima vengono eseguiti i controlli semplici: il tipo di messaggio, chi l’ha inviato e la relativa area. Solo quando le tue istruzioni richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi a gruppi, con un limite giornaliero, per contenere i costi.

I messaggi in una conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; un canale viene suddiviso in base ai thread. Una nuova risposta di un cliente in una conversazione su Intercom conta come un nuovo messaggio, che viene letto dal piccolo modello. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando esaurisci le esecuzioni giornaliere, la scheda mostra «In pausa per oggi» e conta i messaggi esclusi. Se aumenti il limite, la routine riparte subito.

Anche con Nessun limite, si applicano il limite giornaliero ai messaggi controllati dal piccolo modello e il budget di utilizzo, oltre al budget giornaliero di ogni routine. Quando quest’ultimo si esaurisce, la routine viene messa in pausa fino al giorno successivo.

**Cambia quando** permette di passare da una frequenza alle istruzioni «ogni volta che…». **Metti in pausa** interrompe i controlli. Dopo averla **Riprendi**, la routine ricomincia dai messaggi in arrivo.

## Modelli

Nella sezione **Modelli**, in fondo a Routine, **Aggiungi** attiva una routine già pronta. La routine viene eseguita subito una volta, poi ogni mattina alle 7:30. Pulizia spam viene eseguita ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese. La scheda mostra le istruzioni, come per qualsiasi routine, e con **Modifica** puoi cambiarle o modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata, una riga sopra le tue attività indica quante ne sono arrivate e cosa farebbe la routine. Succede se ne arrivano almeno 25 in una settimana da almeno 5 mittenti. Puoi scegliere **Attiva** o **No, grazie**.

Pulizia spam viene proposta allo stesso modo se in una settimana hai spostato manualmente almeno 5 email nella cartella Spam. **Attiva** la aggiunge come fa **Aggiungi** qui. Se scegli **No, grazie**, non verrà proposta di nuovo. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti usa il link di disiscrizione con un clic della mailing list oppure l’email di disiscrizione inviata dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se servono l’accesso, un captcha o altre scelte, dovrai occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi evitare di creare attività per una mailing list, ma continuare a riceverne le email, scrivi «Questa lista non deve creare attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome dell’autore e non ti disiscrivono mai dal gruppo. Se il mittente non offre una modalità di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta i messaggi nella cartella Posta indesiderata e Gmail li contrassegna come spam. La routine controlla la posta ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. I nuovi messaggi di spam vengono aggiunti alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nella cartella Spam. In questo caso, **Spam** mostra un link per contrassegnare il messaggio in Gmail e The Machine memorizza il mittente come spam. Se non è collegato alcun account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un messaggio che inizia con «Re:» conta come conversazione solo in un thread a cui hai già partecipato. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà chiesto di nuovo di valutare un mittente per cui hai selezionato **Non è spam** in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella tua casella, riesce a inviarti un’altra email, comparirà nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Ti basta un tocco per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da capo. Le email che hai spostato tu nella cartella Spam aiutano anche a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o rispondi di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre vengono caricate le immagini. Con Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

I mittenti che hai già valutato non vengono più proposti. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai valutato tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona le poche newsletter che vale la pena leggere e le raccoglie in un’unica attività al giorno. Per ognuna, una riga spiega perché potrebbe interessarti. Tocca una newsletter per leggere l’email o usa **Apri nella tua posta**. Vengono incluse solo le newsletter, mai le email di persone, le ricevute o i mittenti da cui ti sei disiscritto. Non vengono incluse le email che hai già letto. Se non c’è niente di interessante, non viene creata alcuna attività.

La routine impara cosa ti interessa da ciò che apri, contrassegni con una stella o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** disponibili per ogni proposta. Gli argomenti selezionati sono indicati sulla scheda della routine, nelle sezioni **Più su** e **Meno su**. Tocca × per rimuovere un argomento o aggiungine uno. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello aperto e non invia mai notifiche.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone una breve domanda sulla newsletter alla tua IA. Si applica un limite giornaliero, per contenere i costi. Con **Cambia quando** puoi impostare l’orario. Dopo aver modificato le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nella chat o nella conversazione email in cui di solito parli con quella persona, per esempio nella sua chat di WhatsApp o nel thread email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono recuperati dai tuoi calendari, dagli eventi dei compleanni e dal calendario Compleanni di Google, che viene letto ogni mattina anche se non è sincronizzato, e dal calendario Compleanni di Outlook; dai tuoi contatti Google su una Machine ospitata in autonomia; e da un campo data chiamato Birthday relativo a una persona nel Graph. Se non è ancora stato aggiunto alcun compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerla.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre finché non sono stati caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Indica quante persone ha trovato e chi corrisponde a persone nel tuo Graph in base al nome e al cognome. Se un nome corrisponde a più persone, viene ignorato e riportato nell’elenco.

Solo con **Salva** le informazioni vengono aggiunte alla pagina di ogni persona: il compleanno e, se la persona non ha ancora una foto, la sua immagine del profilo Facebook. Un compleanno o una foto che hai aggiunto tu non vengono modificati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente. Per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Le persone che non sono nel tuo Graph vengono conteggiate e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte insieme, anche dopo aver toccato Salva. Per ognuna vengono aggiunti il nome e il compleanno. Non vengono mai condivise con una Fleet di lavoro. Una persona viene ignorata se il suo nome è già presente nel Graph o se in passato l’hai eliminata definitivamente. I promemoria dei compleanni vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente le persone appena aggiunte, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** controlla una volta al mese le ricevute, le fatture e le notifiche di rinnovo e raccoglie gli abbonamenti in un’unica attività. Per ognuno indica il costo, la prossima data di addebito e un avviso se sta per terminare un periodo di prova o se il prezzo è aumentato. Vengono elencati solo gli abbonamenti identificati con certezza. Se non ne trova, non viene creata alcuna attività.

Per ognuno scegli **Tieni** o **Disdici**. Un abbonamento che scegli di tenere non viene riproposto, a meno che il prezzo non cambi. Con **Disdici** trovi la pagina per annullare l’abbonamento oppure una bozza in cui chiedi di annullarlo. La bozza viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno se un periodo di prova o un rinnovo verrà addebitato entro 7 giorni e, in tal caso, crea un’attività.

Per completare l’operazione sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta equivale alla tua autorizzazione: The Machine procede nel proprio browser, ma qualsiasi operazione non inclusa nella richiesta resta in attesa della tua conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti invita ogni tanto a farti sentire da una persona cara, solo quando c’è un motivo concreto. Sulla scheda scegli chi includere da un breve elenco di persone con cui scambi messaggi da mesi, in entrambe le direzioni. Puoi anche toccare **Qualcun altro** per trovare nel Graph altre persone per nome o indirizzo. Premi Invio per aggiungere il primo risultato e Esc per chiudere. I contatti di lavoro e i colleghi non vengono mostrati. Tocca × per rimuovere una persona.

La routine invia un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico di cui parlare: una notizia condivisa, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. L’attività spiega il motivo e contiene un breve messaggio già scritto nella lingua della persona, nella chat o nella conversazione che usi di solito. Il messaggio viene inviato solo quando lo invii tu. Se non c’è niente da dire, non viene creata alcuna attività.

La routine invia al massimo due promemoria a settimana, uno per persona al mese e nessuno a chi hai sentito di recente. Con **Non serve** il promemoria per quella persona viene rimandato più a lungo, e ogni volta il rinvio aumenta.

La routine non invia mai notifiche e resta nell’area Personal: non viene mai condivisa con una Fleet di lavoro, non si basa su attività di lavoro, come quelle ricevute dagli account di lavoro o promesse e fatti di lavoro, e, se possibile, prepara il messaggio in una conversazione non di lavoro.

**Occasioni di seconda mano** monitora una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che preferisci, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, niente “da riparare”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore la routine apre la ricerca nel browser di The Machine e individua gli annunci che non ha ancora visto. Il prezzo, la distanza e le parole da escludere vengono controllati prima con codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto e la tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, con foto, titolo, prezzo e un breve giudizio per ognuno. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni migliori durano poco. Quando contrassegni l’attività come completata, le nuove occasioni vengono raccolte in una nuova attività. Se un’esecuzione non trova niente di interessante, non cambia nulla.

La routine limita le operazioni per essere discreta e contenere i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro, e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Per ogni annuncio pone alla tua IA una breve domanda e le mostra una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti gli altri, così le esecuzioni successive mostrano solo quelli nuovi.

Se il sito chiede di accedere, mostra un controllo anti-robot o interrompe la lettura, un’attività ti avvisa e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o completa il controllo tu stesso. Alla prossima esecuzione la routine riproverà a leggere la pagina. The Machine non accede mai al tuo posto e non supera i controlli per te. Non contatta mai i venditori, non fa offerte e non acquista nulla.

Con **Modifica ricerca** sulla scheda della routine puoi inserire un nuovo indirizzo o modificare i filtri. Con **Cambia quando** puoi scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli acquisti ricorrenti, come caffè, cibo per animali o vitamine. Quando è probabile che tu debba ricomprare un prodotto, crea un’attività con il nome del prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre il [checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, quando The Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari. Un acquisto singolo o un intervallo insolito non crea alcuna attività. Al momento controlla i negozi che usano Shopify. La tua IA legge solo le nuove email con gli ordini di questi negozi e pone una breve domanda per ogni esecuzione. Queste attività non inviano notifiche. Se ordini di nuovo il prodotto, l’attività aperta viene chiusa.

**Unire i puntini** legge una volta a settimana, fianco a fianco, i tuoi thread recenti, per individuare attività che emergono solo collegando thread diversi. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data di famiglia coincide con una prenotazione.

La routine crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Non unisce mai Work e Personal. Se un collegamento è debole, una data è già passata o l’attività è già coperta da un altro to-do, non viene creata alcuna attività. I thread già collegati una volta non vengono collegati di nuovo. Se non trova niente di chiaro in una settimana, mostra **Niente di nuovo**.

Ogni thread viene letto una volta e riletto solo quando arriva un nuovo messaggio, quindi alla settimana la tua IA elabora solo alcune brevi domande. **Esegui ora** avvia subito il controllo. Con **Provalo** in **Modifica** puoi vedere cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat, tra cui Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri. Li confronta anche tra loro: un messaggio su WhatsApp può cambiare il significato di un’email di alcuni mesi prima. Work e Personal non vengono mai confrontati. La funzione non è ancora disponibile per tutti: compare in Modelli solo sulle Machine in cui è stata attivata.

Una funzione appena rilasciata potrebbe risolvere un dubbio di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un presupposto non più valido.

L’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo». Include entrambi i messaggi e una bozza o un confronto.

Non viene inviato niente automaticamente. I messaggi di aggiornamento, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. Se scegli **Non serve**, il thread precedente viene escluso anche se arriva un altro aggiornamento. La routine controlla solo un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare alcune corrispondenze. Tocca **Ferma** per interrompere i controlli.

**Scoperte** cerca sul web, una volta a settimana, informazioni che potrebbero influire sulle tue decisioni: un finanziamento o una scadenza adatti al tuo lavoro, una norma che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. La ricerca si basa sui tuoi progetti, sulle attività lasciate aperte per giorni, su ciò che la routine ha imparato su di te e sugli interessi del riepilogo. Spesso non trova nulla e in tal caso non viene creata alcuna attività.

Work e Personal vengono controllati separatamente e ogni scoperta è un’attività discreta nella relativa area, con una breve spiegazione e i link alle fonti. La routine non cerca due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Con **Non serve** e una motivazione puoi orientare la ricerca, mentre due attività sullo stesso argomento la fermano. **Fallo** su una scoperta serve solo a leggere e preparare una bozza. Per iscriversi o inviare qualcosa serve la tua conferma.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del riepilogo e l’anno in corso o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le modifiche alle istruzioni orientano la ricerca, ma la routine continua a usare il proprio codice e non cambiano mai quali informazioni può inviare una ricerca.

Le ricerche usano il servizio di ricerca web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA, e si interrompe quando lo raggiunge.

Finché una routine modello mantiene le istruzioni del modello, usa il proprio codice e non il tuo piano IA. Pulizia spam, per esempio, elenca prima con il codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo quando ce n’è una. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il nome, le istruzioni restano quelle. Dopo aver modificato le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Una versione modificata di Compleanni mostra il risultato e al massimo una bozza, non un’attività per ogni persona. Con **Torna al modello** in **Modifica** puoi ripristinare le istruzioni originali.

## Cosa fa una routine

All’ora prevista, la tua Machine legge ciò che serve, come i messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con il motivo oppure **Non ha funzionato** con il motivo. Un’esecuzione che termina senza un risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, indirizzi di pagine semplici e siti conosciuti, ma mai un indirizzo inventato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo che lo hai confermato nella relativa attività.

Quando il compito di una routine prevede la pubblicazione di un post o l’invio di un messaggio, la routine svolge tutti i passaggi fino a quel punto e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione vera, la bozza viene mostrata in un’attività da approvare. Un’esecuzione di prova mostra solo la bozza.

Il nome indica di cosa si occupa la routine e dove invia il risultato. Con **Dalla tua routine**, sotto il nome, puoi aprirla. Il pulsante indica il passaggio da eseguire, per esempio **Prepara il post**: prepara il post, ma non lo pubblica. Pubblicalo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà inviato il contenuto, per esempio Work per l’account X della tua azienda, così non dovrai spostarla.

Un’esecuzione può seguire le [skill](skills.md) attive, in base a ciò che fa la routine: vengono lette per intero solo quelle pertinenti. Il risultato le indica sotto **Usate:**. Una skill non può mai far inviare o modificare qualcosa a una routine.

Le tue routine sono nella sezione **Le tue routine**, sotto eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Con **Mostra altro**, oppure toccando l’anteprima, puoi aprire il risultato completo.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare da sola una procedura per le operazioni di lettura che si ripetono sempre nello stesso modo, per esempio quali email o modifiche su GitHub controllare. Le esecuzioni successive le leggono prima con codice semplice. L’IA si limita a selezionare ciò che conta e a scriverlo, usando meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione legge da sola e la corregge. La trovi in **Avanzate: passaggi di script**, nel menu ⋯.

## Giorni senza esecuzioni

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita solo la più recente, una volta. Ogni data viene eseguita una sola volta, anche dopo il riavvio.

Le routine vengono eseguite una alla volta e restano in attesa quando il limite di utilizzo del tuo piano IA è basso, come per tutte le attività in background. **Esegui ora** avvia la routine subito, prima delle esecuzioni programmate. Il risultato compare sulla scheda quando è pronto. Se un’esecuzione si blocca o non può iniziare quel giorno, viene indicata come non riuscita e la prossima esecuzione ci riprova.

## Modifica o interrompi una routine

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, ma mantiene la frequenza e i risultati già ottenuti. **Cambia quando** permette di inserire una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa vengono elencate sotto **In pausa**, sotto le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Quando usi **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Vengono mostrate le modifiche alle istruzioni della routine, che vengono applicate solo quando tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se correggi solo la bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere uno script: descrivi con parole tue cosa deve fare una routine e la tua Machine si occupa del resto.

Gli utenti esperti possono anche eseguire comandi personalizzati sulla propria Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne contiene già. **Recupera dati** esegue prima un comando nella relativa cartella, o nella cartella home se non ne indichi una, per un massimo di secondi pari al limite impostato. L’output viene passato all’esecuzione. Se non ci sono istruzioni, l’output diventa il risultato.

Se due esecuzioni consecutive falliscono nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella o non è possibile accedervi, o se manca una pagina di ricerca. In tal caso ti avvisa una volta e resta in attesa. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando la configurazione funziona di nuovo. Una routine che hai messo in pausa resta in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e **Niente di nuovo** non sospendono una routine. **Provalo** non conta tra i due errori.

**Verifica** riceve come input il risultato dell’esecuzione. Se il comando termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio restituito dal controllo. Se il comando di Recupera dati non riesce, viene mostrato lo stesso messaggio.

Ogni comando deve essere su una sola riga ed è eseguito senza shell: non puoi usare pipe o variabili. I passaggi di script sono personalizzati e vengono impostati solo dalla tua dashboard. Anche un’esecuzione di prova e **Provalo** eseguono Recupera dati e lo indicano, ma non inviano né conservano nulla. Una routine non invia mai niente, quindi un passaggio di script dovrebbe solo leggere.

## Dai tuoi job di OpenClaw

Se prima avevi creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli adatti, nella sezione **Suggerito**. Ogni routine è stata eseguita una volta, così puoi vedere un risultato reale.

La routine mantiene le correzioni apportate al job e omette ciò che il job ha inviato o pubblicato. Se un job eseguiva uno script o leggeva dati raccolti da uno script, lo script viene aggiunto come Recupera dati. **Aggiungi** crea una routine. **No, grazie** impedisce di riproporti quel job. Se un job ti ricordava di fare qualcosa, viene invece proposto come attività ricorrente nella sezione To-do.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi altra routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, per vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo quando tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base alle tue attività

La tua Machine individua anche le attività che svolgi con regolarità e le propone come routine nella sezione **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di fila, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, come le email della scuola o del club che inoltri al tuo partner: un riepilogo settimanale gli evita di riceverle una per una;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha rilevato, per esempio «Richiesto 4 volte di fila» o «Inoltrate 6 email a Sam in 3 settimane», ed è stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi del riepilogo del team, di un briefing prima di una riunione settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo delle notizie basato solo sulle tue newsletter, mai uno generico. Se non trova niente di adatto, non viene mostrato alcun suggerimento.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** impedisce che quel suggerimento venga riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così Work e Personal non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
