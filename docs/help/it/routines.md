---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola a intervalli regolari, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: f778e30313d2c38d
---
## Creane una

Apri **Routine** nella barra laterale e descrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario si basa sull’ora della tua Machine. Alla prima esecuzione viene assegnato un nome breve.

Prima di tutto, **Aggiungi** esegue una prova, così puoi vedere il risultato prima di tenere la routine. Non viene inviato né salvato nulla. Poi **Aggiungi** la avvia con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Quando succede qualcosa

Una routine può avviarsi anche quando arriva un messaggio. Inizia con «ogni volta che», poi descrivi cosa succede, aggiungi una virgola e indica cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se esistono già segnalazioni e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi centinaia di messaggi e indica fin dove è arrivata; se i tuoi messaggi iniziano più tardi, come nel caso di una casella appena collegata, indica da dove iniziano. Puoi toccare di nuovo **Verifica con la cronologia** sulla scheda della routine per ripetere la prova. Sulla scheda, **Quando** e la descrizione di cosa succede sostituiscono la frequenza.

**Provala sull’ultima** la esegue davvero sul messaggio più recente trovato e mostra il risultato, indicando cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skill. Sulla scheda viene indicato il nome della skill.

La routine controlla email e chat, a meno che le tue parole non indichino un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque lavori in acme.com») per controllare solo quelli. Indica un’azienda, il lavoro o la sfera personale per limitare la routine a quell’ambito.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non si avvia mai per la cronologia importata, per i primi messaggi importati quando colleghi un account, per i tuoi messaggi o per contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato al suo interno. Le bozze restano in un’attività, come per qualsiasi routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo quando le tue parole richiedono una valutazione, come «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una conversazione avviano una sola esecuzione e una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; per i canali si considerano i thread. Una nuova risposta di un cliente in una conversazione Intercom conta come un nuovo messaggio e il piccolo modello legge quella risposta. Se un’esecuzione è ancora in attesa, prende in considerazione anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Senza limiti. Quando si esauriscono le esecuzioni giornaliere, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Con l’opzione Senza limiti, restano comunque attivi il limite giornaliero dei messaggi controllati dal piccolo modello e il budget di utilizzo. Si applica anche il budget giornaliero di utilizzo della singola routine: quando si esaurisce, la routine resta in pausa fino al giorno dopo.

**Cambia quando** permette di passare da una frequenza a una descrizione del tipo «ogni volta che…». **Metti in pausa** interrompe i controlli; dopo aver toccato **Riprendi**, la routine riparte dai messaggi in arrivo.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. La routine viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di cambiare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le tue attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente nella cartella spam almeno 5 email. **Attiva** la aggiunge come farebbe **Aggiungi** qui. Selezionando **No, grazie**, la routine non viene più proposta. Non viene più proposto neanche un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e sfera personale, con le newsletter del giorno precedente. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. La disiscrizione usa il link diretto della mailing list oppure, se l’invio è attivo, l’email di disiscrizione dal tuo indirizzo. Altrimenti The Machine si disiscrive dalla pagina della lista nel proprio browser. Se serve accedere, superare un captcha o scegliere un’opzione, devi farlo tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi solo evitare che una lista generi attività, ma continuare a riceverne le email? Scrivi «Questa lista non deve generare attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre un’opzione per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email che sembrano spam e provengono da mittenti sconosciuti. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata e Gmail lo segna come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato quando arrivi. Le nuove email di spam vengono aggiunte alla stessa attività mentre è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, le email non possono essere spostate nella cartella spam. In quel caso, **Spam** mostra un link per segnalarle in Gmail e The Machine ricorda che il mittente è spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Per «sconosciuto» si intende qualcuno a cui non hai mai scritto. Un «Re:» conta come conversazione solo in un thread a cui hai partecipato. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, vengono conteggiate sotto il nome di chi le ha scritte, non sotto quello del gruppo.

Non ti verrà più chiesto cosa fare delle email di un mittente per cui hai scelto **Non è spam** in quella casella di posta. Se un mittente che hai segnalato come spam, nell’attività o nella casella di posta, riesce a inviarti di nuovo un’email, la ritrovi nell’attività successiva con l’etichetta **Già segnato come spam** e l’opzione **Spam** già selezionata. Basta un tocco per confermare.

**Spam** sposta solo quell’email, mai le altre della conversazione. Le email arrivate tramite un gruppo o una mailing list vengono valutate da zero ogni volta. Anche le email che hai spostato tu nella cartella spam aiutano a individuare quelle simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca un mittente per leggere prima l’email: resta non letta e non cambia nulla. Puoi leggere una newsletter mentre le immagini si caricano. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare dei mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata nessuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare per tutti i mittenti, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona una volta al giorno, in un’unica attività, alcuni contenuti delle newsletter che vale la pena leggere. Per ognuno spiega in una riga perché è rilevante per te. Tocca un elemento per leggere l’email oppure usa **Apri nella tua posta**. Solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è nulla di interessante, non viene creata nessuna attività.

La routine impara cosa ti interessa da ciò che apri, contrassegni con una stella o archivi senza leggere, oltre che da **Altri così** e **Meno così** su ogni elemento selezionato. Gli argomenti che usa per scegliere sono sulla scheda della routine, in **Più su** e **Meno su**. Tocca × per rimuoverne uno oppure aggiungi i tuoi. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una sola domanda breve, con un limite giornaliero per contenere i costi. **Cambia quando** imposta l’orario. Se modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue parole.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nel canale che usi di solito per parlarci, come la chat WhatsApp o il thread email, nella lingua della persona. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni quel giorno, non viene creata nessuna attività.

I compleanni provengono dai tuoi calendari (gli eventi compleanno di Google e il calendario Compleanni, letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in autonomia e da un campo data chiamato Birthday nel profilo di una persona in Graph. Se nessuno di questi contiene ancora un compleanno, il risultato mostra **Non hai ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: quando Compleanni è attivo, un’attività propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre finché non vengono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Mostra quanti ne ha trovati e quali corrispondono alle persone in Graph in base al nome e al cognome. I nomi associati a più di una persona vengono ignorati e indicati nell’elenco.

Solo **Salva** li conserva nella pagina di ogni persona: il compleanno e la foto profilo Facebook, se la persona non ne ha già una. Il compleanno o la foto che imposti lì restano, e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non legge di nuovo la pagina da sola: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non è così, tocca **Accedi a Facebook** nell’attività e accedi. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti in Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver toccato Salva: per ognuno vengono aggiunti il nome e il compleanno, senza condividerli con una Fleet di lavoro. I nomi già presenti in Graph e quelli delle persone che hai eliminato definitivamente vengono ignorati. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Toccando **Annulla** nell’attività, quelle persone vengono rimosse tutte, anche dopo aver selezionato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e gli avvisi di rinnovo e raccoglie i tuoi abbonamenti in un’unica attività: il costo di ognuno, la prossima data di addebito e un avviso se termina un periodo di prova o aumenta il prezzo. Vengono elencati solo quelli identificati con certezza. Se non ne trova, non viene creata nessuna attività.

Per ognuno scegli **Tieni** o **Disdici**. Non ti verrà più chiesto di un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure prepara una bozza per chiederne la disdetta, che viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività se un periodo di prova o un rinnovo verrà addebitato entro 7 giorni.

Per farlo sul sito dell’abbonamento, ad esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tua approvazione: The Machine esegue l’operazione nel proprio browser, ma qualsiasi passaggio non richiesto esplicitamente resta in attesa della tua conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, solo quando c’è un motivo concreto. Sulla scheda scegli chi includere da un breve elenco di persone con cui scambi messaggi da mesi, in entrambe le direzioni, oppure tocca **Qualcun altro** per cercare in Graph chiunque altro per nome o indirizzo. Premi Invio per aggiungere il primo risultato; Esc per chiudere. I contatti di lavoro e i colleghi non vengono mostrati. Tocca × per rimuovere una persona.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. L’attività indica il motivo e include un breve messaggio preparato nel canale che usi di solito per parlarci, nella sua lingua. Viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata nessuna attività.

Invia al massimo due promemoria a settimana, uno per persona al mese e nessuno a chi hai sentito di recente. Se scegli **Non serve** su un promemoria, la routine aspetta più a lungo prima di proporti di contattare quella persona, e ogni volta aspetta ancora più a lungo.

Non invia mai notifiche e resta nella sfera personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (ciò che è arrivato nei tuoi account di lavoro o una promessa o un fatto che riguarda il lavoro) e prepara i messaggi fuori dalle conversazioni di lavoro, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, come «sotto i 300, entro 30 km, escludi “per pezzi di ricambio”». Ogni ricerca ha una routine separata, quindi aggiungila di nuovo per avviarne un’altra.

Ogni 3 ore apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole da escludere, usando semplice codice.

Ogni nuovo annuncio che supera i controlli viene aperto e la tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’anzianità dell’account. Le occasioni migliori vengono raccolte in un’unica attività, ognuna con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Quando l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le offerte migliori durano poco. Segna l’attività come completata e la prossima occasione ne avvia una nuova. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine limita l’impatto e i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA e una foto. Alla prima esecuzione controlla gli annunci più recenti e considera già visti tutti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra una verifica antirobot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera la verifica personalmente: alla prossima esecuzione la routine riprova a leggere la pagina. The Machine non accede mai al tuo posto, non risolve verifiche e non contatta i venditori, non fa offerte e non acquista.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o cambiare i filtri; **Cambia quando** permette di scegliere un’altra frequenza, come «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e nota cosa acquisti regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di riordinare, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al tuo posto.

La routine richiede almeno tre ordini dello stesso prodotto a intervalli regolari: un acquisto singolo o un intervallo insolito non genera un’attività. Per ora legge gli ordini dei negozi che usano Shopify. La tua IA legge solo le nuove email con gli ordini di quei negozi, con una domanda breve per ogni esecuzione. Queste attività non inviano mai notifiche e il nuovo ordine chiude l’attività aperta.

**Unire i puntini** legge ogni settimana i tuoi thread recenti uno accanto all’altro, cercando situazioni lavorative che emergono solo mettendo insieme thread diversi. Per esempio, tre clienti segnalano lo stesso bug e in un altro thread c’è la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi collegati e una bozza o un piano pronto. Lavoro e sfera personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività ne copre già il contenuto, non viene creata nessuna attività. I thread già collegati non vengono collegati di nuovo. Se in una settimana non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi ogni settimana pone alla tua IA solo qualche breve domanda. **Esegui ora** avvia la routine subito. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana le nuove email con quelle più vecchie nella stessa casella di posta. Non è ancora disponibile per tutti: appare in Modelli solo sulle Machine su cui è stata attivata. Una funzionalità che hai lanciato potrebbe superare un’obiezione di un acquirente, una raccomandazione potrebbe soddisfare una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un’ipotesi non più valida.

Un’attività spiega chiaramente cosa è cambiato e rispetto a cosa, ad esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava», e include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. I messaggi di aggiornamento, gli anniversari, le newsletter e le notizie senza cambiamenti non generano attività. **Non serve** esclude il thread precedente, anche se arriva un altro aggiornamento. La routine controlla un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare una corrispondenza. Tocca **Ferma** per interrompere i controlli.

**Scoperte** cerca ogni settimana sul web informazioni che potrebbero cambiare il tuo modo di agire: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto, uno strumento migliore per un problema presente nelle tue attività. La ricerca si basa sui tuoi progetti, sulle attività lasciate aperte per giorni, su ciò che ha imparato su di te e sui tuoi interessi del riepilogo. È normale non trovare nulla: in quel caso non viene creata nessuna attività.

La sfera personale e il lavoro vengono analizzati separatamente e ogni scoperta genera un’attività discreta nell’ambito corrispondente, con una breve spiegazione e link alle fonti. La routine non cerca mai due volte la stessa cosa nella stessa settimana e non ti mostra mai due volte la stessa pagina. Se scegli **Non serve** e spieghi il motivo, la ricerca si adatta; due scoperte sullo stesso argomento la interrompono. **Fallo** su una scoperta permette solo di leggere e preparare una bozza: per iscriversi o inviare qualcosa, serve la tua approvazione.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del tuo riepilogo e l’anno corrente o quello successivo, ad esempio «finanziamento per l’innovazione per piccole aziende software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Se modifichi le parole, cambiano i temi cercati, ma la routine continua a usare il proprio codice e le modifiche non cambiano mai le informazioni che una ricerca può inviare.

Le ricerche usano il servizio di ricerca web già disponibile sulla tua Machine. Ogni esecuzione ha un limite al numero di ricerche e all’uso dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni del modello, usa il proprio codice senza consumare il tuo piano IA (Pulizia spam elenca prima con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una sola domanda breve solo se ce ne sono; Restare in contatto chiede informazioni solo sulle una o due persone selezionate). Cambiare il nome non modifica questo comportamento. Se modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue parole.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, la routine mostra il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che serve, come i tuoi messaggi, le riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato mostra **Pronta**, **Niente di nuovo** (con il motivo) oppure **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza un risultato conta come non riuscita, non come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano né modificano nulla. Aprono le pagine trovate tra i contenuti letti, nei risultati di ricerca, agli indirizzi delle pagine e sui siti noti, mai un indirizzo creato apposta per trasmettere ciò che hanno letto. Solo un modello può modificare la posta, e solo ciò che confermi nella relativa attività.

Quando il compito di una routine prevede di pubblicare o inviare un messaggio, la routine fa tutto il necessario fino a quel passaggio e mostra la bozza, ad esempio **Pubblicheresti su X:**. Dopo un’esecuzione vera, la bozza diventa un’attività da approvare; una prova mostra solo la bozza.

Il nome indica di cosa si occupa e dove va il contenuto. **Dalla tua routine** sotto il nome apre la routine. Il pulsante indica il passaggio, ad esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al tuo posto, il pulsante nel risultato apre la pagina in cui puoi farlo.

L’attività viene creata nell’ambito dell’account da cui verrà inviata, ad esempio Lavoro per l’account X della tua azienda, quindi non ti chiederà mai di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine: vengono lette integralmente solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non invia messaggi e non modifica nulla per conto della routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve; tocca **Mostra altro** o il risultato per aprirlo.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine potrebbe scrivere una procedura per le operazioni di lettura sempre uguali, come quali email o modifiche di GitHub controllare. Le esecuzioni successive iniziano da lì usando semplice codice; l’IA seleziona solo ciò che conta e lo riassume, consumando meno token. La procedura si limita a leggere; se smette di funzionare, la routine legge da sola e la corregge. La procedura appare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, solo quella più recente. Ogni data viene elaborata una sola volta, anche dopo il riavvio.

Le routine vengono eseguite una alla volta e aspettano quando il piano IA ha poco utilizzo disponibile, come per tutti i processi in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni programmate; il risultato appare sulla scheda quando è pronto. Se un’esecuzione si blocca o non può avviarsi quel giorno, viene segnalata come non riuscita e la routine ci riprova all’esecuzione successiva.

## Modifica o interrompi

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e il compito; la frequenza e i risultati precedenti restano invariati. **Cambia quando** imposta una nuova frequenza con parole tue, come «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**; su computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine non cambia finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, sotto le tue routine; le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Interrompine una per aggiungerne un’altra.

Quando scegli **Chiedi modifiche** sull’attività di una routine, oppure scrivi nella sua chat, e il tuo messaggio riguarda tutte le esecuzioni, come «non usare mai emoji», l’attività mostra **Cambia anche la routine**, sia nell’attività sia nella chat, sotto la risposta. Indica cosa cambierà nelle istruzioni della routine, che si aggiorna solo quando tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la correzione riguarda solo la bozza, non viene proposta nessuna modifica.

## Avanzate: passaggi di script

Non serve scrivere script: spiega con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Per chi vuole più controllo, una routine può anche eseguire comandi personalizzati sulla tua Machine: nel menu ⋯ scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo quando la routine ne contiene. **Recupera dati** esegue prima un comando nella sua cartella, o nella cartella home se il campo è vuoto, per un massimo di tanti secondi quanti ne hai indicati. L’output viene passato all’esecuzione. Se non inserisci istruzioni, l’output diventa il risultato.

Dopo due esecuzioni fallite nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella oppure se non è accessibile, o se manca una pagina di ricerca. In tal caso te lo segnala una volta e aspetta. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Una routine che hai messo in pausa resta in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e **Niente di nuovo** non sospendono una routine. **Provalo** non conta tra le due esecuzioni non riuscite.

**Verifica** riceve come input il risultato dopo l’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito dal controllo. Anche un comando Recupera dati non riuscito mostra lo stesso risultato.

Ogni comando deve stare su una sola riga e viene eseguito senza shell: niente pipe o variabili. I passaggi di script sono definiti da te e solo nella tua dashboard. Anche le prove e **Provalo** eseguono Recupera dati e lo indicano; non inviano né salvano comunque nulla. Una routine non invia mai nulla, quindi i passaggi di script devono limitarsi a leggere.

## Dalle tue attività di OpenClaw

Se prima avevi creato attività programmate in OpenClaw, la tua Machine le legge, senza modificarle, e propone quelle adatte come routine, sotto **Suggerito**. Ognuna è stata eseguita una volta, quindi puoi vedere un risultato reale.

Mantiene le tue correzioni all’attività ed esclude ciò che ha inviato o pubblicato. Se un’attività eseguiva uno script o leggeva ciò che uno script aveva raccolto, lo include come Recupera dati. **Aggiungi** la trasforma in una routine; **No, grazie** evita che ti venga proposta di nuovo. Se un’attività ti ricordava di fare qualcosa, la trovi invece tra le offerte di attività ricorrenti, nella sezione Attività.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per modificarlo come qualsiasi routine. **Esegui di nuovo** la esegue subito con le istruzioni attuali per ottenere risultati più recenti, ad esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa alla volta. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo quando tocchi **Disattiva**; puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## Dai tuoi comportamenti

Anche senza OpenClaw, la tua Machine nota le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**. Cerca:

- la stessa richiesta almeno tre volte di seguito, come «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii con regolarità, come un resoconto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, come le email della scuola e delle attività extrascolastiche al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, ad esempio «Richiesto 4 volte di seguito» oppure «Inoltrate 6 email a Sam in 3 settimane», e viene eseguito una volta per mostrarti un risultato reale. Può trattarsi del riepilogo del team, di una nota preparatoria per una riunione settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: un riepilogo di notizie, ad esempio, riguarda solo le newsletter che ricevi tu, mai una generica. Se non trova nulla di adatto, non ci sono suggerimenti.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza notifiche. **No, grazie** evita che il suggerimento ricompaia. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, quindi lavoro e sfera personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che chiudi regolarmente viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
