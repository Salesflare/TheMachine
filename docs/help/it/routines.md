---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con regolarità, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 5748955876c052a3
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario è quello impostato sulla tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di conservarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la fa seguire la sua cadenza, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può essere eseguita anche quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono segnalazioni simili e prepara una risposta». Aggiungi una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera i 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fino a che data è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando. Tocca **Verifica con la cronologia** sulla scheda per ripetere il controllo. Sulla scheda compaiono **Quando** e cosa succede, al posto della cadenza.

Con **Provala sull’ultima** viene eseguita davvero sul messaggio più recente trovato e viene mostrato il risultato, con ciò che ha letto e ciò che ha escluso. Non invia né salva nulla. **Provalo sul prossimo** passa a un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skill. Sulla scheda compare il nome della skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio («su Slack», «via email») o le riunioni («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quelli. Specifica un’azienda, il lavoro o la sfera personale per limitare la ricerca a quell’ambito.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi importati al primo collegamento di un account, sui tuoi messaggi o su ciò che crea The Machine, per esempio la bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha appreso lì. Le bozze ti aspettano in un’attività, come per qualsiasi routine.

Prima vengono applicati i controlli più semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo quando le tue indicazioni richiedono una valutazione, come «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una conversazione avviano una sola esecuzione; una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; in un canale si considerano i thread. Una nuova risposta del cliente in una conversazione Intercom conta come un nuovo messaggio e viene letta dal piccolo modello. Se un’esecuzione è ancora in attesa, prende in carico anche i nuovi messaggi.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando si esauriscono le esecuzioni giornaliere, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Con Nessun limite, restano comunque validi il limite giornaliero di messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Si applica anche il budget giornaliero di utilizzo di ogni routine: una volta esaurito, la routine viene messa in pausa fino al giorno dopo.

**Cambia quando** permette di passare da una cadenza a indicazioni del tipo «ogni volta che…», e viceversa. **Metti in pausa** interrompe i controlli; dopo aver toccato **Riprendi**, la routine ricomincia dai messaggi in arrivo da quel momento.

## Modelli

In fondo a Routine, nella sezione **Modelli**, tocca **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La sua scheda mostra le indicazioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le tue attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come fa **Aggiungi** qui. Se tocchi **No, grazie**, non ti verrà più proposta. Non verrà più proposto neanche un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e sfera personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link per la disiscrizione con un clic incluso nella newsletter oppure, se l’invio è attivo, l’email di disiscrizione inviata dal tuo indirizzo. Altrimenti The Machine si disiscrive dalla pagina della lista nel suo browser. Se per farlo serve accedere, superare un CAPTCHA o scegliere tra alcune opzioni, dovrai occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare che una lista generi attività, ma continuare a riceverne le email? Nella chat di una di quelle email, scrivi «Nessuna email di questa lista deve creare un’attività».

Ricevute, ordini e avvisi di pagamento vengono esclusi. Le email inviate tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte. Non ti disiscrivono mai dal gruppo. Se il mittente non offre una modalità per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email sospette provenienti da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta le email nella posta indesiderata, mentre Gmail le segnala come spam. La routine controlla ogni ora, così di solito lo spam è già stato rilevato quando arrivi. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** apre un link per segnalarle in Gmail e The Machine ricorda che il mittente invia spam. Se non hai collegato un account email, il modello mostra **Collega la posta** invece di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» conta come parte di una conversazione solo in un thread a cui hai scritto. Le email inviate tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente per cui hai scelto **Non è spam** in quella casella. Se una persona che hai segnalato come spam, dall’attività o dalla tua casella, riesce a inviarti di nuovo un’email, comparirà nell’attività successiva con l’indicazione **Già segnato come spam** e l’opzione **Spam** già selezionata. Ti basta toccarla per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email inviate tramite un gruppo o una mailing list vengono valutate da zero ogni volta. Anche le email che hai spostato manualmente nello spam aiutano a riconoscere quelle simili.

Non cambia nulla finché non confermi nell’attività o non rispondi di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resta non letta e non cambia nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare con i mittenti su cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** raccoglie in una sola attività, una volta al giorno, le poche newsletter che vale la pena leggere. Per ognuna spiega in una riga perché è importante per te. Tocca una voce per leggere l’email oppure usa **Apri nella tua posta**. Include solo newsletter: mai email di persone, ricevute o messaggi di mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è niente di interessante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e da **Altri così** e **Meno così** su ogni suggerimento. Gli argomenti usati per selezionare i contenuti sono indicati sulla scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × o aggiungine uno tu. Gli argomenti tratteggiati sono stati appresi automaticamente. Un nuovo riepilogo sostituisce quello aperto e non invia mai notifiche.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su quei dati, con un limite giornaliero per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le indicazioni, la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nella chat che usi di solito, per esempio la chat WhatsApp o il thread email, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata un’attività.

I compleanni provengono dai tuoi calendari (gli eventi dei compleanni di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday per una persona nel Graph. Se non è ancora presente alcun compleanno, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: quando Compleanni è attivo, un’attività propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel suo browser, scorre finché non ha caricato tutti i mesi e legge il nome e il compleanno di ogni amico. Indica quanti ne ha trovati e chi corrisponde a persone nel tuo Graph in base al nome e al cognome. I nomi associati a più di una persona vengono ignorati e segnalati nell’elenco.

Solo **Salva** li conserva, sulla pagina di ogni persona: il compleanno e, se manca, la foto profilo di Facebook. Un compleanno o una foto che hai impostato lì non vengono modificati, e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non importa più compleanni automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. In caso contrario, tocca **Accedi a Facebook** nell’attività ed effettua l’accesso. Una volta fatto, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti insieme, anche dopo aver toccato Salva: per ognuno vengono aggiunti nome e compleanno, senza condividerli con una Fleet di lavoro. I nomi già associati a qualcuno nel tuo Graph, o a una persona che hai eliminato definitivamente, vengono ignorati. I promemoria di compleanno continuano ad arrivare solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e gli avvisi di rinnovo, poi raccoglie gli abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso se una prova sta per finire o il prezzo aumenta. Vengono elencati solo quelli identificati con certezza. Se non ne trova, non viene creata un’attività.

Per ciascuno, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo di un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. **Disdici** apre la pagina per annullarlo o prepara una bozza per chiederne la disdetta. Il messaggio viene inviato solo quando lo invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno se una prova o un rinnovo comporteranno un addebito entro 7 giorni e, in tal caso, crea un’attività.

Per completare l’operazione sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tuo consenso: The Machine esegue l’operazione nel suo browser. Qualsiasi azione che vada oltre la tua richiesta aspetta la tua conferma. Consulta [Fallo](do-it.md).

**Restare in contatto** ti invita ogni tanto a scrivere a una persona cara, solo quando c’è un motivo concreto. Sulla scheda scegli chi includere da un breve elenco di persone con cui scambi messaggi da mesi, in entrambe le direzioni. Oppure tocca **Qualcun altro** per cercare nel Graph chiunque, per nome o indirizzo. Premi Invio per aggiungere il primo risultato; Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Rimuovi qualcuno con ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di preciso da dire: una notizia che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate poco dopo quella data, insieme ai messaggi più recenti. L’attività indica il motivo e include una breve bozza nella chat che usi di solito, nella lingua della persona. Il messaggio parte solo quando lo invii tu. Se non c’è niente da dire, non viene creata un’attività.

La routine invia al massimo due promemoria a settimana, uno per persona al mese, e non ne invia a chi hai sentito di recente. Se scegli **Non serve** su un promemoria, per quella persona aspetterà più a lungo, e ogni volta ancora di più.

Non invia mai notifiche e resta nella sfera personale: non viene mai condivisa con una Fleet di lavoro, non usa informazioni di lavoro (ciò che è arrivato sui tuoi account di lavoro, o una promessa o un fatto relativo al lavoro) e prepara la bozza in una conversazione fuori dal lavoro, se ne hai una.

**Occasioni di seconda mano** controlla le ricerche su siti di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «sotto i 300, entro 30 km, senza “per pezzi di ricambio”». Ogni ricerca corrisponde a una routine, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore la routine apre la ricerca nel browser di The Machine e cerca annunci che non aveva ancora visto. Prezzo, distanza e parole escluse vengono controllati per primi, con codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA ne valuta le condizioni dalla foto e dalla descrizione, e valuta il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci migliori vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un giudizio in una riga. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi risultati si aggiungono in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni migliori spariscono in fretta. Quando contrassegni l’attività come completata, il risultato successivo ne crea una nuova. Se un controllo non trova nulla di interessante, non cambia nulla.

La routine limita l’uso e non sovraccarica i siti: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per volta, con una pausa tra uno e l’altro, e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo pone alla tua IA una breve domanda e include una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così le successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo anti-robot o impedisce la lettura, un’attività te lo segnala con **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera il controllo tu; la routine riproverà alla prossima esecuzione. The Machine non accede né supera controlli al tuo posto, e non contatta mai i venditori, non fa offerte e non compra.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o cambiare i filtri. **Cambia quando** permette di impostare un’altra cadenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme degli ordini dei negozi online nella tua posta e rileva ciò che compri più volte, come caffè, cibo per animali o vitamine. Quando è probabile che sia arrivato il momento di riacquistare un prodotto, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al tuo posto.

Servono almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto occasionale o un intervallo insolito non genera un’attività. Per ora, la routine legge i negozi che usano Shopify. A ogni esecuzione, la tua IA legge le nuove email degli ordini di quei negozi, con una sola breve domanda. Queste attività non inviano notifiche. Quando ordini di nuovo il prodotto, l’attività aperta viene chiusa.

**Unire i puntini** confronta ogni settimana i tuoi thread recenti per trovare attività che emergono solo mettendo insieme conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure un appuntamento di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi collegati e una bozza o un piano già pronto. Lavoro e sfera personale non vengono mai mescolati. Un collegamento poco chiaro, una data già passata o qualcosa già incluso in un’attività non generano un’attività nuova. I thread collegati una volta non vengono collegati di nuovo. Se non trova nulla di chiaro in una settimana, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi in una settimana pone alla tua IA solo poche brevi domande. **Esegui ora** avvia il controllo subito. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altro), anche tra servizi diversi: un messaggio WhatsApp può modificare il senso di un’email di mesi prima. Lavoro e sfera personale non vengono mai confrontati. La funzione non è ancora disponibile per tutti: compare in Modelli solo sulle Machine su cui è stata attivata.

Una funzione che hai lanciato potrebbe risolvere un’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un presupposto non più valido.

L’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo», e include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. Check-in, anniversari, newsletter e notizie senza cambiamenti non generano attività. Se scegli **Non serve**, la routine esclude quel thread precedente, anche se arriva un altro aggiornamento. Controlla solo un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare tutto. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web, una volta a settimana, opportunità che potrebbero cambiare quello che fai: una sovvenzione o una scadenza adatta al tuo lavoro, una regola che influisce su un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività lasciate aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. Spesso non trova nulla e, in quel caso, non crea un’attività.

Lavoro e sfera personale vengono esaminati separatamente. Ogni risultato diventa un’attività discreta nel relativo ambito, con una breve spiegazione e link alle fonti. Non cerca mai due volte la stessa cosa nella stessa settimana e non mostra due volte la stessa pagina. Se tocchi **Non serve** e indichi un motivo, la ricerca si adegua; due risultati sullo stesso argomento la interrompono. **Fallo** su un risultato permette solo di leggere e preparare bozze: per iscriversi o inviare qualcosa serve la tua approvazione.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del tuo riepilogo e l’anno corrente o quello successivo, per esempio «sovvenzione per l’innovazione per piccole aziende software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi influiscono su ciò che la routine cerca, ma la routine continua a usare il proprio codice e le tue modifiche non cambiano mai ciò che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché una routine di un modello conserva le indicazioni del modello, usa il proprio codice senza consumare il piano IA. Per esempio, Pulizia spam elenca prima con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo quando ce ne sono. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi il nome, le indicazioni restano le stesse. Se modifichi le indicazioni, la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le indicazioni originali.

## Cosa fa una routine

All’orario previsto, la tua Machine legge ciò che le serve, per esempio i tuoi messaggi, le riunioni e il Graph, e aggiunge il risultato alla pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) oppure **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, indirizzi di pagine semplici e siti conosciuti, ma mai indirizzi creati per trasmettere ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo la tua conferma nell’attività.

Se il compito di una routine prevede di pubblicare o inviare un messaggio, la routine svolge tutti i passaggi fino a quello e mostra la bozza, per esempio **Da pubblicare su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare; una prova invece la mostra soltanto.

Il nome indica l’argomento e la destinazione. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Pubblicalo dal risultato; se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività inizia nell’ambito dell’account da cui verrà inviata, per esempio Lavoro per l’account X della tua azienda, così non ti chiede mai di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, scelte in base al compito della routine: legge per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non può far sì che una routine invii o modifichi qualcosa.

Le tue routine si trovano in **Le tue routine**, sotto gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve; **Mostra altro** o un tocco sul risultato lo apre.

Ogni esecuzione conosce il risultato precedente, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può preparare una procedura per le operazioni di lettura che si ripetono ogni volta, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono per prime, con codice semplice: poi l’IA seleziona ciò che conta e lo scrive, usando meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione procede da sola e la corregge. La trovi in **Avanzate: passaggi di script** nel menu ⋯.

## Giorni persi

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, solo la più recente. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa se il budget di utilizzo del tuo piano IA è basso, come per tutte le attività in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni programmate. Quando il risultato è pronto, compare sulla scheda. Se un’esecuzione si blocca o non può partire quel giorno, viene indicata come non riuscita e la routine ci riprova alla prossima esecuzione.

## Modificare o interrompere una routine

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e il compito, ma lascia invariati la cadenza e i risultati ottenuti. **Cambia quando** permette di impostare una nuova cadenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**; su un computer puoi annullare anche premendo Esc o facendo clic fuori.

In **Modifica**, **Provalo** esegue una volta le nuove indicazioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, sotto le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente la routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Quando usi **Chiedi modifiche** nell’attività di una routine, o scrivi nella sua chat, e la tua nota riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Mostra le modifiche alle indicazioni della routine, che cambiano solo quando tocchi **Cambiala**. **Lasciala così** mantiene le indicazioni attuali. Se la correzione riguarda solo quella bozza, non viene proposta alcuna modifica.

## Avanzate: passaggi di script

Non serve scrivere script: spiega con parole tue cosa deve fare una routine e la tua Machine si occuperà del resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando, nella relativa cartella, oppure nella cartella home se non ne indichi una, per il numero di secondi specificato al massimo. Il risultato del comando viene passato all’esecuzione. Se non hai scritto indicazioni, il risultato del comando è il risultato della routine.

Dopo due esecuzioni fallite nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella o non è accessibile, oppure se manca una pagina di ricerca. Se è così, te lo segnala una volta e aspetta. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Una routine che hai messo in pausa resta in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e **Niente di nuovo** non mettono in pausa una routine. **Provalo** non conta tra i due errori.

**Verifica** riceve il risultato come input al termine dell’esecuzione. Se il comando restituisce un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito dal controllo. Anche un comando Recupera dati non riuscito viene mostrato allo stesso modo.

Un comando deve stare su una sola riga e viene eseguito senza shell: non sono ammessi pipe o variabili. I passaggi di script sono impostati da te, solo nella tua dashboard. Le prove e **Provalo** eseguono anche Recupera dati e lo indicano, ma non inviano né conservano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in precedenza hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone quelli adatti come routine sotto **Suggerito**. Ognuno è stato eseguito una volta, così puoi vederne un risultato reale.

La routine conserva le tue correzioni al job ed esclude ciò che è stato inviato o pubblicato. Se il job eseguiva uno script o leggeva i dati raccolti da uno script, li include come Recupera dati. **Aggiungi** lo trasforma in una routine; **No, grazie** fa sì che quel job non venga più proposto. Se il job ti ricordava di fare qualcosa, comparirà invece tra le attività come proposta di attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le indicazioni attuali, per vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Viene disattivato solo se tocchi **Disattiva**; puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## Da quello che fai

La tua Machine rileva anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta per almeno tre volte di seguito, per esempio «riepiloga le richieste di assistenza aperte» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che continuano ad arrivare ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, come quelle della scuola o del club al tuo partner: un riepilogo settimanale gli evita di ricevere ogni singolo inoltro;
- la stessa richiesta a cui rispondi con regolarità, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane». È già stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo del team, di una panoramica prima di una chiamata settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: un riepilogo delle notizie può basarsi solo sulle newsletter che ricevi tu, mai su notizie generiche. Se non trova nulla di adatto, non compare alcun suggerimento.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** fa sì che quel suggerimento non venga più riproposto. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, quindi lavoro e sfera personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi con regolarità viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative non danno notizie».
