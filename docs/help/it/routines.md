---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, a intervalli regolari, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: e1300bc2603b37e8
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non specifichi un orario, la routine parte alle 8:00. Fa fede l’orologio della tua Machine. Alla prima esecuzione viene assegnato un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di salvarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva perché segua la pianificazione, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Chiederne una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Parla](talk-live.md), basta chiedere: «possiamo ripeterlo ogni settimana?», «tienilo d’occhio», «fallo ogni primo lunedì fino al 15 giugno». La routine si attiva subito, senza una prova, e nella chat trovi il suo nome, la pianificazione e il prossimo orario, con **Apri** e **Cambia**.

Una routine che chiedi nella chat di un’attività si basa su quell’attività: ogni esecuzione legge il risultato dell’attività e a chi hai già scritto, così nessuno riceve due volte lo stesso messaggio. Nell’attività compare «Si ripete ogni mercoledì», anche dopo averla completata. Tocca la dicitura per aprire la routine.

Se un’esecuzione deve preparare dei messaggi, te ne propone fino a tre in un’unica attività, pronti da leggere e **Invia**. Non parte nulla da solo. Se il risultato non contiene messaggi, ricevi una notifica. Se non trova nulla di nuovo, non ti avvisa.

Puoi chiedere informazioni sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «spostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è stato pianificato, è così: prima di mostrarti la risposta, The Machine la verifica con le tue routine.

## Quando succede qualcosa

Una routine può anche partire quando arriva un messaggio. Inizia con «ogni volta che», poi descrivi cosa succede, aggiungi una virgola e spiega cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono già segnalazioni e prepara un messaggio di follow-up». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera i 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero attivata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fin dove è arrivata. Se i messaggi iniziano più avanti, per esempio perché hai appena collegato una casella, indica da dove partono. Con **Verifica con la cronologia** sulla scheda puoi ripetere il controllo. Sulla scheda trovi **Quando** e la descrizione dell’evento, al posto della pianificazione.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato. Il risultato mostra cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** in Learning > Skills. Sulla scheda viene indicata la skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Per monitorare solo alcuni mittenti, indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com»). Per limitarla a un ambito, specifica un’azienda, Work o Personal.

Controlla solo i messaggi arrivati dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui dati caricati al primo collegamento di un account, sui tuoi messaggi o su ciò che ha creato The Machine, come una bozza di una routine.

Ogni esecuzione rimane nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze aspettano in un’attività, come per qualsiasi routine.

Prima vengono applicati i controlli semplici: tipo di messaggio, mittente e ambito. Solo se le tue istruzioni richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, per contenere i costi.

I messaggi in una conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto di Slack conta come una conversazione; un canale viene suddiviso in thread. Una nuova risposta di un cliente in una conversazione Intercom conta come un nuovo messaggio e viene letta dal piccolo modello.

Se un’esecuzione è ancora in attesa, vengono aggiunti i nuovi messaggi della stessa conversazione. Se arrivano messaggi in più conversazioni contemporaneamente, ciascuna avvia la propria esecuzione, una dopo l’altra.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando esaurisce le esecuzioni giornaliere, la scheda indica In pausa per oggi e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Anche con Nessun limite restano validi il limite giornaliero di messaggi che il piccolo modello può controllare e il tuo budget di utilizzo. Vale anche il budget di utilizzo giornaliero della singola routine: quando si esaurisce, la routine viene messa in pausa fino al giorno successivo.

**Cambia quando** permette di passare da una pianificazione a istruzioni del tipo «ogni volta che…» e viceversa. **Metti in pausa** interrompe i controlli. Con **Riprendi**, la routine riparte dai messaggi che arriveranno da quel momento.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine. Con **Modifica** puoi cambiarle o modificare il nome.

Su una nuova Machine, alcune routine potrebbero essere già attive: Compleanni, Abbonamenti e prove e Scoperte. Ognuna si attiva da sola quando ci sono dati utili: un compleanno conosciuto, addebiti nelle email più vecchie o qualcosa da cercare e un’IA in grado di navigare sul web.

Sulla scheda compare **The Machine l’ha attivata per te** e la prima attività include **Disattiva**. Una routine che hai già avuto, messo in pausa o interrotto non si riattiva mai da sola.

Se hai collegato GitHub o Stripe, l’elenco inizia con un esempio di routine che si attiva quando succede qualcosa:

- «Ogni volta che un controllo non riesce su main in GitHub, dimmi cosa si è rotto e perché»
- «Ogni volta che un pagamento Stripe non va a buon fine, prepara un’email cordiale per il cliente»

Con **Aggiungi** viene prima mostrata la verifica con la cronologia. Tocca **Aggiungi** anche lì per salvare la routine. Le informazioni che ti fornisce sono sulla scheda e in una notifica. Le bozze aspettano in un’attività. L’esempio scompare quando una tua routine viene eseguita su quel servizio.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente almeno 5 email nello spam. **Attiva** la aggiunge proprio come **Aggiungi** in questa schermata. Con **No, grazie** non viene più proposta. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. La disiscrizione usa il link per annullarla con un clic, se disponibile, oppure invia un’email di disiscrizione dal tuo indirizzo se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della lista usando il proprio browser. Se serve accedere, risolvere un captcha o fare una scelta, dovrai farlo tu. La riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare che una lista generi attività, senza smettere di ricevere le sue email? Nella chat di una delle newsletter, scrivi «Questa lista non deve mai creare attività».

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email arrivate tramite un indirizzo di gruppo, come Google Group, sono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non ha un sistema di disiscrizione, sulla riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email di mittenti sconosciuti che sembrano spam. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta le email nello spam in Posta indesiderata, mentre Gmail le contrassegna come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Se l’attività è ancora aperta, le nuove email di spam vengono aggiunte alla stessa.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In quel caso, **Spam** apre un link per contrassegnare l’email in Gmail e The Machine ricorda che il mittente è spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un «Re:» conta come conversazione solo in un thread a cui hai già scritto. Le email arrivate tramite un indirizzo di gruppo, come Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Se scegli **Non è spam** per un mittente, non ti verrà chiesto di nuovo in quella casella. Se un mittente che hai contrassegnato come spam, nell’attività o nella posta, riesce a scriverti di nuovo, apparirà nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Ti basta confermare con un tocco.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email arrivate tramite un gruppo o una mailing list vengono controllate ogni volta da zero. Anche le email che sposti manualmente nello spam aiutano a riconoscere quelle simili.

Non cambia nulla finché non confermi nell’attività o dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre le immagini vengono caricate. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo per i mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** raccoglie in un’unica attività, una volta al giorno, le poche newsletter che vale la pena leggere. Per ciascuna spiega in una riga perché è utile. Tocca una newsletter per leggere l’email oppure usa **Apri nella tua posta**. Include solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, né messaggi che hai già letto. Se non trova nulla di interessante, non crea un’attività.

Impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** su ogni elemento. Nella scheda della routine trovi gli argomenti selezionati, sotto **Più su** e **Meno su**. Puoi rimuovere un argomento con × o aggiungerne uno. Gli argomenti tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Per ogni nuova newsletter legge solo il mittente, l’oggetto e l’inizio del messaggio, poi pone all’IA una breve domanda al giorno, entro un limite, per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le istruzioni, la routine si comporta come qualsiasi altra e segue le tue indicazioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi: persone a cui scrivi personalmente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel canale che usi di solito, come la chat WhatsApp o il thread email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata un’attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi compleanno di Google e il calendario Compleanni, letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine autogestita e da un campo data chiamato Birthday su una persona nel Graph. Se non trova compleanni, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: quando Compleanni è attivo, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine la apre nel proprio browser, scorre la pagina finché non vengono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Indica quanti ne ha trovati e quali corrispondono a persone nel tuo Graph, in base a nome e cognome. Se più persone hanno lo stesso nome, vengono saltate e indicate nell’elenco.

Solo **Salva** li aggiunge alla pagina di ogni persona: il compleanno e, se non ha ancora una foto, l’immagine del profilo Facebook. Un compleanno o una foto già impostati restano invariati. Una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, usa **Importa di nuovo** nell’attività. Nel browser devi aver effettuato l’accesso a Facebook. Se non hai effettuato l’accesso, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Le persone che non sono nel tuo Graph vengono conteggiate e vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte insieme, anche dopo aver toccato Salva: ciascuna con nome e compleanno, senza condividerle mai con un Fleet di lavoro. Vengono saltate le persone che hanno già un nome nel tuo Graph o che avevi eliminato definitivamente. I promemoria dei compleanni arrivano solo per le persone a cui scrivi.

Con **Annulla** nell’attività vengono rimosse esattamente le persone importate, anche dopo aver usato **Importa di nuovo**.

**Abbonamenti e prove** controlla una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la data del prossimo addebito e un avviso se termina una prova o aumenta il prezzo. Elenca solo gli abbonamenti di cui è certa. Se non trova nulla, non crea un’attività.

Per ciascuno, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo per un abbonamento che tieni, a meno che il prezzo non cambi. **Disdici** apre la pagina per annullarlo o prepara un messaggio per chiedere la disdetta, che parte solo quando lo invii tu. Tra un controllo e l’altro, verifica ogni giorno e crea un’attività se una prova o un rinnovo avverrà entro 7 giorni.

Per completare l’operazione sul sito, per esempio per passare a un piano gratuito, chiedi nella chat dell’attività. La richiesta vale come autorizzazione: The Machine procede nel proprio browser. Per qualsiasi operazione che non hai chiesto, aspetta la tua conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di scrivere a una persona cara, solo se c’è un motivo concreto. Nella scheda, scegli chi includere da un breve elenco di persone con cui hai scambiato messaggi per mesi, in entrambe le direzioni. Oppure tocca **Qualcun altro** per cercare nel Graph per nome o indirizzo. Premi Invio per aggiungere il primo risultato e Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Rimuovi una persona con ×.

Ricevi un promemoria solo quando non vi sentite da molto più del solito e c’è qualcosa di preciso da dire: una novità che ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. Viene creata un’unica attività con il motivo e un breve messaggio preparato nel canale che usi di solito, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Invia al massimo due promemoria a settimana e uno al mese per persona, mai a qualcuno con cui hai parlato di recente. Con **Non serve**, il promemoria per quella persona aspetta più a lungo, e ogni volta ancora un po’ di più.

Non invia mai notifiche e resta nell’ambito personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai sul lavoro (ciò che è arrivato agli account di lavoro, o una promessa o un fatto relativo al lavoro) e, se possibile, prepara il messaggio in una conversazione fuori dal lavoro.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Imposta la ricerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, niente “da riparare”». Ogni ricerca crea una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore, la routine apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole escluse con semplici istruzioni di codice.

Ogni nuovo annuncio che supera i filtri viene aperto e l’IA valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Quelli interessanti vengono raccolti in un’unica attività, ciascuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni durano poco. Quando segni l’attività come completata, la prossima occasione ne crea una nuova. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è pensata per essere prudente e contenere i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le ricerche. Per ogni controllo, l’IA riceve una domanda breve e una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra una verifica anti-robot o interrompe la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera la verifica tu. La prossima esecuzione riproverà a leggere la pagina. The Machine non accede mai al tuo posto né risolve le verifiche, e non contatta i venditori, non fa offerte e non acquista.

Con **Modifica ricerca** sulla scheda della routine puoi inserire un nuovo indirizzo o cambiare i filtri. **Cambia quando** permette di scegliere un’altra pianificazione, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli acquisti che ripeti, come caffè, cibo per animali o vitamine. Quando pensa che sia ora di riordinare, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, quando The Machine riesce a verificare che corrispondano. Altrimenti, apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai al posto tuo.

Servono almeno tre ordini dello stesso prodotto a intervalli regolari. Un acquisto isolato o un intervallo insolito non genera un’attività. Per ora la routine legge le email dei negozi che usano Shopify. Per ogni esecuzione, l’IA legge le nuove email d’ordine di quei negozi con una sola domanda breve. Queste attività non inviano notifiche e un nuovo ordine dello stesso prodotto chiude l’attività aperta.

**Unire i puntini** confronta ogni settimana i thread recenti per individuare attività che emergono solo mettendoli insieme. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data importante per la famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Lavoro e personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività già copre l’argomento, non viene creata un’attività. I thread già collegati una volta non vengono collegati di nuovo. Se in una settimana non trova nulla di significativo, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi in una settimana pone all’IA solo alcune brevi domande. **Esegui ora** avvia subito il controllo. Con **Provalo** in **Modifica** puoi vedere cosa verrebbe creato, senza generare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri servizi), anche tra servizi diversi: un messaggio WhatsApp può modificare ciò che diceva un’email di mesi prima. Lavoro e personale non vengono mai confrontati. Non è ancora disponibile per tutti: compare in Modelli solo sulle Machine su cui è stata attivata.

Una funzionalità che hai lanciato potrebbe risolvere un dubbio di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un presupposto non più valido.

Un’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Acme dice ora che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo», mostrando entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. I messaggi di routine, gli anniversari, le newsletter e le notizie senza cambiamenti non generano attività. Con **Non serve** escludi il thread precedente, anche se arriva un altro aggiornamento. La routine controlla solo un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare tutte le corrispondenze. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta a settimana elementi che potrebbero cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti alla tua attività, una norma che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sui tuoi interessi nel riepilogo. Spesso non trova nulla e, in quel caso, non crea un’attività.

Gli ambiti di lavoro e personale vengono controllati separatamente. Ogni scoperta crea un’attività discreta nell’ambito corrispondente, con una breve spiegazione e link alle fonti. Non cerca mai due volte la stessa cosa in una settimana e non ti mostra mai due volte la stessa pagina. Con **Non serve** e un motivo puoi indirizzare la ricerca. Se ne hai già ricevute due sullo stesso argomento, non ne vengono mostrate altre. **Fallo** su una scoperta serve solo a leggere e preparare una bozza. Per iscriversi o inviare qualcosa, la routine aspetta la tua autorizzazione.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del riepilogo e l’anno corrente o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le istruzioni aggiornate orientano la ricerca, ma la routine continua a usare il proprio codice e non modificano mai i dati che una ricerca può inviare.

Le ricerche vengono effettuate tramite il servizio di ricerca web già configurato sulla tua Machine: il tuo account ChatGPT o Claude, oppure un provider di ricerca configurato in OpenClaw, se disponibile. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA, e si interrompe quando lo raggiunge.

L’IA inclusa e una chiave API non permettono di effettuare questa ricerca. In quel caso non viene cercato nulla e non viene usata l’IA. Il risultato spiega come attivare la funzione.

Finché la routine di un modello mantiene le istruzioni originali, usa il proprio codice senza il tuo piano IA (Pulizia spam elenca prima in codice le nuove email di mittenti sconosciuti e pone all’IA una breve domanda solo se ne trova; Restare in contatto chiede informazioni solo su una o due persone selezionate). Se cambi il nome, le istruzioni restano invariate. Se modifichi le istruzioni, la routine si comporta come qualsiasi altra e segue le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, il risultato include al massimo una bozza e non crea un’attività per ogni persona. Con **Torna al modello** in **Modifica** puoi ripristinare le istruzioni originali.

## Cosa fa una routine

All’orario impostato, la tua Machine legge ciò che serve, per esempio messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con una spiegazione oppure **Non ha funzionato** con una spiegazione. Un’esecuzione che termina senza risultati conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e i siti aperti nel browser, come X. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o nei risultati di ricerca, gli indirizzi di pagine normali e i siti conosciuti. Non aprono mai un indirizzo inventato per trasmettere ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo la tua conferma nell’attività.

Quando una routine deve concludersi con un post o un messaggio, esegue tutti i passaggi precedenti e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Una prova la mostra soltanto.

Il nome indica l’argomento e la destinazione della routine. Con **Dalla tua routine** puoi aprirla. Il pulsante descrive il passaggio da eseguire, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se The Machine non può farlo per te, il pulsante apre la pagina da cui puoi procedere.

L’attività viene creata nell’ambito dell’account da cui partirà l’azione, per esempio Lavoro per l’account X della tua azienda, così non dovrai mai spostarla.

Un’esecuzione può seguire le [skill](skills.md) attive, selezionate in base a ciò che fa la routine: legge per intero solo quelle pertinenti. Nel risultato sono indicate sotto **Usate:**. Una skill non invia messaggi e non modifica nulla per conto di una routine.

Le routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Con **Mostra altro** o toccando il risultato puoi aprirlo.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine potrebbe creare una ricetta per automatizzare i passaggi di lettura che si ripetono, come quali email o modifiche di GitHub controllare. Le esecuzioni successive li leggono prima con semplici istruzioni di codice. L’IA seleziona solo ciò che conta e lo elabora, usando meno token. Una ricetta si limita a leggere. Se smette di funzionare, la routine legge da sola e la corregge. La ricetta è disponibile in **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, quella più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

La routine parte circa un minuto dopo l’orario previsto. Se due routine sono pianificate per lo stesso momento, partono una dopo l’altra. Come tutti i processi in background, aspettano quando il credito del tuo piano IA è basso.

Su un computer piccolo con OpenClaw, una routine può aspettare che termini il controllo dei tuoi messaggi, fino a mezz’ora.

**Esegui ora** avvia subito la routine, prima delle esecuzioni pianificate. Quando il risultato è pronto, compare sulla scheda. Se un’esecuzione si blocca o non può partire quel giorno, viene segnalata come non riuscita e la prossima esecuzione ci riprova.

Se un’esecuzione viene interrotta, per esempio da un riavvio, da una connessione persa o da un servizio di IA troppo occupato, la tua Machine riprova lo stesso giorno: dopo 1, 10, 30 e 120 minuti e, se il piano IA ha raggiunto il limite, appena si libera spazio. La scheda indica quando riproverà. Conta comunque come l’unica esecuzione del giorno, quindi non riceverai mai due risultati. Non vuoi aspettare? Tocca **Esegui ora**.

Se continua a non funzionare o il giorno è finito, la scheda ne indica il motivo. Con **Esegui ora** puoi riprovare. Per una routine che si attiva quando succede qualcosa, scegli **Esegui di nuovo**.

## Modificare o interrompere una routine

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, senza modificare la pianificazione o i risultati ottenuti. **Cambia quando** permette di impostare una nuova pianificazione con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Su computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta la routine con le nuove istruzioni e ne mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se scegli **Chiedi modifiche** nell’attività di una routine, o scrivi nella chat, e la richiesta riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Ti mostra come cambieranno le istruzioni della routine, che verranno aggiornate solo quando tocchi **Cambiala**. Con **Lasciala così** non cambia nulla. Se la modifica riguarda solo quella bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare la routine e la tua Machine si occupa del resto.

Per chi ha più esperienza, una routine può anche eseguire i propri comandi sulla tua Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella (o nella cartella home se non ne specifichi una) e per non più dei secondi indicati. L’output viene passato all’esecuzione. Se non ci sono altre istruzioni, l’output è il risultato.

Dopo due esecuzioni fallite allo stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella o se non è accessibile, oppure se manca una pagina di ricerca. Se trova un problema, te lo segnala una volta e aspetta. Apri la routine per correggerlo. Le esecuzioni automatiche ripartono quando la configurazione funziona di nuovo. Una routine che hai messo in pausa resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non sospendono una routine. **Provalo** non conta tra i due tentativi non riusciti.

**Verifica** riceve il risultato dell’esecuzione come input. Se restituisce un errore, il risultato indica **Non ha funzionato** e mostra il messaggio del controllo. Anche un comando Recupera dati non riuscito mostra lo stesso messaggio.

Ogni comando deve essere scritto su una sola riga ed eseguito senza shell: niente pipe o variabili. I passaggi di script sono definiti da te e si impostano solo dal dashboard. Una prova e **Provalo** eseguono anche Recupera dati e te lo segnalano, ma non inviano né salvano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dalle tue attività OpenClaw

Se in passato hai creato attività pianificate in OpenClaw, la tua Machine le legge, senza modificarle, e propone come routine quelle pertinenti sotto **Suggerito**. Ognuna è stata eseguita una volta, quindi puoi vedere un risultato reale.

Mantiene le modifiche che hai apportato all’attività ed esclude ciò che ha inviato o pubblicato. Se un’attività eseguiva uno script, o leggeva i dati raccolti da uno script, lo script viene mantenuto in Recupera dati. **Aggiungi** la trasforma in una routine. Con **No, grazie** non ti verrà più proposta quell’attività. Un’attività che ti ricordava di fare qualcosa viene invece proposta come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi modificarlo come faresti con qualsiasi routine usando **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce il precedente.

Se in passato una chat di un’attività ha creato un’attività di questo tipo, viene proposta anche sotto **Suggerito**, con un link all’attività. Con **Aggiungi** la vecchia attività viene disattivata con lo stesso tocco, così non viene eseguita due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. Con **Tienilo** restano attivi entrambi.

## Dalle tue abitudini

La tua Machine individua anche le attività che svolgi a intervalli regolari e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, per esempio email della scuola e del club al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesta 4 volte di seguito» o «6 email inoltrate a Sam in 3 settimane». È stato eseguito una volta, quindi puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo del team, di un breve aggiornamento prima di una chiamata settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un controllo dei tuoi numeri o di un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività personali e chiaramente utili: un riepilogo delle notizie può basarsi solo sulle newsletter che ricevi, mai essere generico. Se non trova nulla di adatto, non propone suggerimenti.

La ricerca avviene al massimo una volta al giorno e viene aggiunto al massimo un nuovo suggerimento a settimana, senza notifiche. Con **No, grazie** quel suggerimento non viene più mostrato. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così gli ambiti di lavoro e personale non vengono mescolati. Tutto resta sulla tua Machine. Se completi regolarmente un’attività, viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) te la ripropone. Se lo fa la tua Machine, serve una routine, anche quando vuoi comunque approvare la bozza. Se lo chiedi in chat, viene scelta l’opzione giusta. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
