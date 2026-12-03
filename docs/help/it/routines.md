---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola a intervalli regolari, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 15a344985cbd3f80
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non specifichi un orario, la routine viene eseguita alle 8:00. L’orario fa riferimento a quello della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi, **Aggiungi** la attiva e la fa seguire il suo ritmo, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, nella sezione **Modelli**, tocca **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Abbonamenti e prove una volta al mese). La sua scheda mostra le istruzioni, come per qualsiasi routine; **Modifica** permette di cambiarle o di modificarne il nome.

Quando ricevi molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le tue attività compare un messaggio con il numero di newsletter ricevute e cosa farebbe la routine, insieme alle opzioni **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, nel corso di una settimana, sposti manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge proprio come **Aggiungi** qui. Se scegli **No, grazie**, non verrà più proposta. Non verrà più proposta nemmeno un’altra volta una routine modello che avevi già attivato in passato.

**Pulizia newsletter** crea un’attività per ogni area (lavoro e personale) con le newsletter ricevute nell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link di disiscrizione con un clic presente nella newsletter, oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine effettua la disiscrizione dalla pagina della mailing list nel proprio browser. Se devi accedere, completare un captcha o scegliere un’opzione, devi farlo tu: nella riga trovi il motivo e **Apri la pagina di disiscrizione**.

Se vuoi solo evitare che le email di una mailing list creino attività, ma continuare a riceverle, scrivi «Le email di questa lista non devono creare attività» nella chat di una di quelle email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email inviate a un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte. Non verrà mai effettuata la disiscrizione dal gruppo. Se il mittente non offre un modo per disiscriversi, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email di mittenti sconosciuti che sembrano spam. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo contrassegna come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non può spostare le email nella cartella spam. In questo caso, **Spam** mostra un link per contrassegnare l’email come spam in Gmail e The Machine ricorda che quel mittente è spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» indica una conversazione solo se hai scritto tu in quella discussione. Le email inviate a un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente per cui hai scelto **Non è spam** in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella di posta, riesce a inviare di nuovo un’email a quella casella, comparirà nell’attività successiva con l’etichetta **Già segnato come spam** e l’opzione **Spam** già selezionata. Ti basta confermare con un tocco.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email inviate tramite un gruppo o una mailing list vengono valutate da zero ogni volta. Le email che hai spostato manualmente nella cartella spam aiutano anche a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività. Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Da Pulizia spam, le immagini esterne non vengono caricate, così il mittente non può sapere che hai aperto l’email. Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già deciso. Se in un giorno non ricevi newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare con tutti i mittenti, l’attività indica che è completa e mostra **Segna come fatto**.

**Riepilogo giornaliero** seleziona le poche newsletter che meritano il tuo tempo e le raccoglie in un’unica attività al giorno. Per ciascuna spiega in una riga perché è importante per te. Tocca una newsletter per leggerla oppure usa **Apri nella tua posta**. Vengono considerate solo le newsletter, mai le email di persone, le ricevute o le email di mittenti da cui ti sei disiscritto, e mai quelle che hai già letto. Se non c’è niente di interessante, non viene creata un’attività.

La routine impara cosa ti interessa in base a ciò che apri, aggiungi a Speciali o archivi come non letto, e alle opzioni **Altri così** e **Meno così** disponibili per ogni proposta. Gli argomenti selezionati compaiono nella scheda della routine, sotto **Più su** e **Meno su**. Tocca × per rimuovere un argomento o aggiungine uno tu. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non viene mai inviata una notifica.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone una breve domanda alla tua IA su quelle informazioni. C’è un limite giornaliero, per contenere i costi. Con **Cambia quando** puoi impostare l’orario. Se modifichi le istruzioni, la routine viene eseguita come qualsiasi altra routine, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel posto in cui di solito parli con quella persona, ad esempio nella sua chat di WhatsApp o nella vostra conversazione email, e nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata un’attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in autonomia e da un campo data chiamato Birthday associato a una persona nel Graph. Se non è ancora stato trovato alcun compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre finché non sono stati caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti compleanni ha trovato e quali persone corrispondono a nomi e cognomi nel tuo Graph. Se più persone hanno lo stesso nome, vengono escluse e indicate nell’elenco.

Solo **Salva** li aggiunge, nella pagina di ogni persona: salva il compleanno e, se la persona non ha già una foto, la sua immagine del profilo Facebook. Un compleanno o una foto che imposti lì restano salvati, e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non legge più la pagina da sola: per farlo, tocca **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. Se non lo hai fatto, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al posto tuo.

Il numero di amici che non corrispondono a nessuno nel tuo Graph viene mostrato insieme ad alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver toccato Salva: per ciascuno vengono aggiunti il nome e il compleanno, senza condividerli con una Fleet di lavoro. Un nome già presente nel tuo Graph, o appartenuto a una persona che hai eliminato definitivamente, viene ignorato. I promemoria di compleanno continuano a essere creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività vengono rimossi proprio quei contatti, anche dopo **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e le notifiche di rinnovo, e raccoglie gli abbonamenti in un’unica attività. Per ciascuno indica il costo, la data del prossimo addebito e se una prova sta per terminare o il prezzo sta per aumentare. Vengono elencati solo quelli che la routine riesce a identificare con certezza. Se non trova nulla, non viene creata un’attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Un abbonamento che decidi di tenere non verrà più proposto, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure prepara una bozza per chiedere di annullarlo, che viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività se una prova o un rinnovo viene addebitato entro 7 giorni.

Per completare l’operazione sul sito, ad esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La tua richiesta vale come autorizzazione: The Machine esegue l’operazione nel proprio browser, ma aspetta la tua conferma prima di fare qualsiasi cosa che vada oltre la richiesta (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con qualcuno a cui tieni, ma solo quando c’è un motivo concreto. Nella scheda della routine, scegli le persone da includere da un breve elenco di quelle con cui comunichi direttamente da mesi, in entrambe le direzioni. Tocca × per rimuovere una persona.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima volta che vi siete sentiti e c’è qualcosa di specifico da dire: una notizia che ha condiviso, anche nel riepilogo della sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. La routine crea un’unica attività con il motivo e un breve messaggio già scritto nel posto in cui di solito parli con quella persona, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non c’è niente da dire, non viene creata un’attività.

La routine invia al massimo due promemoria a settimana, uno per persona al mese, e nessuno alle persone con cui ti sei sentito di recente. Se scegli **Non serve** per un promemoria, la routine aspetterà più a lungo prima di ricontattarti per quella persona. Ogni volta aspetterà più a lungo.

La routine non invia mai notifiche e resta personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (ciò che arriva ai tuoi account di lavoro, o una promessa o un fatto sul lavoro) e, quando possibile, prepara i messaggi in una conversazione non lavorativa.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi altri filtri a parole tue, ad esempio «sotto i 300, entro 30 km, senza “da riparare”». Ogni ricerca ha una routine a sé, quindi aggiungila di nuovo per la ricerca successiva.

Ogni 3 ore, la routine apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole da escludere, senza usare l’IA.

Apre ogni nuovo annuncio che supera i filtri e la tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, ciascuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il numero aumenta e ricevi una nuova notifica, perché le offerte migliori spariscono in fretta. Quando segni l’attività come completata, la prossima occasione crea una nuova attività. Se in un’esecuzione non viene trovato niente di interessante, non cambia nulla.

La routine opera con attenzione e a basso costo: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione, con una pausa tra un annuncio e l’altro, e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Per ogni controllo, la tua IA riceve una breve domanda e una foto. Alla prima esecuzione controlla i pochi annunci più recenti e considera già visti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo anti-robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o completa il controllo da lì; la routine riproverà alla prossima esecuzione. The Machine non accede mai al posto tuo né risolve i controlli, e non contatta mai i venditori, non fa offerte e non acquista.

Con **Modifica ricerca** nella scheda della routine puoi cambiare indirizzo o filtri. Con **Cambia quando** puoi impostare un altro intervallo, ad esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e nota cosa acquisti regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che un prodotto stia per finire, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto. **Apri nel negozio** ti porta alla pagina del prodotto, dove puoi acquistarlo tu. Non viene acquistato nulla al posto tuo.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto singolo o un intervallo insolito non crea un’attività. Per ora legge i negozi che usano Shopify. Per ogni esecuzione, la tua IA legge solo le nuove email d’ordine di quei negozi e riceve un’unica breve domanda. Queste attività non inviano mai notifiche. Se ordini di nuovo il prodotto, l’attività aperta viene chiusa.

Finché la routine di un modello mantiene le istruzioni originali, viene eseguita con il proprio codice, senza usare il tuo piano IA (Pulizia spam elenca prima, con il codice, le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova; Restare in contatto chiede informazioni solo su una o due persone selezionate). Anche con un nuovo nome, continua a funzionare così. Se modifichi le istruzioni, viene eseguita come qualsiasi altra routine, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, la routine mostra il risultato e al massimo una bozza, non un’attività per ogni persona. In **Modifica**, tocca **Torna al modello** per ripristinare le istruzioni originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò di cui ha bisogno, come messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) oppure **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza risultato viene considerata non riuscita, mai completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, indirizzi di pagine semplici e siti noti. Non aprono mai un indirizzo creato apposta per trasmettere ciò che hanno letto. Solo un modello può modificare la posta, e solo in base a ciò che confermi nella relativa attività.

Se il compito della routine prevede di pubblicare un post o inviare un messaggio, la routine esegue tutti i passaggi fino a quello finale e mostra la bozza, ad esempio **Pubblicheresti su X:**. Dopo un’esecuzione effettiva, la bozza diventa un’attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. Tocca **Dalla tua routine** sotto il nome per aprire la routine. Il pulsante indica il passaggio, ad esempio **Prepara il post**: prepara il post, ma non lo pubblica. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina da cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà inviata, ad esempio Lavoro per l’account X della tua azienda, così non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine: vengono lette per intero solo quelle pertinenti. Nel risultato sono indicate sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Tocca **Mostra altro** o l’anteprima per aprire il risultato completo.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scrivere una ricetta per le operazioni di lettura che si ripetono ogni volta, come quali email o modifiche di GitHub controllare. Nelle esecuzioni successive, la ricetta esegue prima quei controlli con il codice. Poi l’IA seleziona ciò che conta e lo riassume, usando meno token. La ricetta si limita a leggere. Se smette di funzionare, la routine esegue la lettura da sola e la sistema. La ricetta compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non vengono accumulate: viene eseguita una sola volta, quella più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e aspettano quando l’utilizzo del tuo piano IA è basso, come tutti i processi in background. **Esegui ora** avvia subito la routine. Il risultato compare sulla scheda quando è pronto.

## Modifica o interrompi

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni; l’orario e i risultati ottenuti finora restano invariati. **Cambia quando** imposta un nuovo intervallo scritto a parole tue, ad esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Su un computer, puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se in un’attività della routine tocchi **Chiedi modifiche**, o scrivi nella chat della routine, e la tua nota riguarda tutte le esecuzioni, ad esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Viene mostrato cosa cambierà nelle istruzioni della routine, che cambiano solo se tocchi **Cambiala**. **Lasciala così** mantiene tutto com’è. Se chiedi di modificare solo quella bozza, non viene proposta alcuna modifica alla routine.

## Avanzate: passaggi di script

Non serve scrivere uno script: descrivi con parole tue cosa deve fare la routine e la tua Machine penserà al resto.

Gli utenti esperti possono anche eseguire comandi personalizzati sulla propria Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne contiene già. **Recupera dati** esegue prima un comando, nella sua cartella (la cartella home se non ne specifichi una), per il numero di secondi indicato. L’output viene fornito alla routine perché possa elaborarlo. Se non hai specificato istruzioni, l’output viene mostrato come risultato.

**Verifica** riceve il risultato dopo l’esecuzione. Se il comando termina con un errore, la routine mostra **Non ha funzionato** insieme al messaggio restituito dalla verifica. Anche un comando Recupera dati che non riesce viene segnalato allo stesso modo.

Un comando deve stare su una sola riga ed essere eseguito senza shell: non puoi usare pipe o variabili. I passaggi di script sono personali e vengono impostati solo nel tuo pannello di controllo. Anche un’esecuzione di prova e un’esecuzione con **Provalo** eseguono Recupera dati e te lo segnalano; non inviano né salvano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job pianificati in OpenClaw, la tua Machine li legge (senza mai modificarli) e propone come routine, sotto **Suggerito**, quelli più adatti. Ogni job viene eseguito una volta, così puoi vedere un risultato reale.

La routine mantiene le correzioni che hai apportato al job ed esclude ciò che ha inviato o pubblicato. Se un job ha eseguito uno script, o ha letto dati raccolti da un job con script, li include come Recupera dati. **Aggiungi** crea una routine. **No, grazie** impedisce di riproporti quel job. Se un job ti ricordava di fare qualcosa, viene invece proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi altra routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo esegue subito con le istruzioni attuali, così puoi vedere risultati più recenti, ad esempio dopo un fine settimana tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## Da quello che fai

La tua Machine nota anche le attività lavorative che svolgi a intervalli regolari e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, come «riepiloga le richieste di assistenza aperte» ogni lunedì;
- un’email che invii a intervalli regolari, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti email che arrivano ogni settimana;
- un canale Slack molto attivo, in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, come le email della scuola e del club al tuo partner: un riepilogo settimanale gli evita di riceverle una per una;
- la stessa richiesta a cui rispondi a intervalli regolari, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, ad esempio «Richiesto 4 volte di seguito» o «Hai inoltrato 6 email a Sam in 3 settimane», ed è stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo del team, un breve aggiornamento prima di una riunione settimanale, un riepilogo del supporto o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività chiaramente utili e specifiche per te: ad esempio, un riepilogo di notizie riguarda solo le tue newsletter, mai le notizie generiche. Se non trova nulla di adatto, non viene mostrato alcun suggerimento.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** impedisce di riproporre quel suggerimento. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così gli account di lavoro e quelli personali non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi a intervalli regolari viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
