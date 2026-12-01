---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: e2ba7f2d13f62b18
---
## Creare una routine

Apri **Routine** nella barra laterale e descrivi in una riga cosa deve fare e quando: "ogni lunedì alle 9, riepiloga le trattative aperte" oppure "ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere". Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. Fa fede l’orologio della tua Machine. La prima esecuzione le assegna un nome breve.

**Aggiungi** avvia prima un’esecuzione di prova, così puoi vedere il risultato prima di salvare la routine. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, nella sezione **Modelli**, tocca **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività appare un messaggio che indica quante ne sono arrivate e cosa farebbe la routine, con le opzioni **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente nella cartella spam almeno 5 email. **Attiva** la aggiunge come fa **Aggiungi** qui. Se tocchi **No, grazie**, non verrà più proposta. Lo stesso vale per un modello che avevi già attivato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link per la disiscrizione con un clic oppure l’email di disiscrizione della lista, inviata dal tuo indirizzo quando l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della lista nel proprio browser. Se serve accedere, completare un captcha o scegliere un’opzione, dovrai farlo tu: l’attività spiega il motivo e offre **Apri la pagina di disiscrizione**.

Vuoi evitare le attività per una lista, ma continuare a ricevere le sue email? Nella chat di una delle email della lista, scrivi "Questa lista non deve generare attività".

Le ricevute, gli ordini e le notifiche di pagamento non vengono inclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre una procedura per disiscriversi, l’attività mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata, mentre Gmail lo segnala come spam. La routine controlla ogni ora, quindi di solito lo spam compare prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nella cartella spam. In quel caso, **Spam** mostra un link per segnalarle in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account email, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. Una risposta che inizia con "Re:" viene considerata una conversazione solo se hai scritto nella stessa discussione. Se un’email di un mittente che hai segnalato come spam, nell’attività o nella tua casella di posta, riesce a passare di nuovo, verrà inclusa nell’attività successiva con l’etichetta **Già segnato come spam**. Anche le email che sposti manualmente nella cartella spam aiutano la routine a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività. Tocca il mittente per leggere l’email: resterà non letta e non cambierà nulla. In Pulizia spam, le immagini dal web non vengono caricate, quindi il mittente non può sapere che hai aperto l’email. Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già scelto un’opzione. Se in un giorno non arrivano newsletter o email di spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai scelto un’opzione per ogni mittente, l’attività risulta completata e mostra **Segna come fatto**.

**Riepilogo giornaliero** seleziona le poche newsletter che vale la pena leggere e le raccoglie una volta al giorno in un’unica attività. Ogni elemento spiega in una riga perché è rilevante per te. Toccalo per leggere l’email oppure usa **Apri nella tua posta**. Vengono incluse solo le newsletter, mai le email di persone, le ricevute o le email di mittenti da cui ti sei disiscritto. Non vengono incluse neanche le email che hai già letto. Se non c’è nulla di interessante, non viene creata alcuna attività.

La routine impara cosa ti interessa da quello che apri, aggiungi ai preferiti o archivi senza leggere, oltre che dalle opzioni **Altri così** e **Meno così** per ogni selezione. Gli argomenti che sceglie sono indicati nella scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × oppure aggiungine uno. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter e pone alla tua IA una breve domanda al giorno per contenere i costi. Con **Cambia quando** imposti l’orario. Se modifichi le istruzioni, la routine verrà eseguita come tutte le altre, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni quel giorno: persone a cui scrivi direttamente, come amici, familiari e contatti frequenti. Per ciascuna prepara un breve messaggio di auguri nel canale che usi di solito, per esempio nella chat WhatsApp o nella tua conversazione email, nella lingua della persona. Il messaggio viene inviato solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono cercati nei tuoi calendari: gli eventi di compleanno di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook. Vengono cercati anche nei contatti Google su una Machine autogestita e in un campo data chiamato Birthday per una persona nel Graph. Se non trova compleanni, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre finché non sono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e quali corrispondono alle persone nel tuo Graph in base al nome e al cognome. Se più persone hanno lo stesso nome, vengono escluse e indicate nell’elenco.

Solo **Salva** aggiunge i dati alla pagina di ogni persona: il compleanno e, se non ha ancora una foto, l’immagine del profilo Facebook. I compleanni e le immagini che hai già impostato restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non rilegge la pagina da sola: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non l’hai ancora fatto, tocca **Accedi a Facebook** nell’attività e accedi lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non effettua mai l’accesso al posto tuo.

Le persone che non sono nel tuo Graph vengono conteggiate e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte insieme, anche dopo aver toccato Salva. Per ciascuna vengono aggiunti il nome e il compleanno, senza condividerli con un Fleet di lavoro. Le persone che hanno già un nome nel tuo Graph, o che erano state eliminate definitivamente, vengono escluse. I promemoria dei compleanni vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente le persone importate, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività. Per ciascuno indica il costo, la data del prossimo addebito e un avviso se sta per finire una prova o aumentare il prezzo. Vengono elencati solo gli abbonamenti identificati con sicurezza. Se non ne trova, non viene creata alcuna attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Gli abbonamenti che tieni non verranno più segnalati, a meno che il prezzo non cambi. Se scegli **Disdici**, la routine mostra la pagina per annullare l’abbonamento oppure prepara una bozza in cui chiedi di annullarlo. Il messaggio viene inviato solo quando lo invii tu. Tra un’esecuzione e l’altra, controlla ogni giorno e crea un’attività quando una prova o un rinnovo comporta un addebito entro 7 giorni.

Se vuoi che la routine completi un’azione sul sito, ad esempio il passaggio a un piano gratuito, chiedilo nella chat dell’attività. La tua richiesta vale come conferma: The Machine agisce nel proprio browser e qualsiasi operazione che vada oltre quanto hai chiesto attende una tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti invita ogni tanto a farti sentire con una persona a te vicina, ma solo quando c’è un motivo concreto. Nella scheda della routine, scegli chi includere da un breve elenco di persone con cui scambi messaggi direttamente, in entrambe le direzioni e da diversi mesi. Rimuovi una persona con ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che ti hanno raccontato, anche nel riepilogo sulla loro pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità riguarda una data futura, come un trasloco il mese prossimo, la routine la ricontrolla subito dopo quella data, insieme ai messaggi più recenti. Crea un’unica attività con il motivo e un breve messaggio già preparato nel canale che usi di solito, nella lingua della persona. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata alcuna attività.

La routine invia al massimo due promemoria a settimana e uno per persona al mese, e non ne invia a chi hai sentito di recente. Se scegli **Non serve** per un promemoria, la routine aspetterà più a lungo prima di riproportelo per quella persona, e aspetterà ancora più a lungo ogni volta che lo fai.

Non invia mai notifiche e resta nell’area personale: non viene mai condivisa con un Fleet di lavoro, non usa informazioni di lavoro, come quelle ricevute negli account di lavoro o le promesse e i fatti relativi al lavoro, e prepara il messaggio in una conversazione personale, se ne hai una.

**Occasioni di seconda mano** monitora una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Imposta la ricerca con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi altri filtri con parole tue, ad esempio "sotto i 300, entro 30 km, senza ‘per ricambi’". Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per crearne un’altra.

Ogni 3 ore, apre la ricerca nel browser della tua Machine e cerca gli annunci che non ha ancora visto. Prima controlla il prezzo, la distanza e le parole che hai escluso, usando codice semplice.

Ogni nuovo annuncio che supera questi controlli viene aperto. La tua IA ne valuta le condizioni in base alla foto e alla descrizione e valuta il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci più interessanti vengono raccolti in un’unica attività, con foto, titolo, prezzo e un breve giudizio per ciascuno. Tocca un annuncio per aprirlo nel browser della tua Machine.

Finché l’attività è aperta, i nuovi annunci vengono aggiunti in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni migliori spariscono in fretta. Segna l’attività come completata e il prossimo annuncio verrà inserito in una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine limita le operazioni per non appesantire il sito e contenere i costi: legge la ricerca una sola volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno in tutte le tue ricerche. Per ogni annuncio pone alla tua IA una breve domanda e invia una sola foto. La prima esecuzione controlla gli annunci più recenti e considera già visti tutti gli altri, così le esecuzioni successive mostrano solo quelli nuovi.

Se il sito chiede di accedere, mostra un controllo per i robot o blocca la lettura, un’attività te lo segnala e offre **Apri** per visualizzare la pagina nel browser della tua Machine. Accedi o completa il controllo tu. La routine riproverà alla prossima esecuzione. The Machine non effettua l’accesso né supera i controlli al posto tuo e non contatta mai i venditori, non fa offerte e non compra nulla.

Con **Modifica ricerca** nella scheda della routine puoi inserire un nuovo indirizzo o cambiare i filtri; con **Cambia quando** puoi impostare una frequenza diversa, come "ogni 6 ore".

**Riordini** legge le email di conferma degli ordini online e nota cosa compri di nuovo più volte, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di riacquistare un articolo, crea un’attività con il nome dell’articolo, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto. **Apri nel negozio** ti porta alla pagina dell’articolo, dove puoi acquistarlo tu. La routine non compra nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo, effettuati a intervalli regolari, quindi un acquisto singolo o una pausa insolita non generano un’attività. Per ora, la routine legge gli ordini dei negozi che usano Shopify. La tua IA legge solo le nuove email degli ordini di quei negozi, con una breve domanda per esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso articolo chiude l’attività aperta.

Finché una routine di un modello mantiene le istruzioni del modello, usa il proprio codice senza consumare il piano IA. Pulizia spam, ad esempio, elenca prima con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi le istruzioni, la routine verrà eseguita come tutte le altre, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con un’opzione per ogni email. Se modifichi Compleanni, la routine mostra il risultato e prepara al massimo una bozza, anziché creare un’attività per ogni persona. Con **Torna al modello** in **Modifica** ripristini le istruzioni originali.

## Come funziona una routine

All’orario stabilito, la tua Machine legge ciò che le serve, come i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con il motivo oppure **Non ha funzionato** con il motivo. Un’esecuzione che termina senza risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, con indirizzi di pagina semplici e siti noti. Non aprono mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare le email e solo se confermi nell’attività.

Se il compito di una routine prevede la pubblicazione di un post o l’invio di un messaggio, la routine esegue tutti i passaggi necessari e poi mostra una bozza, ad esempio **Pubblicheresti su X:**. Dopo un’esecuzione effettiva, la bozza diventa un’attività da approvare; un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione della routine. Tocca **Dalla tua routine** sotto il nome per aprirla. Il pulsante descrive il passaggio da eseguire, ad esempio **Prepara il post**: prepara il post, ma non lo pubblica. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo per te, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà inviata, ad esempio Lavoro per l’account X della tua azienda, quindi non ti chiede mai di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine. Vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non può mai far sì che una routine invii o modifichi qualcosa.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima; tocca **Mostra altro** o l’anteprima per aprirli.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato.

Dopo un’esecuzione riuscita, la tua Machine può creare da sola una procedura per le letture che si ripetono ogni volta, ad esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive iniziano con questi passaggi, usando codice semplice. Poi l’IA seleziona ciò che conta e lo riassume, usando meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione procede da sola e la corregge. La procedura è disponibile in **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: ne viene eseguita una sola, la più recente. Ogni data viene eseguita una volta sola, anche dopo il riavvio.

Le routine vengono eseguite una alla volta e aspettano quando il tuo piano IA ha poco utilizzo disponibile, come tutte le attività in background. Con **Esegui ora** avvii subito la routine. Quando il risultato è pronto, appare nella scheda.

## Modificare o interrompere una routine

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, senza modificare l’orario di esecuzione o i risultati precedenti. **Cambia quando** imposta una nuova frequenza, descritta con parole tue, ad esempio "ogni giorno feriale alle 8". Entrambe le opzioni includono **Salva** e **Annulla**. Su un computer, puoi anche premere Esc o fare clic fuori dalla finestra per annullare.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta com’era finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non tocchi **Riprendi** nella scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Ferma una routine per aggiungerne un’altra.

Quando usi **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, se la nota riguarda tutte le esecuzioni, ad esempio "non usare mai emoji", l’attività ti propone **Cambia anche la routine**. L’opzione è disponibile nell’attività e nella chat, sotto la risposta. Ti mostra le modifiche alle istruzioni della routine, che cambieranno solo se tocchi **Cambiala**. Tocca **Lasciala così** per mantenere tutto com’è. Se la modifica riguarda solo la bozza, non verrà proposta alcuna opzione.

## Avanzate: passaggi di script

Non serve scrivere uno script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Se hai dimestichezza con gli script, puoi anche fare eseguire alla routine i tuoi comandi sulla tua Machine. Apri il menu ⋯ e scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo quando la routine ne contiene già. **Recupera dati** esegue prima un comando nella cartella indicata, o nella cartella home se non ne specifichi una, per il numero di secondi impostato. L’output del comando viene fornito alla routine. Se non specifichi istruzioni, l’output diventa il risultato.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se il comando termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito. Un errore nel comando Recupera dati viene mostrato allo stesso modo.

Ogni comando deve stare su una riga ed essere eseguito senza shell: non sono ammessi pipe o variabili. I passaggi di script li imposti tu e sono disponibili solo nella tua dashboard. Anche un’esecuzione di prova e **Provalo** eseguono Recupera dati e lo indicano; non inviano né salvano nulla. Una routine non invia mai nulla, quindi i passaggi di script devono limitarsi a leggere.

## Dalle attività di OpenClaw

Se in passato hai creato attività pianificate in OpenClaw, la tua Machine le legge, senza mai modificarle, e propone quelle compatibili come routine sotto **Suggerito**. Ogni attività è stata eseguita una volta, quindi puoi vedere un risultato reale.

La routine mantiene le correzioni apportate all’attività ed esclude ciò che è stato inviato o pubblicato. Se un’attività eseguiva uno script o leggeva i dati raccolti da uno script, li aggiunge come Recupera dati. **Aggiungi** la trasforma in una routine; con **No, grazie** non te la proporrà più. Se un’attività ti ricordava di fare qualcosa, viene proposta in To-do come attività ricorrente.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per cambiarlo, come faresti con qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, ad esempio dopo un fine settimana tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine ti chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. Se scegli **Tienilo**, entrambi restano attivi.

## Dalle tue attività

La tua Machine nota anche le attività che svolgi con regolarità e te le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, ad esempio "riepiloga i ticket di supporto aperti" ogni lunedì;
- un’email che invii con regolarità, come un resoconto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le email della scuola e delle attività extrascolastiche inoltrate al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi con regolarità, come un’approvazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha notato, ad esempio "Richiesto 4 volte di seguito" o "Inoltrate 6 email a Sam in 3 settimane", ed è stato eseguito una volta, così puoi vedere un risultato reale. Puoi usarlo per preparare un riepilogo del team, un breve resoconto prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: un riepilogo delle notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non ricevi suggerimenti.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Se scegli **No, grazie**, il suggerimento non verrà riproposto. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi con regolarità viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per "pagare l’affitto il primo del mese" e una routine per "ogni venerdì, dimmi quali trattative sono ferme".
