---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities
translated: 87fe1cee596fb9c3
---
## Creare una routine

Apri **Routine** nella barra laterale e descrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. Fa fede l’orologio della tua Machine. Alla prima esecuzione, la routine riceve un nome breve.

**Aggiungi** avvia prima un’esecuzione di prova, così puoi vedere il risultato prima di conservarla. Non viene inviato o salvato nulla. Poi **Aggiungi** la mantiene attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, **Aggiungi** sotto **Modelli** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30. Pulizia spam viene eseguita ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini una volta a settimana e Abbonamenti e prove una volta al mese. La scheda mostra le istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata, ovvero 25 o più in una settimana da almeno 5 mittenti, sopra le attività compare un messaggio che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente almeno 5 email nello spam. **Attiva** la aggiunge, come fa qui **Aggiungi**. Se tocchi **No, grazie**, non verrà proposta di nuovo. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter ricevute nell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, la routine usa il link per la disiscrizione con un clic della mailing list, oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della lista usando il proprio browser. Se la pagina richiede l’accesso, un captcha o di scegliere alcune opzioni, devi occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi evitare le attività per una lista, ma continuare a riceverne le email, scrivi «Da questa lista non deve derivare nessuna attività» nella chat di una delle sue email.

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte e non ti fanno mai disiscrivere dal gruppo. Se il mittente non offre una procedura di disiscrizione, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta le email nella cartella Posta indesiderata, mentre Gmail le segna come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato quando arrivi. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** mostra un link per segnarle come spam in Gmail e The Machine ricorda il mittente. Se non è collegato nessun account email, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. Un messaggio con «Re:» conta come conversazione solo in una discussione a cui hai partecipato scrivendo. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono conteggiate sotto il nome di chi le ha scritte, non sotto quello del gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente che hai segnato come **Non è spam**. Se un mittente che hai segnato come spam, nell’attività o nella posta, riesce a raggiungere di nuovo la tua casella, apparirà nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate da zero ogni volta. Anche le email che hai spostato tu nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam, invece, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già scelto. Se in un giorno non arrivano newsletter o spam, non viene creata nessuna attività. Queste attività non inviano mai notifiche.

Dopo aver deciso cosa fare per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come fatto**.

**Riepilogo giornaliero** seleziona una volta al giorno, in un’unica attività, le poche parti delle newsletter che meritano la tua attenzione. Per ognuna spiega in una riga perché ti interessa. Tocca una selezione per leggere l’email, oppure usa **Apri nella tua posta**. La routine considera solo le newsletter: non email personali, ricevute o email di mittenti da cui ti sei disiscritto. Esclude anche ciò che hai già letto. Se non trova nulla di interessante, non crea un’attività.

La routine impara cosa ti interessa in base a ciò che apri, contrassegni con una stella o archivi senza leggere, oltre che alle scelte **Altri così** e **Meno così** su ogni selezione. Gli argomenti che considera sono mostrati nella scheda della routine sotto **Più su** e **Meno su**. Rimuovi un argomento con × oppure aggiungine uno. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, entro un limite, per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le istruzioni, da quel momento la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi e con cui hai contatti regolari, come amici, familiari e persone a cui scrivi abitualmente. Ogni attività include un breve messaggio di auguri preparato nel canale che usi di solito per parlare con quella persona, per esempio la chat WhatsApp o la conversazione email, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non ci sono compleanni, non viene creata nessuna attività.

I compleanni vengono recuperati dai tuoi calendari: gli eventi di compleanno di Google e il calendario Compleanni, letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook. Vengono recuperati anche dai contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday nella scheda di una persona in Graph. Se non è ancora stato trovato nessun compleanno, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine la apre nel proprio browser, scorre la pagina finché non sono stati caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e quali corrispondono a persone in Graph in base al nome e al cognome. Se più persone hanno lo stesso nome, la routine le ignora e le elenca.

Solo **Salva** aggiunge le informazioni, nella scheda di ogni persona: il compleanno e la foto del profilo Facebook, se la persona non ha ancora una foto. Il compleanno o la foto che hai aggiunto tu non vengono modificati, e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non legge più i compleanni automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non l’ha fatto, tocca **Accedi a Facebook** nell’attività e accedi lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non effettua mai l’accesso al posto tuo.

Gli amici che non sono presenti in Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver toccato Salva. Ognuno avrà il proprio nome e compleanno e non verrà mai condiviso con una Fleet di lavoro. Vengono ignorate le persone con un nome già presente in Graph e quelle che avevi eliminato definitivamente. I promemoria dei compleanni continuano ad arrivare solo per le persone a cui scrivi.

**Annulla** nell’attività rimuove esattamente le persone aggiunte, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e le email di rinnovo e raccoglie gli abbonamenti in un’unica attività. Per ognuno indica il costo, la prossima data di addebito e segnala la fine di una prova o un aumento di prezzo. Elenca solo gli abbonamenti di cui è certa. Se non ne trova, non crea nessuna attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo cosa fare con un abbonamento che hai scelto di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure prepara una bozza con la richiesta di annullamento, che parte solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività quando una prova o un rinnovo sarà addebitato entro 7 giorni.

Per gestire l’abbonamento sul sito, per esempio passando a un piano gratuito, scrivilo nella chat dell’attività. La richiesta equivale al tuo consenso: The Machine la esegue nel proprio browser e aspetta la tua conferma per qualsiasi operazione che vada oltre la richiesta. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, ma solo quando c’è un motivo concreto. Nella scheda della routine, scegli chi includere da un breve elenco di persone con cui comunichi direttamente, in entrambe le direzioni, da mesi. Rimuovi una persona con ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che la persona ha condiviso, anche nel riepilogo della sua scheda, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una notizia riguarda una data futura, per esempio un trasloco il mese prossimo, la routine la controlla di nuovo subito dopo quella data, insieme ai messaggi più recenti. Crea un’unica attività che spiega il motivo e include un breve messaggio preparato nel canale che usi di solito per parlare con quella persona, nella sua lingua. Il messaggio parte solo quando lo invii tu. Se non c’è niente da dire, non viene creata nessuna attività.

La routine invia al massimo due promemoria a settimana, uno per persona al mese, e nessuno a chi hai sentito di recente. Se scegli **Non serve** per un promemoria, la routine aspetta più a lungo prima di proporti di nuovo quella persona. L’attesa aumenta ogni volta.

La routine non invia mai notifiche e resta personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai su attività lavorative, come ciò che arriva ai tuoi account di lavoro o una promessa o un fatto sul lavoro, e quando possibile prepara il messaggio in una conversazione personale.

**Occasioni di seconda mano** controlla le ricerche sui siti di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che ti interessano, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, no “per pezzi di ricambio”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la prossima.

Ogni 3 ore, la routine apre la ricerca nel browser di The Machine e individua gli annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole escluse, usando codice semplice.

Ogni nuovo annuncio che supera i filtri viene aperto. La tua IA ne valuta le condizioni dalla foto e dalla descrizione e valuta il venditore in base alle recensioni, al punteggio e all’età dell’account. Gli annunci migliori vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi annunci vengono aggiunti in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni migliori vanno a ruba. Quando segni l’attività come completata, il prossimo annuncio avvia una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è efficiente e non fa troppe richieste: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per volta con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così quelle successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo antirobot o impedisce la lettura, l’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera il controllo tu stesso: alla prossima esecuzione, la routine riproverà a leggere la pagina. The Machine non accede mai al posto tuo e non risolve i controlli. Non contatta mai i venditori, non fa offerte e non acquista.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. **Cambia quando** permette di impostare un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge nella tua posta le conferme degli ordini dei negozi online e individua i prodotti che acquisti più volte, come caffè, cibo per animali o vitamine. Quando è probabile che tu debba riacquistarne uno, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari, quindi non crea un’attività per un acquisto occasionale o una pausa insolita. Per ora legge gli ordini dei negozi che usano Shopify. A ogni esecuzione, la tua IA legge solo le nuove email con gli ordini di questi negozi e pone una breve domanda. Queste attività non inviano mai notifiche. Se ordini di nuovo il prodotto, l’attività aperta viene chiusa.

**Unire i puntini** legge una volta a settimana le conversazioni recenti, una accanto all’altra, per trovare attività che emergono solo mettendo insieme conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e in un’altra conversazione c’è la soluzione, oppure una data di famiglia coincide con una prenotazione.

La routine crea al massimo quattro attività a settimana, ognuna con i messaggi collegati e una bozza o un piano già pronti. Non unisce mai contenuti di lavoro e personali. Se il collegamento è debole, la data è già passata o un’attività già copre l’argomento, non crea un’attività. Le conversazioni già collegate in precedenza non vengono collegate di nuovo. Se in una settimana non trova niente di significativo, mostra **Niente di nuovo**.

Legge ogni conversazione una sola volta e la rilegge solo quando arriva un nuovo messaggio, quindi usa solo poche brevi richieste alla tua IA alla settimana. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

Finché una routine basata su un modello mantiene le istruzioni del modello, viene eseguita usando il proprio codice, senza consumare il tuo piano IA. Pulizia spam, per esempio, elenca prima con del codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova qualcuna. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il nome, queste impostazioni restano. Se modifichi le istruzioni, da quel momento la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Come funziona una routine

All’orario impostato, la tua Machine legge ciò che le serve, come i tuoi messaggi, gli incontri e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con il motivo oppure **Non ha funzionato** con il motivo. Un’esecuzione che termina senza un risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, pagine web, GitHub e siti come X nel browser. Non inviano, rispondono, pubblicano o modificano nulla. Aprono le pagine trovate in ciò che hanno letto o in una ricerca, usando indirizzi di pagine semplici e siti noti, mai un indirizzo inventato per trasmettere ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo la tua conferma nell’attività.

Quando una routine dovrebbe concludersi con un post o un messaggio, esegue tutti i passaggi precedenti e mostra la bozza, per esempio **Da pubblicare su X:**. Dopo un’esecuzione effettiva, la bozza viene mostrata come attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento della routine e dove apparirà il risultato. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante descrive il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non lo pubblica. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui partirà, per esempio Lavoro per l’account X della tua azienda, quindi non ti chiederà mai di spostarla.

Una routine può seguire le tue [skill](skills.md) attive, scelte in base a ciò che deve fare. Legge per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Tocca **Mostra altro** o il risultato per aprirlo.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scrivere per sé una procedura per le operazioni di lettura che si ripetono, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima usando codice semplice, poi l’IA seleziona ciò che conta e lo scrive, con meno token. La procedura si limita a leggere. Se smette di funzionare, la routine procede da sola e la corregge. La procedura compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita solo la più recente, una volta. Ogni data viene elaborata una sola volta, anche dopo il riavvio.

Le routine vengono eseguite una alla volta e attendono se l’utilizzo del tuo piano IA è basso, come tutti i processi in background. **Esegui ora** avvia subito la routine. Il risultato compare nella scheda quando è pronto.

## Modificare o interrompere una routine

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni. L’orario e i risultati ottenuti finora restano invariati. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Da computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non tocchi **Riprendi** nella scheda della routine. Le routine in pausa si trovano sotto **In pausa**, in fondo alle tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere al massimo 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Quando usi **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, se il messaggio vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare sia nell’attività sia nella chat, sotto la risposta. Vedrai quali istruzioni cambieranno e la routine verrà modificata solo se tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la correzione riguarda solo quella bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere script: basta descrivere con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Se hai dimestichezza con queste operazioni, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo quando la routine ne ha già almeno uno. **Recupera dati** esegue prima un comando, nella relativa cartella o, se è vuota, nella tua cartella home, per il tempo massimo indicato in secondi. Ciò che il comando stampa viene passato alla routine. Se non inserisci istruzioni, il risultato è ciò che il comando stampa.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se termina con un errore, la routine mostra **Non ha funzionato** e il messaggio restituito dalla verifica. Se un comando Recupera dati non funziona, la routine mostra lo stesso messaggio.

Un comando deve stare su una sola riga e viene eseguito senza shell: niente pipe o variabili. I passaggi di script sono tuoi e si impostano solo nel tuo pannello di controllo. Anche un’esecuzione di prova e **Provalo** eseguono Recupera dati e lo indicano, ma non inviano o conservano nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli pertinenti sotto **Suggerito**. Ogni job è stato eseguito una volta, quindi puoi vedere un risultato reale.

La routine conserva le tue correzioni al job e omette ciò che il job ha inviato o pubblicato. Se un job ha eseguito uno script o ha letto dati raccolti da uno script, li aggiunge come Recupera dati. **Aggiungi** crea una routine; **No, grazie** evita che il job venga proposto di nuovo. Se un job ti ricordava di fare qualcosa, su Attività viene invece proposto come promemoria ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine usando **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia con le istruzioni attuali per vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa alla volta. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva** e puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base alle tue attività

La tua Machine individua anche le attività che ripeti regolarmente e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta, almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, per esempio un rapporto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, per esempio email della scuola o di un club al partner. Un riepilogo settimanale può evitarti di inoltrarle tutte;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesta 4 volte di seguito» o «6 email inoltrate a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi del riepilogo di un team, di una sintesi prima di una riunione settimanale, di un rapporto sull’assistenza o sullo sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Vengono suggerite solo routine specifiche per te e chiaramente utili: un riepilogo delle notizie, per esempio, può basarsi solo sulle tue newsletter, mai su fonti generiche. Se non trova niente di adatto, non propone nulla.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** impedisce che quel suggerimento venga riproposto. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, così le attività di lavoro e personali non si mescolano. Tutto resta sulla tua Machine. Se completi regolarmente un’attività, viene proposto un promemoria ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».»}
