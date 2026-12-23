---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: aa968314cfad718c
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, fammi un riepilogo delle trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi seleziona **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00, in base all’ora impostata sulla tua Machine. Alla prima esecuzione le viene assegnato un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di conservarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono già segnalazioni e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera i 1.000, aggiungila al mio foglio».

La prova si chiama **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che avrebbero attivato la routine, senza eseguirla. Se la posta in arrivo è molto attiva, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fino a che punto è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai collegato da poco una casella, indica da quando. Seleziona **Verifica con la cronologia** sulla scheda per ripetere la prova. La scheda mostra **Quando** e cosa succede, invece della frequenza.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato e il risultato mostra cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** nella skill, in Apprendimento > Skill. La scheda della routine mostra il nome della skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio («su Slack», «via email») o le riunioni («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quei mittenti. Indica un’azienda, il lavoro o la sfera personale per limitare la ricerca a quell’area.

La routine controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi che arrivano al primo collegamento di un account, sui tuoi messaggi o su contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno attivata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze restano in un’attività, come quelle di qualsiasi altra routine.

Prima vengono effettuati controlli semplici: il tipo di messaggio, chi l’ha inviato e la sua area. Solo se le tue istruzioni richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una stessa conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione, mentre un canale viene suddiviso in base ai thread. Una nuova risposta di un cliente in una conversazione su Intercom conta come un nuovo messaggio, che viene letto dal piccolo modello. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro limite. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando il limite giornaliero è raggiunto, la scheda mostra «In pausa per oggi» e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Anche con Nessun limite, valgono il limite giornaliero dei messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Vale anche il budget giornaliero di ogni routine: quando si esaurisce, la routine viene messa in pausa fino al giorno dopo.

**Cambia quando** permette di passare da una frequenza a istruzioni del tipo «ogni volta che…», e viceversa. **Metti in pausa** interrompe i controlli; dopo aver selezionato **Riprendi**, la routine riparte dai nuovi messaggi in arrivo.

## Modelli

In fondo alla sezione Routine, **Modelli** ti permette di attivare una routine già pronta con **Aggiungi**. Viene eseguita subito una volta, poi ogni mattina alle 7:30. Pulizia spam viene eseguita ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese. La scheda mostra le istruzioni della routine, come per tutte le altre. Con **Modifica** puoi cambiare le istruzioni o il nome.

Se in una settimana ricevi molte newsletter e Pulizia newsletter è disattivata, 25 o più da almeno 5 mittenti, sopra le tue attività appare un messaggio che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo se in una settimana hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come farebbe **Aggiungi** qui. Con **No, grazie** non verrà più proposta. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e sfera personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, la routine usa il link per la disiscrizione con un clic, se disponibile, oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se serve accedere, superare un CAPTCHA o fare delle scelte, dovrai pensarci tu: la riga spiega il motivo e offre **Apri la pagina di disiscrizione**.

Se vuoi solo evitare che una mailing list generi attività, ma continuare a riceverne i messaggi, scrivi «Da questa lista non serve creare attività» nella chat di uno dei suoi messaggi.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email inviate tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre una procedura di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta i messaggi nella cartella Posta indesiderata, mentre Gmail li segna come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. I nuovi messaggi di spam si aggiungono alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, la routine non può spostare i messaggi nello spam. In questo caso, **Spam** mostra un link per segnalarli su Gmail e The Machine ricorda che il mittente è spam. Se non hai collegato un account email, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» indica una conversazione solo se hai partecipato al thread. Le email inviate tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà più chiesto cosa fare con un mittente per cui hai selezionato **Non è spam** in quella casella di posta. Se un mittente che hai segnalato come spam, nell’attività o nella tua casella, riesce a inviare di nuovo un messaggio a quella casella, lo ritrovi nell’attività successiva con l’etichetta **Già segnato come spam** e **Spam** già selezionato. Ti basta confermare con un tocco.

**Spam** sposta solo quell’email, non il resto della conversazione. I messaggi di un gruppo o di una mailing list vengono esaminati da capo ogni volta. I messaggi che hai spostato manualmente nello spam aiutano anche la routine a individuare email simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Chat](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre le immagini vengono caricate. Nelle attività di Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che hai aperto il messaggio.

Non ti verrà chiesto di nuovo cosa fare con i mittenti su cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare con tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completato**.

**Riepilogo giornaliero** seleziona le poche newsletter che meritano la tua attenzione e le raccoglie ogni giorno in un’unica attività. Per ciascuna indica in una riga perché potrebbe interessarti. Tocca una newsletter per leggere l’email o seleziona **Apri nella tua posta**. La routine considera solo le newsletter, mai le email di persone, le ricevute o i mittenti da cui ti sei disiscritto. Esclude anche ciò che hai già letto. Se non trova nulla di interessante, non crea un’attività.

La routine impara cosa ti interessa da ciò che apri, metti in evidenza o archivi senza leggere, e da **Altri così** e **Meno così** su ogni elemento selezionato. Gli argomenti usati per la selezione compaiono nella scheda della routine, sotto **Più su** e **Meno su**. Puoi rimuoverne uno con × o aggiungerne di tuoi. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone una breve domanda sulla newsletter alla tua IA, con un limite giornaliero, per contenere i costi. Con **Cambia quando** puoi impostare l’orario. Se modifichi le istruzioni, la routine viene eseguita come una qualsiasi altra, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi e con cui comunichi direttamente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel canale che usi di solito, per esempio nella chat di WhatsApp o nella conversazione email, nella sua lingua. Il messaggio parte solo quando lo invii. Se non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono recuperati dai tuoi calendari: gli eventi compleanno di Google e il calendario Compleanni, letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook. Vengono recuperati anche dai tuoi contatti Google su una Machine ospitata autonomamente e dal campo data Compleanno di una persona nel Graph. Se non è ancora stato trovato alcun compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerla.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ciascun amico. Indica quanti compleanni ha trovato e quali persone corrispondono a nomi nel tuo Graph, in base a nome e cognome. I nomi associati a più di una persona vengono ignorati ed elencati.

I compleanni vengono salvati solo quando selezioni **Salva**, nella pagina di ciascuna persona. Vengono salvati anche l’immagine del profilo Facebook, se la persona non ne ha già una. Se hai già impostato un compleanno o una foto, il dato resta invariato e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non legge più la pagina da sola. Per farlo di nuovo, seleziona **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. Se non l’hai fatto, tocca **Accedi a Facebook** nell’attività e accedi lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al posto tuo.

Le persone che non sono presenti nel tuo Graph vengono conteggiate e vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte in una volta, anche dopo aver selezionato Salva. Per ciascuna vengono aggiunti il nome e il compleanno, senza condividerli con una Fleet di lavoro. I nomi già presenti nel Graph o appartenuti a persone che hai eliminato definitivamente vengono ignorati. I promemoria dei compleanni vengono comunque creati solo per le persone con cui comunichi.

Con **Annulla** nell’attività puoi rimuovere esattamente le persone aggiunte, anche dopo aver selezionato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività. Per ciascuno indica il costo, la prossima data di addebito e un avviso se sta per terminare una prova o aumentare il prezzo. Elenca solo gli abbonamenti di cui è sicura. Se non ne trova, non crea un’attività.

Per ciascun abbonamento, scegli **Tieni** o **Disdici**. Gli abbonamenti che tieni non vengono più segnalati, a meno che il prezzo non cambi. Con **Disdici** viene mostrata la pagina per disdire o preparata una bozza con la richiesta di disdetta, che parte solo quando la invii. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività quando una prova o un rinnovo verrà addebitato entro 7 giorni.

Per completare la disdetta sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine esegue l’operazione nel proprio browser e qualsiasi passaggio che vada oltre la tua richiesta attende la tua conferma. Consulta [Fallo](do-it.md).

**Restare in contatto** ti invita ogni tanto a scrivere a una persona cara, solo quando c’è un motivo concreto. Nella scheda puoi scegliere chi includere da un breve elenco di persone con cui comunichi direttamente da mesi, in entrambe le direzioni. Oppure tocca **Qualcun altro** per cercare nel Graph chiunque altro, per nome o indirizzo. Premi Invio per aggiungere il primo risultato; Esc per chiudere. I contatti di lavoro e i colleghi non vengono mostrati. Per rimuovere una persona, tocca ×.

L’invito arriva solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico di cui parlare: una notizia che ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti della persona. L’attività indica il motivo e include un breve messaggio nella lingua della persona, preparato nel canale che usi di solito. Il messaggio parte solo quando lo invii. Se non c’è nulla da dire, non viene creata alcuna attività.

La routine invia al massimo due inviti a settimana, uno per persona al mese, e non ne invia a chi senti da poco. Se selezioni **Non serve** su un invito, la routine aspetta più a lungo prima di proporti di nuovo quella persona. Ogni volta aspetta più a lungo.

La routine non invia mai notifiche e resta nella sfera personale: non viene mai condivisa con una Fleet di lavoro, non usa mai informazioni di lavoro, cioè contenuti arrivati ai tuoi account di lavoro o promesse e fatti sul lavoro, e prepara i messaggi in una conversazione non lavorativa, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Imposta la ricerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver selezionato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, senza “per ricambi”». Ogni ricerca ha una routine separata, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore, The Machine apre la ricerca nel proprio browser e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole escluse con del semplice codice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA ne valuta le condizioni in base alla foto e alla descrizione e valuta il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, con foto, titolo, prezzo e una breve valutazione per ciascuno. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi annunci si aggiungono in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni durano poco. Segna l’attività come completata e il prossimo annuncio creerà una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è pensata per essere discreta e contenere i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione, con una pausa tra uno e l’altro, e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA e include una foto. Alla prima esecuzione controlla gli annunci più recenti e considera già visti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo anti-robot o interrompe la lettura, un’attività te lo segnala e offre **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera il controllo da lì; la lettura riprenderà alla prossima esecuzione. The Machine non accede mai al posto tuo, non supera i controlli e non contatta, fa offerte o acquista per te.

Con **Modifica ricerca** nella scheda della routine puoi inserire un nuovo indirizzo o modificare i filtri. Con **Cambia quando** puoi scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge nella tua posta le conferme degli ordini online e individua i prodotti che acquisti regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che sia il momento di riacquistarli, crea un’attività con il prodotto, il negozio, l’ultimo prezzo pagato e la data dell’ultimo acquisto.

Con **Completa l’acquisto in negozio** puoi aprire [il checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla per te.

Per creare un’attività, servono almeno tre ordini dello stesso prodotto, acquistato con regolarità. Un acquisto isolato o un intervallo insolito non genera un’attività. Per ora la routine legge i negozi che usano Shopify. La tua IA legge solo le nuove email d’ordine provenienti da questi negozi, con una breve domanda per esecuzione. Queste attività non inviano mai notifiche. Quando ordini di nuovo il prodotto, l’attività aperta viene chiusa.

**Unire i puntini** confronta i tuoi thread recenti una volta a settimana per individuare attività che emergono solo mettendo insieme conversazioni diverse. Per esempio, tre clienti segnalano lo stesso bug e in un altro thread c’è la soluzione, oppure una data di famiglia è in conflitto con una prenotazione.

Crea al massimo quattro attività a settimana. Ciascuna cita i messaggi collegati e include una bozza o un piano pronto. Le aree di lavoro e personali non vengono mai mescolate. Se il collegamento è debole, la data è già passata o un’attività già esistente copre l’argomento, non viene creata una nuova attività. I thread già collegati non vengono collegati di nuovo. Se in una settimana non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo ricontrolla solo quando arriva un nuovo messaggio, quindi in una settimana pone alla tua IA solo alcune brevi domande. **Esegui ora** avvia subito il controllo. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli precedenti, nelle email e nelle chat, tra cui Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri servizi. Li confronta anche tra loro: un messaggio su WhatsApp può cambiare il senso di un’email di mesi fa. Le aree di lavoro e personali non vengono mai confrontate. La funzione non è ancora disponibile per tutti: compare in Modelli solo sulle Machine su cui è stata attivata.

Una funzione che hai lanciato potrebbe risolvere un’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che avevi spiegato potrebbe basarsi su un’ipotesi non più valida.

Un’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Acme ora dice che l’esportazione è disponibile; nella loro email di marzo risultava ancora mancante» oppure «il tuo messaggio WhatsApp di marzo». Include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. I saluti, gli anniversari, le newsletter e le notizie senza cambiamenti non generano attività. Se selezioni **Non serve**, il thread precedente viene escluso anche se arriva un altro aggiornamento. La routine controlla un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare un collegamento. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web, una volta a settimana, informazioni che potrebbero cambiare il tuo modo di agire: un bando o una scadenza adatti al tuo lavoro, una norma che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Tiene conto dei tuoi progetti, delle attività lasciate aperte per giorni, di ciò che ha imparato su di te e degli argomenti dei tuoi riepiloghi. Spesso non trova nulla e in quel caso non crea un’attività.

Le aree di lavoro e personali vengono esaminate separatamente. Ogni scoperta diventa un’attività discreta nell’area corrispondente, con una breve spiegazione e link alle fonti. La routine non cerca due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Se selezioni **Non serve** e indichi un motivo, la ricerca si adatta. Due scoperte sullo stesso argomento la fermano. **Fallo** su una scoperta serve solo a leggere e preparare una bozza: per iscriversi o inviare qualcosa serve la tua conferma.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti dei tuoi riepiloghi e l’anno corrente o quello successivo, per esempio «contributo per l’innovazione per piccole imprese software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole modificate influenzano cosa viene cercato, ma la routine continua a usare il proprio codice e non cambiano mai ciò che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca web già disponibile sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello usa le istruzioni del modello, viene eseguita con il proprio codice, senza usare il tuo piano IA. Per esempio, Pulizia spam elenca con il codice i nuovi messaggi di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il nome, le istruzioni restano quelle. Se modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, la routine mostra il risultato e al massimo una bozza, senza creare un’attività per ogni persona. In **Modifica**, seleziona **Torna al modello** per ripristinare le istruzioni originali.

## Cosa fa una routine

All’orario impostato, la tua Machine legge ciò che le serve, per esempio messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo**, con una spiegazione, oppure **Non ha funzionato**, con una spiegazione. Un’esecuzione che termina senza risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano, rispondono, pubblicano o modificano nulla. Aprono le pagine trovate nei contenuti letti o in una ricerca, indirizzi di pagine semplici e siti noti, mai un indirizzo creato apposta per trasmettere ciò che hanno letto. Solo un modello può modificare le email e solo dopo la tua conferma nell’attività.

Se il lavoro della routine prevede di pubblicare un post o inviare un messaggio, la routine esegue tutti i passaggi precedenti e mostra una bozza, per esempio **Da pubblicare su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Una prova mostra solo la bozza.

Il nome indica l’argomento e il posto in cui pubblicare. Seleziona **Dalla tua routine** sotto il nome per aprire la routine. Il pulsante indica il passaggio da fare, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se The Machine non può farlo per te, il pulsante apre la pagina in cui puoi pubblicarlo.

L’attività inizia nell’area dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda, quindi non ti chiederà di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine. Le istruzioni complete vengono lette solo per le skill pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine sono elencate sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono compressi in un’anteprima breve. Seleziona **Mostra altro** o tocca l’anteprima per aprirli.

Ogni esecuzione conosce il risultato precedente, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scrivere da sola una procedura per le letture che si ripetono sempre allo stesso modo, per esempio quali email o modifiche a GitHub controllare. Le esecuzioni successive usano prima la procedura, scritta con codice semplice. L’IA seleziona solo ciò che conta e lo scrive, usando meno token. La procedura si limita a leggere. Se smette di funzionare, la routine legge da sola e la corregge. La procedura compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta la più recente. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e aspettano se il tuo piano IA ha poco utilizzo disponibile, come tutti i processi in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni programmate. Il risultato appare sulla scheda quando è pronto. Se una routine si blocca o non riesce ad avviarsi quel giorno, viene indicata come non riuscita e tenterà di nuovo alla prossima esecuzione.

## Modifica o interrompi una routine

Queste opzioni sono nel menu ⋯ della routine. **Modifica** ti permette di cambiare il nome e le istruzioni. La frequenza e i risultati ottenuti finora non cambiano. **Cambia quando** permette di impostare un’altra frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Su un computer puoi anche premere Esc o fare clic fuori dal menu per annullare.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra lì il risultato. La routine resta invariata finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non selezioni **Riprendi** sulla scheda. Le routine in pausa compaiono sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Per aggiungerne un’altra, fermane una.

Se selezioni **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e la nota riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Vengono mostrate le modifiche alle istruzioni e la routine cambia solo quando selezioni **Cambiala**. **Lasciala così** mantiene tutto com’è. Se la modifica riguarda solo quella bozza, non viene proposta alcuna opzione.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Se hai più esperienza, puoi anche far eseguire alla routine i tuoi comandi sulla tua Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella o, se non ne indichi una, nella cartella iniziale. Il comando viene eseguito per un massimo di alcuni secondi. Ciò che stampa viene passato all’esecuzione. Se non hai scritto istruzioni, il risultato è ciò che stampa il comando.

Dopo due esecuzioni fallite nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non sono accessibili oppure se manca una pagina di ricerca. Se trova uno di questi problemi, te lo segnala una volta e aspetta. Apri la routine per risolverlo. Le esecuzioni automatiche riprendono quando la configurazione funziona di nuovo. Le routine che hai messo in pausa restano in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e **Niente di nuovo** non mettono in pausa una routine. **Provalo** non conta tra i due tentativi falliti.

**Verifica** riceve come input il risultato dell’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio del controllo. Se il comando Recupera dati non riesce, viene mostrato lo stesso risultato.

Un comando deve essere scritto su una sola riga e viene eseguito senza shell: non puoi usare pipe o variabili. Gli script sono tuoi e vengono configurati solo nella tua dashboard. Anche le prove e **Provalo** eseguono Recupera dati e lo segnalano, ma non inviano né conservano nulla. Una routine non invia mai messaggi, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dalle tue attività di OpenClaw

Se in passato hai creato attività programmate in OpenClaw, la tua Machine le legge, senza modificarle, e propone come routine quelle adatte, sotto **Suggerito**. Ogni routine è già stata eseguita una volta, quindi puoi vedere un risultato reale.

La routine mantiene le correzioni che hai apportato all’attività e omette ciò che ha inviato o pubblicato. Se l’attività ha eseguito uno script o ha letto ciò che uno script aveva raccolto, lo include in Recupera dati. **Aggiungi** la trasforma in una routine. **No, grazie** impedisce che ti venga proposta di nuovo. Un’attività che ti ricordava di fare qualcosa compare invece in Attività come promemoria ricorrente.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per modificarlo come una qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. L’attività viene disattivata solo se selezioni **Disattiva**. Puoi riattivarla in OpenClaw. **Tienilo** lascia attive entrambe.

## Dalle tue attività

La tua Machine nota anche le attività che svolgi con regolarità e te le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta, almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii con regolarità, per esempio un rapporto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, per esempio messaggi della scuola e del club al tuo partner. In questo caso, un riepilogo settimanale evita di inoltrarle una per una;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesta 4 volte di seguito» o «Hai inoltrato 6 email a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Potresti creare un riepilogo del team, un breve resoconto prima di una riunione settimanale, un riepilogo di assistenza o sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili. Per esempio, un riepilogo di notizie si basa solo sulle tue newsletter, mai su notizie generiche. Se non trova nulla di adatto, non viene proposto alcun suggerimento.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** impedisce che lo stesso suggerimento venga proposto di nuovo. Le email inoltrate e le risposte restano associate all’account da cui sono state inviate, così il lavoro e la sfera personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi con regolarità viene invece proposta come promemoria ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono fermate».
