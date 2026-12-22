---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì delle trattative aperte. Legge soltanto.
covers: tab:routines
code: routines.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 91889b84628bdffb
---
## Creare una routine

Apri **Routine** nella barra laterale e descrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00, secondo l’orologio della tua Machine. La prima esecuzione le assegna un nome breve.

Prima **Aggiungi** esegue una prova, così puoi vedere il risultato prima di confermare. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi descrivi cosa succede, aggiungi una virgola e indica cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se esistono già segnalazioni e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera i 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero attivata, senza eseguire nulla. Se la posta in arrivo è piena, controlla gli ultimi centinaia di messaggi e indica fino a quando è arrivata. Se i tuoi messaggi iniziano più di recente, per esempio perché hai appena collegato una casella, indica da quando. Puoi ripetere la verifica dalla scheda toccando **Verifica con la cronologia**. Al posto della frequenza, la scheda mostra **Quando** e cosa succede.

**Provala sull’ultima** la esegue davvero sul messaggio più recente che ha trovato e mostra il risultato, compreso cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** nella skill, in Apprendimento > Skills. La scheda della routine mostra il nome della skill.

La routine controlla email e chat, a meno che le tue parole non indichino un servizio («su Slack», «via email») o le riunioni («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quei mittenti. Indica un’azienda, Lavoro o Personale per restare in quell’area.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi che arrivano quando colleghi un account per la prima volta, sui tuoi messaggi o su ciò che crea The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno attivata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze restano in attesa di una tua attività, come per qualsiasi routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e la sua area. Solo quando le tue parole richiedono una valutazione, come «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una stessa conversazione avviano una sola esecuzione, e una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione, mentre un canale viene suddiviso in thread. Una nuova risposta di un cliente in una conversazione su Intercom conta come un nuovo messaggio, che viene letto dal piccolo modello. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando esaurisci le esecuzioni giornaliere, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Alzando il limite, la routine riparte subito.

Con Nessun limite, continuano ad applicarsi il limite giornaliero di messaggi controllati dal piccolo modello e il tuo budget di utilizzo, oltre al budget giornaliero di utilizzo della routine. Quando quest’ultimo si esaurisce, la routine resta in pausa fino a domani.

**Cambia quando** passa da una frequenza alle parole «ogni volta che…». **Metti in pausa** interrompe i controlli. Dopo **Riprendi**, la routine riparte dai messaggi che arrivano da quel momento.

## Modelli

In fondo a Routine, sotto **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le sue parole, come per qualsiasi routine, e **Modifica** permette di cambiarle o di cambiarne il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le tue attività compare una riga con il numero di newsletter e cosa farebbe la routine, insieme a **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge, proprio come fa **Aggiungi** qui. **No, grazie** evita che venga proposta di nuovo. Non viene mai riproposto un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, Lavoro e Personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. La disiscrizione usa il link per annullare l’iscrizione con un clic oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della lista nel proprio browser. Se è necessario accedere, superare un captcha o scegliere un’opzione, dovrai farlo tu. La riga spiega perché e mostra **Apri la pagina di disiscrizione**.

Se non vuoi attività da una lista, ma vuoi continuare a ricevere le sue email, scrivi «Da questa lista non serve creare attività» nella chat di una delle sue email.

Ricevute, ordini e avvisi di pagamento vengono esclusi. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre un metodo per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata, mentre Gmail lo contrassegna come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato quando arrivi. Le nuove email di spam si aggiungono alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** mostra un link per contrassegnare l’email come spam in Gmail e The Machine ricorda che il mittente è spam. Se non è collegato alcun account email, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» conta come conversazione solo in un thread a cui hai scritto. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente per cui hai scelto **Non è spam** in quella casella. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella, riesce a raggiungerla di nuovo, compare nella prossima attività come **Già segnato come spam**, con **Spam** già selezionato. Basta toccarlo una volta per confermare.

**Spam** sposta solo quella email, mai il resto della conversazione. Ogni email ricevuta tramite un gruppo o una mailing list viene valutata da zero. Anche le email che hai spostato manualmente nello spam aiutano a individuare quelle simili.

Non cambia nulla finché non confermi nell’attività o rispondi di sì in [Parla](talk-live.md). Tocca un mittente per leggere prima l’email: resterà come non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare con i mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completato**.

**Riepilogo giornaliero** seleziona ogni giorno, in un’unica attività, i pochi contenuti delle newsletter che vale la pena leggere. Ognuno include una breve spiegazione del perché è importante per te. Tocca un contenuto per leggere l’email oppure usa **Apri nella tua posta**. Vengono considerate solo le newsletter, mai le email di persone, le ricevute o quelle di mittenti da cui ti sei disiscritto, e mai ciò che hai già letto. Se non emerge nulla di interessante, non viene creata alcuna attività.

La routine impara cosa ti interessa da ciò che apri, contrassegni con una stella o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** di ogni contenuto. Gli argomenti che seleziona sono indicati nella scheda della routine, sotto **Più su** e **Meno su**. Puoi rimuoverne uno con × o aggiungerne uno. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, entro un limite, per contenere i costi. **Cambia quando** imposta l’orario. Se modifichi le parole della routine, questa viene eseguita come qualsiasi altra routine, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel canale che usi di solito con quella persona, per esempio la sua chat di WhatsApp o la vostra conversazione email, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi compleanno e il calendario Compleanni di Google, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in autonomia e da un campo data chiamato Birthday associato a una persona nel Graph. Se non è ancora presente alcun compleanno, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine la apre nel proprio browser, scorre la pagina finché non sono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Mostra quanti ne ha trovati e quali corrispondono a persone nel tuo Graph, confrontando nome e cognome. Se più persone hanno lo stesso nome, il compleanno viene saltato e il nome viene elencato.

Solo **Salva** li aggiunge alla pagina di ogni persona: il compleanno e, se ancora non ha una foto, la sua immagine del profilo Facebook. Un compleanno o una foto che hai impostato lì restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non legge più i compleanni da sola: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non l’ha fatto, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al posto tuo.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti insieme, anche dopo aver toccato Salva: ognuno viene aggiunto con nome e compleanno, senza mai essere condiviso con una Fleet di lavoro. Se il nome è già presente nel tuo Graph o apparteneva a una persona che hai eliminato definitivamente, viene saltato. I promemoria di compleanno continuano ad arrivare solo per le persone a cui scrivi.

**Annulla** nell’attività rimuove esattamente quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** controlla ogni mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso quando termina una prova o aumenta il prezzo. Elenca solo quelli di cui è sicura. Se non ne trova, non crea alcuna attività.

Per ciascuno, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo cosa fare per un abbonamento che hai tenuto, a meno che il prezzo non cambi. **Disdici** apre la pagina per annullare l’abbonamento o prepara una bozza per chiedere la disdetta. Il messaggio parte solo quando lo invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno se una prova o un rinnovo scade entro 7 giorni e, in tal caso, crea un’attività.

Per completare l’operazione sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tua autorizzazione: The Machine esegue l’operazione nel proprio browser e qualsiasi passaggio che vada oltre la tua richiesta resta in attesa della tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti invita di tanto in tanto a farti vivo con una persona a te vicina, solo quando c’è un motivo concreto. Nella scheda scegli chi includere da un breve elenco di persone con cui comunichi direttamente, in entrambe le direzioni e da mesi. In alternativa, tocca **Qualcun altro** per cercare nel Graph chiunque, per nome o indirizzo. Invio aggiunge il primo risultato, Esc chiude. I contatti di lavoro e i colleghi non vengono mostrati. Rimuovi qualcuno con ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità ha una data futura, come un trasloco il mese prossimo, la routine la ricontrolla subito dopo quella data, insieme ai messaggi più recenti. Crea un’unica attività con il motivo e un breve messaggio preparato nel canale che usi di solito con quella persona, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non c’è nulla da dire, non viene creata alcuna attività.

Invia al massimo due promemoria a settimana, uno al mese per persona, e nessuno per chi hai sentito di recente. Se scegli **Non serve** per un promemoria, la routine aspetta più a lungo prima di proporti di nuovo quella persona. Il tempo di attesa aumenta a ogni scelta.

Non invia mai notifiche e resta nell’area Personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro, compreso ciò che è arrivato sui tuoi account di lavoro o una promessa o un fatto legati al lavoro, e prepara il messaggio in una conversazione fuori dal lavoro, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca lì con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, niente “per ricambi”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore apre la ricerca nel browser di The Machine e cerca gli annunci che non ha ancora visto. Prezzo, distanza e parole escluse vengono controllati prima, con codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA ne valuta le condizioni dalla foto e dalla descrizione, e il venditore dalle recensioni, dalla valutazione e dall’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e una valutazione in una riga. Tocca un annuncio per aprirlo nel browser di The Machine.

Mentre l’attività è aperta, i nuovi annunci si aggiungono in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni vanno a ruba. Segna l’attività come completata e la prossima occasione ne avvia una nuova. Se un controllo non trova nulla di interessante, non cambia nulla.

La routine è progettata per non sovraccaricare i siti e contenere i costi: legge la ricerca una sola volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo pone una breve domanda alla tua IA e include una foto. Alla prima esecuzione controlla i più recenti e segna gli altri come già visti, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo antirobot o impedisce la lettura, un’attività te lo segnala con **Apri** per visualizzarlo nel browser di The Machine. Accedi o supera il controllo tu stesso: la routine riproverà a leggere alla prossima esecuzione. The Machine non accede mai al posto tuo e non supera i controlli per te. Inoltre, non contatta mai i venditori, non fa offerte e non acquista nulla.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o nuovi filtri. **Cambia quando** imposta un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme degli ordini dei negozi online nella tua posta e individua gli articoli che compri più volte, come caffè, cibo per animali o vitamine. Quando è probabile che sia arrivato il momento di ricomprarne uno, crea un’attività con l’articolo, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso articolo e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina dell’articolo. Controlla l’ordine e paga sulla pagina del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo a intervalli regolari, quindi un acquisto occasionale o un intervallo insolito non crea un’attività. Per ora vengono controllati i negozi che usano Shopify. La tua IA legge solo le nuove email con gli ordini di quei negozi, con una breve domanda per esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso articolo chiude l’attività ancora aperta.

**Unire i puntini** mette a confronto una volta a settimana le tue conversazioni recenti per individuare attività che emergono solo collegando conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e un’altra conversazione contiene la soluzione, oppure una data di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi collegati e una bozza o un piano pronto. Le aree Lavoro e Personale non vengono mai mescolate. Non viene creata un’attività se il collegamento è debole, la data è già passata o un’altra attività copre già l’argomento. Le conversazioni già collegate non vengono collegate una seconda volta. Se non trova nulla di chiaro in una settimana, mostra **Niente di nuovo**.

Legge ogni conversazione una volta e la ricontrolla solo quando arriva un nuovo messaggio, quindi in una settimana pone alla tua IA poche brevi domande. **Esegui ora** avvia subito il controllo. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri), anche tra servizi diversi: un messaggio su WhatsApp può cambiare il senso di un’email di mesi prima. Lavoro e Personale non vengono mai confrontati. La funzione non è ancora disponibile per tutti: compare in Modelli solo sulle Machine su cui è stata attivata.

Una funzionalità appena rilasciata potrebbe risolvere l’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza o una decisione che hai spiegato potrebbe basarsi su un presupposto non più valido.

Un’attività indica chiaramente cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» o «il tuo messaggio di marzo su WhatsApp», e include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. Promemoria, anniversari, newsletter e notizie senza cambiamenti non creano attività. Scegliere **Non serve** esclude quella conversazione precedente anche se arrivano altri aggiornamenti. La routine controlla un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare tutti i collegamenti. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta a settimana informazioni che potrebbero cambiare quello che fai: un contributo o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sui tuoi interessi per il riepilogo. È normale che non trovi nulla: in tal caso non crea un’attività.

Le aree Lavoro e Personale vengono controllate separatamente. Ogni scoperta diventa un’attività discreta nell’area corrispondente, con una breve spiegazione e link alle fonti. La routine non cerca mai due volte la stessa cosa nella stessa settimana e non ti mostra mai due volte la stessa pagina. Se scegli **Non serve** e spieghi il motivo, la ricerca si adatta. Due attività sullo stesso argomento la fermano. **Fallo** su una scoperta serve solo a leggere e preparare una bozza: iscrizioni e invii aspettano la tua autorizzazione.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del tuo riepilogo e l’anno corrente o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole modificate orientano la ricerca, ma la routine continua a usare il proprio codice e non possono cambiare i dati che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le parole del modello, usa il proprio codice senza consumare il tuo piano IA. Per esempio, Pulizia spam elenca prima con codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se modifichi le parole, la routine viene eseguita come qualsiasi altra routine, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Una versione modificata di Compleanni mostra il risultato e al massimo una bozza, invece di creare un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le parole del modello.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che le serve, per esempio i tuoi messaggi, le riunioni e il Graph, e pubblica il risultato nella pagina Routine. Ogni risultato mostra **Pronta**, **Niente di nuovo** con una spiegazione oppure **Non ha funzionato** con una spiegazione. Un’esecuzione che termina senza risultato viene considerata non riuscita, mai completata.

Le routine leggono soltanto: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono pagine trovate in ciò che leggono o in una ricerca, indirizzi di pagine semplici e siti noti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo che hai confermato nell’attività.

Quando il lavoro di una routine prevede un post o un messaggio, la routine esegue tutti i passaggi precedenti e mostra una bozza, per esempio **Pubblicheresti su X:**. Dopo una vera esecuzione, la bozza diventa un’attività da approvare. Una prova la mostra soltanto.

Il nome indica l’argomento e dove verrà usato. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività inizia nell’area dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda, quindi non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine: vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla alla routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. **Mostra altro** o un tocco sul risultato lo apre per intero.

Ogni esecuzione conosce il risultato precedente, quindi può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare una procedura per le letture che si ripetono sempre allo stesso modo, per esempio quali email o modifiche su GitHub controllare. Le esecuzioni successive le controllano prima con codice semplice. L’IA sceglie solo ciò che conta e lo scrive, usando meno token. La procedura legge soltanto. Se smette di funzionare, la routine riprende da sola la lettura e la corregge. La procedura compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta la più recente. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa quando l’utilizzo del tuo piano IA è basso, come per tutti i processi in background. **Esegui ora** avvia la routine subito, prima di quelle pianificate. Il risultato compare sulla scheda quando è pronto. Se una routine si blocca o non può avviarsi quel giorno, viene indicato che non ha funzionato e l’esecuzione successiva ci riprova.

## Modificare o interrompere una routine

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e cosa fa, senza modificare l’orario di esecuzione o i risultati ottenuti. **Cambia quando** imposta una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer, anche Esc o un clic all’esterno annullano le modifiche.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine non cambia finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Fermane una per aggiungerne un’altra.

Se tocchi **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**, nell’attività e nella chat, sotto la risposta. Ti mostra cosa cambierebbe nelle istruzioni della routine, che cambia solo se tocchi **Cambiala**. **Lasciala così** non cambia nulla. Se chiedi di correggere solo quella bozza, non viene proposta alcuna modifica alla routine.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Se hai più esperienza, puoi anche eseguire i tuoi comandi sulla tua Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i comandi solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella o, se il campo è vuoto, nella cartella home, per il numero di secondi impostato. Ciò che stampa viene passato alla routine. Se non scrivi istruzioni, il risultato è ciò che stampa il comando.

Dopo due esecuzioni non riuscite nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non sono accessibili oppure se manca una pagina di ricerca. In tal caso te lo comunica una volta e aspetta. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Una routine che hai messo in pausa resta in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e **Niente di nuovo** non mettono una routine in pausa. **Provalo** non conta tra le due esecuzioni non riuscite.

**Verifica** usa il risultato come input dopo l’esecuzione. Se il comando termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio del controllo. Se non riesce un comando di Recupera dati, il risultato è lo stesso.

Ogni comando deve stare su una riga e viene eseguito senza una shell: niente pipe o variabili. I passaggi di script sono tuoi e si impostano solo nella dashboard. Anche una prova e **Provalo** eseguono Recupera dati e lo indicano nel risultato, ma non inviano né salvano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in precedenza hai creato job pianificati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli compatibili, sotto **Suggerito**. Ognuno viene eseguito una volta, così puoi vedere un risultato reale.

La routine conserva le correzioni apportate al job ed esclude ciò che il job ha inviato o pubblicato. Se il job eseguiva uno script o leggeva dati raccolti da uno script, questi vengono aggiunti come Recupera dati. **Aggiungi** crea una routine, mentre **No, grazie** evita che il job venga proposto di nuovo. Se un job ti ricordava di fare qualcosa, viene invece proposto in Attività come promemoria ricorrente.

Prima di aggiungere un suggerimento, **Modifica** e **Cambia quando** nel menu ⋯ ti permettono di cambiarlo come qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Legge soltanto, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine ti chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base alle tue attività

La tua Machine nota anche le attività che svolgi regolarmente e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le email della scuola e delle attività extrascolastiche che mandi al partner: un riepilogo settimanale gli evita di riceverle tutte;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesta 4 volte di seguito» oppure «Hai inoltrato 6 email a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Può trattarsi del riepilogo di un team, di un breve resoconto prima di una chiamata settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: un riepilogo delle notizie basato solo sulle tue newsletter, mai un riepilogo generico. Se non trova nulla di adatto, non propone suggerimenti.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** evita che quel suggerimento venga riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, quindi Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
