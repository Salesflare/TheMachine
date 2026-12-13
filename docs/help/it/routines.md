---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola con una certa frequenza, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 14a9ab1cb7cf756e
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, fammi un riepilogo delle trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario è quello impostato sulla tua Machine. La prima esecuzione le assegna un nome breve.

Prima di attivarla, **Aggiungi** esegue una prova, così puoi vedere il risultato. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva e la fa girare con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, sotto **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le parole usate, come per qualsiasi routine, e **Modifica** permette di cambiarle o modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività appare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, nel corso di una settimana, hai spostato manualmente almeno 5 email nello spam. **Attiva** la aggiunge come farebbe qui **Aggiungi**. Se tocchi **No, grazie**, non verrà proposta di nuovo. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. La disiscrizione usa il link con un clic della mailing list oppure invia un’email di disiscrizione dal tuo indirizzo, se è attiva la possibilità di inviare email. Altrimenti, la tua Machine si disiscrive dalla pagina della lista usando il proprio browser. Se la pagina richiede l’accesso, un captcha o una scelta, dovrai occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare di ricevere attività da una lista, ma continuare a ricevere le sue email? Scrivi «Da questa lista non serve creare attività» nella chat di una delle sue email.

Le ricevute, gli ordini e gli avvisi di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte. Non ti verrà mai proposta la disiscrizione dal gruppo. Se il mittente non ha un’opzione per disiscriversi, nella riga appare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta le email indesiderate nella cartella Posta indesiderata, mentre Gmail le contrassegna come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Le nuove email indesiderate si aggiungono alla stessa attività finché è aperta.

Con Gmail collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** apre un link per contrassegnare l’email come spam in Gmail e la tua Machine memorizza il mittente come spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è considerato sconosciuto se non gli hai mai scritto. Un «Re:» viene considerato una conversazione solo in una discussione a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente che hai contrassegnato come **Non è spam** in quella casella di posta. Se nella casella arriva di nuovo un’email da un mittente che avevi contrassegnato come spam, nell’attività successiva apparirà **Già segnato come spam**, con **Spam** già selezionato. Ti basta confermare con un tocco.

**Spam** sposta solo quella email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da zero. Le email che hai spostato manualmente nello spam aiutano anche a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam le immagini dal web non vengono caricate, così il mittente non può sapere che hai aperto l’email.

Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già deciso. Se in un giorno non ci sono newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona una volta al giorno, in un’unica attività, le poche parti delle newsletter che vale la pena leggere. Per ognuna spiega brevemente perché è rilevante per te. Tocca una parte per leggere l’email oppure scegli **Apri nella tua posta**. Include solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è niente di interessante, non viene creata un’attività.

Impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e da **Altri così** e **Meno così** per ogni contenuto selezionato. Gli argomenti usati per scegliere i contenuti si trovano nella scheda della routine, sotto **Più su** e **Meno su**. Tocca × per rimuovere un argomento o aggiungine uno. Gli argomenti tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Per ogni nuova newsletter legge solo il mittente, l’oggetto e l’inizio del messaggio, poi pone alla tua IA una sola domanda breve, entro un limite giornaliero, per contenere i costi. **Cambia quando** permette di impostare l’orario. Dopo che hai modificato il testo, la routine funziona come qualsiasi altra e segue le tue istruzioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni quel giorno: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nella lingua della persona, nella chat o nella conversazione email che usi di solito, per esempio nella chat WhatsApp o nella tua discussione email. Il messaggio parte solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata un’attività.

I compleanni vengono cercati nei tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), nei tuoi contatti Google su una Machine ospitata in autonomia e in un campo data chiamato Birthday di una persona nel Graph. Se non trova ancora nessun compleanno, il risultato mostra **Ancora nessuna informazione sui compleanni** e spiega come aggiungerla.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e la tua Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ogni amico. Indica quanti compleanni ha trovato e quali persone corrispondono a contatti nel tuo Graph, confrontando nome e cognome. Se più persone hanno lo stesso nome, vengono ignorate e indicate nell’elenco.

Solo **Salva** li aggiunge, nella pagina di ogni persona: il compleanno e, se la persona non ha ancora una foto, la sua immagine del profilo Facebook. Il compleanno o la foto che imposti lì restano invariati; una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. Se non hai effettuato l’accesso, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. La tua Machine non accede mai al posto tuo.

Le persone che non sono presenti nel tuo Graph vengono conteggiate e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte in una volta, anche dopo aver toccato Salva. Per ciascuna vengono aggiunti il nome e il compleanno, senza condividerli con una Fleet di lavoro. Se il nome è già presente nel tuo Graph o apparteneva a una persona che hai eliminato definitivamente, la persona viene ignorata. I promemoria dei compleanni continuano ad arrivare solo per le persone a cui scrivi.

Con **Annulla** nell’attività, puoi rimuovere esattamente quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e gli avvisi di rinnovo, poi raccoglie tutti i tuoi abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso se una prova sta per scadere o il prezzo sta per aumentare. Elenca solo gli abbonamenti che riesce a identificare con certezza. Se non trova nulla, non viene creata un’attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo se scegli di tenerlo, a meno che il prezzo non cambi. **Disdici** apre la pagina per annullare l’abbonamento oppure prepara una bozza in cui chiedi di annullarlo. La bozza viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività se una prova o un rinnovo verrà addebitato entro 7 giorni.

Per completare l’operazione sul sito, ad esempio passare a un piano gratuito, chiedi nell’attività tramite la chat. La richiesta vale come autorizzazione: la tua Machine la esegue nel proprio browser, ma prima di fare qualsiasi cosa che vada oltre la tua richiesta ti chiederà conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, ma solo quando c’è un motivo concreto. Nella scheda scegli chi includere da un breve elenco di persone con cui scrivi direttamente, in entrambe le direzioni, da alcuni mesi. Tocca × per rimuovere una persona.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. Viene creata un’unica attività con il motivo e un breve messaggio nella lingua della persona, preparato nella chat che usi di solito. Il messaggio parte solo quando lo invii tu. Se non c’è niente da dire, non viene creata un’attività.

La routine invia al massimo due promemoria a settimana e uno al mese per persona. Non ne invia a chi ha sentito di recente. Se tocchi **Non serve** su un promemoria, passerà più tempo prima che ne arrivi un altro per quella persona. Ogni volta, l’attesa aumenta.

Non invia mai notifiche e resta personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai su contenuti di lavoro (ciò che arriva ai tuoi account di lavoro o una promessa o un fatto sul lavoro) e, se possibile, prepara i messaggi in una conversazione personale.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, niente “per ricambi”». Ogni ricerca ha una sua routine, quindi aggiungila di nuovo per la ricerca successiva.

Ogni 3 ore apre la ricerca nel browser della tua Machine e cerca gli annunci che non ha ancora visto. Per prima cosa controlla prezzo, distanza e parole da escludere, usando codice semplice.

Apre ogni nuovo annuncio che supera i filtri. La tua IA ne valuta lo stato dalle foto e dalla descrizione, e valuta il venditore dalle recensioni, dal punteggio e dall’anzianità dell’account. Gli annunci più interessanti vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della tua Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni spariscono in fretta. Quando contrassegni l’attività come completata, la prossima occasione crea una nuova attività. Se un controllo non trova niente di interessante, non cambia nulla.

La routine è pensata per essere leggera e rispettosa: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo pone alla tua IA una sola domanda breve e include una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo antirobot o blocca la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser della tua Machine. Accedi o supera il controllo tu stesso: la lettura riprenderà alla prossima esecuzione. La tua Machine non accede mai al posto tuo e non supera i controlli per te. Non contatta mai i venditori, non fa offerte e non acquista.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. **Cambia quando** permette di scegliere un’altra frequenza, ad esempio «ogni 6 ore».

**Riordini** legge le conferme degli ordini dei negozi online nella tua posta e individua i prodotti che compri più volte, come caffè, cibo per animali o vitamine. Quando è probabile che tu debba riordinarne uno, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se la tua Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla e paga sul sito del negozio. La tua Machine non acquista mai nulla per te.

Servono almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto una tantum o un intervallo insolito non crea un’attività. Al momento, la routine legge i negozi che usano Shopify. Per ogni esecuzione, la tua IA legge le nuove email sugli ordini di quei negozi con una sola domanda breve. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso prodotto chiude l’attività aperta.

**Unire i puntini** legge una volta a settimana e affianca le tue conversazioni recenti, cercando attività che emergono solo collegando discussioni diverse. Per esempio, tre clienti segnalano lo stesso bug e un’altra conversazione contiene la soluzione, oppure un impegno di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi che collega e include una bozza o un piano già pronto. Lavoro e personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o l’argomento è già coperto da un’attività, non viene creata un’attività. Le conversazioni già collegate non vengono collegate di nuovo. Se non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni conversazione una sola volta e la rilegge solo quando arriva un nuovo messaggio, quindi in una settimana la tua IA elabora solo alcune domande brevi. **Esegui ora** la avvia subito. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

**Scoperte** cerca sul web, una volta a settimana, informazioni che potrebbero cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti al tuo lavoro, una norma che riguarda un progetto, uno strumento migliore per un problema segnalato nelle tue attività. Si basa sui tuoi progetti, sulle attività lasciate aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. È normale che non trovi niente: in quel caso non viene creata un’attività.

Lavoro e personale vengono esaminati separatamente. Ogni scoperta diventa un’attività non invasiva nell’area corrispondente, con una breve spiegazione e i link alle fonti. La routine non cerca mai due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Se tocchi **Non serve** e aggiungi un motivo, la ricerca si adatta. Se indichi due volte lo stesso argomento, smette di cercarlo. **Fallo** su una scoperta avvia solo una lettura e prepara una bozza: per iscriversi o inviare qualcosa serve la tua autorizzazione.

Le ricerche inviano solo parole semplici in inglese, parole prese dagli argomenti del tuo riepilogo e l’anno corrente o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi influenzano le ricerche, ma la routine continua a funzionare con il proprio codice e non cambiano mai ciò che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca web già disponibile sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA, e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni originali, funziona con il proprio codice e non usa il tuo piano IA. Per esempio, Pulizia spam elenca prima in codice le nuove email di mittenti sconosciuti e pone alla tua IA una sola domanda breve solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi le istruzioni, la routine funziona come qualsiasi altra e segue le tue parole.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, ricevi il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario previsto, la tua Machine legge ciò che le serve, come messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con una spiegazione) oppure **Non ha funzionato** (con una spiegazione). Un’esecuzione che termina senza risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate nei contenuti letti o in una ricerca, usando indirizzi semplici e siti conosciuti, mai un indirizzo inventato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo che hai confermato nell’attività.

Quando il lavoro di una routine prevede di pubblicare o inviare un messaggio, la routine esegue tutti i passaggi fino a quello finale e mostra una bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione effettiva, la bozza appare in un’attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica di cosa si occupa la routine e dove porta il risultato. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante descrive il passaggio, ad esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se la tua Machine non può pubblicare al posto tuo, il pulsante apre la pagina dove puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda. Non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine. Vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono compressi in un’anteprima breve. Tocca **Mostra altro** o il risultato per aprirlo.

Ogni esecuzione tiene conto del risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare da sola una procedura per le letture che si ripetono sempre allo stesso modo, ad esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive iniziano da quella procedura, scritta in codice semplice. L’IA seleziona solo ciò che conta e lo elabora usando meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione procede autonomamente e la corregge. La trovi sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: ne viene eseguita una sola, la più recente. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e attendono quando l’utilizzo del tuo piano IA è basso, come tutte le attività in background. **Esegui ora** avvia subito la routine. Il risultato appare nella scheda quando è pronto.

## Modifica o interrompi una routine

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, senza modificare la frequenza o i risultati ottenuti finora. **Cambia quando** permette di scegliere una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni hanno **Salva** e **Annulla**. Su un computer, anche Esc o un clic fuori dal menu annulla le modifiche.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine non cambia finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** nella scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Quando tocchi **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, se la tua nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. La trovi nell’attività e nella sua chat, sotto la risposta. Ti mostra le modifiche alle istruzioni della routine, che cambierà solo quando tocchi **Cambiala**. **Lasciala così** mantiene le impostazioni attuali. Se vuoi correggere solo quella bozza, non viene proposta nessuna modifica alla routine.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare la routine e la tua Machine si occupa del resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando nella sua cartella, o nella tua cartella principale se il campo è vuoto, per il numero di secondi indicato, fino a un massimo. L’output viene passato all’esecuzione, che lo elabora. Se non aggiungi istruzioni, l’output diventa il risultato.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio della verifica. Lo stesso vale se non riesce il comando di Recupera dati.

I comandi devono stare su una sola riga e vengono eseguiti senza shell: niente pipe o variabili. I passaggi di script sono definiti da te e impostati solo sulla tua dashboard. Anche un’esecuzione di prova o **Provalo** esegue Recupera dati e lo segnala, ma non invia né conserva nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza mai modificarli, e propone come routine quelli adatti, sotto **Suggerito**. Ogni job viene eseguito una volta, così puoi vedere un risultato reale.

La routine mantiene le tue correzioni al job ed esclude ciò che il job ha inviato o pubblicato. Se il job eseguiva uno script o leggeva i dati raccolti da uno script, li aggiunge come Recupera dati. **Aggiungi** lo trasforma in una routine. **No, grazie** impedisce che il job venga proposto di nuovo. Un job che ti ricordava di fare qualcosa viene invece proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per modificarlo come qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere i risultati più recenti, ad esempio dopo un fine settimana tranquillo. Legge soltanto, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a ciò che fai

La tua Machine nota anche le attività che svolgi con una certa frequenza e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta, ripetuta almeno tre volte di seguito, per esempio «fammi un riepilogo dei ticket di assistenza aperti» ogni lunedì;
- un’email che invii con regolarità, come un resoconto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le email della scuola e delle attività extrascolastiche che inoltri al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’autorizzazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha notato, per esempio «Richiesto 4 volte di seguito» oppure «6 email inoltrate a Sam in 3 settimane», e viene eseguito una volta, così puoi vedere un risultato reale. Può essere un riepilogo del team, un briefing prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Suggerisce solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo delle notizie si basa solo sulle tue newsletter, mai su contenuti generici. Se non trova niente di adatto, non viene creato alcun suggerimento.

La ricerca avviene al massimo una volta al giorno e viene aggiunto al massimo un nuovo suggerimento a settimana, senza notifiche. **No, grazie** impedisce che il suggerimento venga riproposto. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, quindi Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono fermate».
