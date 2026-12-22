---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una cadenza, come il riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, machine/app/routines.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, machine/app/birthdays.py, birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, subscriptions.py, machine/app/subscriptions.py, stay_in_touch.py, machine/app/stay_in_touch.py, secondhand.py, machine/app/secondhand.py, reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 4ffb1efd4f537bf3
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi seleziona **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario segue quello della tua Machine. La prima esecuzione le assegna un nome breve.

Prima, **Aggiungi** esegue una prova, così puoi vedere il risultato prima di tenere la routine. Non viene inviato né salvato nulla. Poi **Aggiungi** la mantiene attiva con la sua cadenza, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, cerca su GitHub segnalazioni già esistenti e prepara un messaggio di risposta». Aggiungi una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che avrebbero avviato la routine, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi centinaia di messaggi e indica fin dove è arrivata; se i messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da dove partono. Seleziona **Verifica con la cronologia** sulla scheda per ripetere la prova. La scheda indica **Quando** succede e cosa accade, al posto della cadenza.

**Provala sull’ultima** la esegue davvero sul messaggio più recente trovato e mostra il risultato, compreso cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** nella skill in Apprendimento > Skills. La scheda riporta il nome della skill.

La routine controlla email e chat, a meno che nel testo non indichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quelli. Indica un’azienda, Lavoro o Personale per restare in quell’ambito.

Controlla solo i messaggi che arrivano dopo che la aggiungi o la riprendi. Non viene mai eseguita sulla cronologia importata, su ciò che arriva inizialmente quando colleghi un nuovo account, sui tuoi messaggi o su qualsiasi cosa creata da The Machine, come la bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze restano in attesa in un’attività, come per qualsiasi routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo quando il testo richiede una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una stessa conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto di Slack vale come una conversazione; per un canale valgono i thread. Una nuova risposta di un cliente in una conversazione Intercom conta come un nuovo messaggio e viene letta dal piccolo modello. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Senza limiti. Quando termina il numero di esecuzioni giornaliere, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Se aumenti il limite, la routine riparte subito.

Con Senza limiti, restano validi il limite giornaliero di messaggi controllati dal piccolo modello e il tuo budget di utilizzo. Vale anche il budget di utilizzo giornaliero della singola routine: una volta esaurito, la routine resta in pausa fino a domani.

**Cambia quando** passa da una cadenza a una formula come «ogni volta che…», o viceversa. **Metti in pausa** interrompe i controlli; dopo **Riprendi**, la routine riparte dai messaggi in arrivo.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La sua scheda mostra il testo, come per qualsiasi routine, e **Modifica** permette di cambiarlo o di rinominarla.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge, proprio come **Aggiungi** qui. Selezionando **No, grazie**, non verrà più proposta. Non verrà riproposto neanche un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link per la disiscrizione con un clic della mailing list oppure, se è attivo l’invio, l’email di disiscrizione dal tuo indirizzo. Altrimenti, The Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se sulla pagina devi accedere, completare un captcha o scegliere un’opzione, devi farlo tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi solo evitare attività per una mailing list, ma continuare a riceverne le email, scrivi «Questa lista non deve mai creare attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte e non comportano mai la disiscrizione dal gruppo. Se il mittente non ha una propria procedura di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata e Gmail lo contrassegna come spam. La routine controlla ogni ora, quindi di solito lo spam è già individuato quando arrivi. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nella cartella spam. In quel caso, **Spam** mostra un link per contrassegnare l’email come spam in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un «Re:» conta come conversazione solo in un thread a cui hai scritto. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà più chiesto cosa fare con un mittente per cui hai scelto **Non è spam** in quella casella. Se un mittente che hai contrassegnato come spam, nell’attività o nella tua casella, riesce a inviare di nuovo un’email a quella casella, comparirà nell’attività successiva con l’etichetta **Già segnato come spam** e l’opzione **Spam** già selezionata. Basta un tocco per confermare.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da capo. Anche le email che hai spostato tu nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o rispondi sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata nessuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona, una volta al giorno, gli articoli delle newsletter che meritano il tuo tempo e li raccoglie in un’attività. Per ognuno spiega in una riga perché è importante per te. Toccalo per leggere l’email oppure seleziona **Apri nella tua posta**. Vengono considerate solo le newsletter, mai le email di persone, le ricevute o quelle dei mittenti da cui ti sei disiscritto. Non vengono incluse le email che hai già letto. Se non c’è nulla di rilevante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, metti tra i preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** per ogni selezione. Gli argomenti che usa sono nella scheda della routine, sotto **Più su** e **Meno su**. Rimuovine uno con × oppure aggiungine uno. Quelli tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, entro un limite, per contenere i costi. **Cambia quando** imposta l’orario. Se modifichi il testo, la routine viene eseguita come tutte le altre, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni quel giorno: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nel canale in cui comunichi di solito, come la chat WhatsApp o il thread email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata un’attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine self-hosted e da un campo data chiamato Birthday nella scheda di una persona in Graph. Se nessuno di questi contiene ancora un compleanno, il risultato mostra **Non hai ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: una volta attivato Compleanni, un’attività propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel suo browser, scorre finché non sono stati caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Mostra quanti ne ha trovati e quali corrispondono alle persone nel tuo Graph, in base al nome e al cognome. Se un nome corrisponde a più persone, viene ignorato e segnalato nell’elenco.

Solo **Salva** li memorizza nella pagina di ogni persona: il compleanno e, se la persona non ha ancora una foto, la sua immagine del profilo Facebook. I compleanni e le foto che imposti lì restano invariati e una foto già presente non viene mai sostituita. Su Facebook non viene scritto nulla.

La pagina non viene riletta automaticamente: per farlo, seleziona **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. Se non lo hai fatto, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti insieme, anche dopo aver salvato: per ognuno crea un contatto con nome e compleanno, che non viene mai condiviso con un Fleet di lavoro. Vengono ignorati i nomi già presenti nel tuo Graph e quelli di persone che hai eliminato definitivamente. I promemoria dei compleanni continuano ad arrivare solo per le persone a cui scrivi.

Selezionando **Annulla** nell’attività, rimuovi esattamente quelle persone, anche dopo aver usato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e le notifiche di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la data del prossimo addebito e un avviso se una prova termina o il prezzo aumenta. Elenca solo quelli che riesce a identificare con certezza. Se non trova nulla, non viene creata un’attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Se scegli di tenerlo, non ti verrà chiesto di nuovo, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure prepara una bozza con cui chiedere la disdetta. La bozza viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività se una prova o un rinnovo scade entro 7 giorni.

Per completare la disdetta sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tuo consenso: The Machine esegue l’operazione nel browser e qualsiasi passaggio in più rispetto a quello che hai chiesto resta in attesa della tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti suggerisce ogni tanto di farti sentire con una persona cara, ma solo se c’è un motivo concreto. Nella scheda, scegli chi includere da un breve elenco di persone con cui comunichi direttamente in entrambe le direzioni da mesi, oppure tocca **Qualcun altro** per cercare nel tuo Graph una persona per nome o indirizzo. Invio aggiunge il primo risultato; Esc chiude. I contatti e i colleghi di lavoro non compaiono. Rimuovi una persona con ×.

Ricevi un suggerimento solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che la persona ha condiviso, anche nel riepilogo della sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una notizia riguarda una data futura, come un trasloco il mese prossimo, viene controllata di nuovo subito dopo quel giorno, insieme ai messaggi più recenti della persona. L’attività indica il motivo e contiene un breve messaggio preparato nel canale in cui comunichi di solito, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Invia al massimo due suggerimenti a settimana e uno per persona al mese, e non ne invia a chi senti di recente. Selezionando **Non serve** su un suggerimento, la routine aspetta più a lungo prima di proporti di nuovo quella persona, e allunga ulteriormente l’attesa ogni volta.

Non invia mai notifiche e resta nell’ambito personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai su informazioni di lavoro (ciò che è arrivato nei tuoi account di lavoro, o una promessa o un fatto sul lavoro) e prepara le bozze in una conversazione non lavorativa, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, senza “da riparare”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore apre la ricerca nel browser di The Machine e cerca gli annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole da escludere, usando codice semplice.

Apre ogni nuovo annuncio che supera i filtri. La tua IA ne valuta le condizioni dalla foto e dalla descrizione, e il venditore dalle recensioni, dalla valutazione e dall’età dell’account. Gli annunci migliori finiscono in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le offerte interessanti durano poco. Segna l’attività come completata e la prossima occasione ne avvierà una nuova. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine limita le operazioni per contenere i costi: legge la ricerca una sola volta per esecuzione, apre al massimo 6 annunci con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Per ogni controllo, pone alla tua IA una breve domanda e invia una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti tutti gli altri, così quelle successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo antirobot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare il sito nel browser di The Machine. Accedi o completa il controllo da lì. La prossima esecuzione riproverà a leggere la pagina. The Machine non accede né supera i controlli al posto tuo e non contatta mai i venditori, non fa offerte e non acquista.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o cambiare i filtri. **Cambia quando** permette di impostare un’altra cadenza, come «ogni 6 ore».

**Riordini** legge le conferme degli ordini dei negozi online nella tua posta e individua gli acquisti che ripeti, come caffè, cibo per animali o vitamine. Quando probabilmente è ora di riordinare, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il checkout del negozio](shop.md) con lo stesso articolo e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina dell’articolo. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo a intervalli regolari, quindi un acquisto occasionale o un intervallo insolito non crea un’attività. Per ora, la routine legge gli ordini dei negozi che usano Shopify. La tua IA legge solo le nuove email degli ordini di quei negozi, con una breve domanda per ogni esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso articolo chiude quella aperta.

**Unire i puntini** esamina una volta a settimana i tuoi thread recenti, affiancandoli per trovare attività che emergono solo mettendo insieme thread diversi. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Lavoro e Personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività copre già l’argomento, non viene creata un’attività. I thread già collegati non vengono collegati di nuovo. Se non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi una settimana richiede alla tua IA solo poche brevi domande. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri), anche tra servizi diversi: un messaggio WhatsApp può cambiare il significato di un’email di mesi prima. Lavoro e Personale non vengono mai confrontati. La routine non è ancora disponibile per tutti: compare in Modelli solo nelle Machine in cui è stata attivata.

Una funzionalità che hai lanciato potrebbe superare l’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che avevi spiegato potrebbe basarsi su un presupposto non più valido.

L’attività indica chiaramente cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo», e mostra entrambi i messaggi con una bozza o un confronto.

Non viene inviato nulla automaticamente. I messaggi di aggiornamento, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. Selezionando **Non serve**, la routine esclude quel thread precedente, anche se arriva un altro aggiornamento. Controlla solo un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare alcune corrispondenze. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta a settimana opportunità che potrebbero cambiare il tuo modo di lavorare: un contributo o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema presente nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. Spesso non trova nulla e in quel caso non crea un’attività.

Lavoro e Personale vengono esaminati separatamente. Ogni scoperta è un’attività discreta nel relativo ambito, con una breve spiegazione e link alle fonti. Non cerca mai due volte la stessa cosa in una settimana e non ti mostra mai due volte la stessa pagina. Selezionando **Non serve** e indicando un motivo, puoi orientare la ricerca. Due scoperte sullo stesso argomento la interrompono. **Fallo** su una scoperta serve solo a leggere e preparare una bozza: per registrarsi o inviare qualcosa, attende il tuo consenso.

La ricerca invia solo parole in inglese semplice, parole tratte dagli argomenti del tuo riepilogo e riferimenti a quest’anno o al prossimo, come «contributo per l’innovazione per piccola azienda di software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le modifiche alle parole orientano la ricerca, ma la routine continua a usare il proprio codice e non cambiano mai cosa può inviare una ricerca.

Le ricerche passano dal servizio di ricerca web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA, e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene il testo originale del modello, viene eseguita con il proprio codice, senza usare il tuo piano IA. Per esempio, Pulizia spam elenca prima con codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il testo, la routine viene eseguita come tutte le altre, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email. Una versione modificata di Compleanni mostra il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina il testo originale.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che serve, come i tuoi messaggi, le riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) oppure **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza un risultato viene considerata non riuscita, mai completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate nei contenuti letti o in una ricerca, indirizzi di pagine semplici e siti conosciuti. Non aprono mai un indirizzo creato per inserire al suo interno ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo la tua conferma nell’attività.

Se il lavoro di una routine prevede di pubblicare o inviare un messaggio, la routine arriva fino a quel passaggio e mostra la bozza, per esempio **Pronto per la pubblicazione su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Una prova mostra solo il risultato.

Il nome indica l’argomento e la destinazione. Seleziona **Dalla tua routine** sotto il nome per aprire la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se The Machine non può farlo al posto tuo, il pulsante apre la pagina in cui puoi pubblicarlo.

L’attività viene assegnata all’ambito dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda, quindi non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine: legge per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Seleziona **Mostra altro** o tocca il risultato per aprirlo.

Ogni esecuzione conosce il risultato precedente e può quindi indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scrivere da sola una ricetta per le operazioni di lettura che si ripetono ogni volta, per esempio quali email o modifiche di GitHub controllare. Nelle esecuzioni successive, le controlla prima usando codice semplice. L’IA seleziona solo ciò che conta e lo scrive, usando meno token. La ricetta si limita a leggere. Se smette di funzionare, la routine legge da sola e la corregge. La trovi sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta la più recente. Ogni data viene elaborata una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e restano in attesa se il budget del tuo piano IA è basso, come tutti i processi in background. **Esegui ora** avvia la routine subito, prima di quelle programmate. Quando il risultato è pronto, compare sulla scheda. Se la routine si blocca o non riesce ad avviarsi quel giorno, viene segnalata come non riuscita e verrà riprovata all’esecuzione successiva.

## Modifica o interrompi

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, ma mantiene la programmazione e i risultati precedenti. **Cambia quando** permette di impostare una nuova cadenza con parole tue, come «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer, puoi annullare anche con Esc o facendo clic fuori.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando selezioni **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente la routine.

Puoi avere al massimo 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se usi **Chiedi modifiche** sull’attività di una routine o scrivi nella sua chat, e la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Ti mostra cosa cambierà nel testo della routine, che viene modificata solo se tocchi **Cambiala**. **Lasciala così** mantiene tutto com’è. Se la modifica riguarda solo quella bozza, non viene proposta alcuna opzione.

## Avanzate: passaggi di script

Non serve scrivere uno script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando nella relativa cartella, oppure nella tua cartella home se il campo è vuoto, per un massimo di secondi indicato. Ciò che stampa viene passato all’esecuzione perché lo elabori. Se non ci sono istruzioni, il risultato è ciò che stampa.

Dopo due esecuzioni non riuscite nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella oppure se non sono accessibili, o se manca una pagina di ricerca. In tal caso, ti avvisa una volta e attende. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando la configurazione funziona di nuovo. Una routine che avevi messo in pausa resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non sospendono una routine. **Provalo** non conta tra i due tentativi non riusciti.

**Verifica** controlla il risultato al termine dell’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio della verifica. Un errore nel comando Recupera dati viene mostrato allo stesso modo.

Ogni comando va scritto su una sola riga ed è eseguito senza shell: non puoi usare pipe o variabili. I passaggi di script sono personalizzati e vengono impostati solo nella tua dashboard. Anche una prova e **Provalo** eseguono Recupera dati e lo indicano, ma non inviano né conservano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job OpenClaw

Se avevi creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli compatibili, sotto **Suggerito**. Ogni routine viene eseguita una volta, così puoi vedere un risultato reale.

Mantiene le correzioni che hai apportato al job ed esclude ciò che il job ha inviato o pubblicato. Se un job eseguiva uno script o leggeva i risultati raccolti da un job con script, li include in Recupera dati. **Aggiungi** lo trasforma in una routine; **No, grazie** fa sì che non ti venga più chiesto per quel job. Un job che ti ricordava di fare qualcosa viene proposto invece come attività ricorrente in Attività.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, per vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere e viene eseguito una volta per tocco. Il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Lo disattiva solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a ciò che fai

La tua Machine individua anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come il resoconto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le comunicazioni di scuola e delle attività extrascolastiche al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’autorizzazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Hai fatto la stessa richiesta 4 volte di seguito» oppure «Hai inoltrato 6 email a Sam in 3 settimane». È già stato eseguito una volta, quindi puoi vedere un risultato reale. Può essere un riepilogo del team, un breve resoconto prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: un riepilogo di notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non mostra suggerimenti.

Controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** fa sì che quel suggerimento non venga riproposto. I messaggi inoltrati e le risposte restano nell’account da cui sono stati inviati, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
