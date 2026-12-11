---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola con una certa frequenza, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 0b6363b7a7bc21a5
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi seleziona **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. Fa fede l’orologio della tua Machine. La prima volta che viene eseguita, le viene assegnato un nome breve.

Con **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di salvarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, sotto **Modelli**, seleziona **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Abbonamenti e prove una volta al mese). La scheda mostra le parole usate, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Se ricevi molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le tue attività compare una riga che indica quante ne hai ricevute e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, nell’arco di una settimana, hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come **Aggiungi** in questa schermata. Se selezioni **No, grazie**, non ti verrà più proposta. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area (lavoro e personale) con le newsletter del giorno precedente, ognuna con le opzioni **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link di disiscrizione con un clic della mailing list oppure l’email di disiscrizione inviata dal tuo indirizzo, se l’invio è attivo. Altrimenti, la Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se la pagina richiede l’accesso, un captcha o delle scelte, dovrai occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare che da una mailing list vengano create attività, ma continuare a ricevere le sue email? Nella chat di una delle sue email, scrivi «Non serve creare attività per questa mailing list».

Le ricevute, gli ordini e gli avvisi di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre un’opzione per disiscriverti, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti, ciascuna con l’opzione **Spam** o **Non è spam**. Outlook sposta lo spam nella cartella Posta indesiderata, mentre Gmail lo segnala come spam. La routine controlla ogni ora, quindi di solito lo spam è già stato individuato quando arrivi. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** apre un link per segnalare l’email in Gmail e la Machine ricorda che il mittente è spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» indica una conversazione solo in una discussione a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Non ti verrà chiesto di nuovo se hai selezionato **Non è spam** per un mittente in quella casella di posta. Se un mittente che hai contrassegnato come spam, dall’attività o dalla casella di posta, riesce a inviarti di nuovo un’email, la troverai nell’attività successiva con l’etichetta **Già segnato come spam** e l’opzione **Spam** già selezionata. Basta un tocco per confermare.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da zero. Le email che hai spostato manualmente nello spam aiutano la routine a riconoscere quelle simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre le immagini vengono caricate. Con Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo per i mittenti per cui hai già scelto un’opzione. Se in una giornata non ricevi newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai scelto un’opzione per ogni mittente, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona una volta al giorno, in un’unica attività, le newsletter che vale la pena leggere. Per ognuna spiega brevemente perché potrebbe interessarti. Toccala per leggere l’email oppure seleziona **Apri nella tua posta**. Solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è niente di interessante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, contrassegni con una stella o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** su ogni selezione. I temi che usa sono indicati nella scheda della routine sotto **Più su** e **Meno su**. Per rimuoverne uno, seleziona ×, oppure aggiungine uno. Quelli tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su questi elementi, con un limite giornaliero per contenere i costi. **Cambia quando** permette di impostare l’orario. Dopo aver modificato il testo, la routine viene eseguita come qualsiasi altra, usando le tue istruzioni.

**Compleanni** crea un’attività per ogni persona cara che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel canale in cui di solito comunicate, per esempio la chat WhatsApp o la conversazione email, nella lingua della persona. Il messaggio parte solo quando lo invii. Se nessuno compie gli anni, non viene creata alcuna attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday nella scheda di una persona in Graph. Se nessuna di queste fonti contiene compleanni, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività offre di leggere la pagina dei compleanni di Facebook. Seleziona **Importa** e la Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ogni amico. Indica quanti ne ha trovati e quali corrispondono alle persone in Graph, in base al nome e al cognome. I nomi associati a più di una persona vengono ignorati e indicati nell’elenco.

Solo **Salva** li aggiunge alla scheda di ogni persona: il compleanno e la foto profilo di Facebook, se la persona non ne ha già una. Se imposti un compleanno o una foto, verranno mantenuti. Una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La routine non importa di nuovo i dati da sola: per farlo, seleziona **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non l’ha fatto, seleziona **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. La Machine non effettua mai l’accesso al posto tuo.

Gli amici che non sono presenti in Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver selezionato Salva: ciascuno con nome e compleanno, senza condividerli con una Fleet di lavoro. I nomi già presenti in Graph o associati a persone che hai eliminato definitivamente vengono ignorati. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività vengono rimossi esattamente quei contatti, anche dopo aver selezionato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese le ricevute, le fatture e gli avvisi di rinnovo, poi raccoglie i tuoi abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso se sta per terminare una prova o aumentare il prezzo. Vengono elencati solo gli abbonamenti identificati con certezza. Se non ne trova, non viene creata alcuna attività.

Per ciascuno, seleziona **Tieni** o **Disdici**. Se scegli di tenere un abbonamento, non ti verrà chiesto di nuovo, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullarlo oppure prepara una bozza per chiedere la disdetta, che viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività se un addebito per una prova o un rinnovo è previsto entro 7 giorni.

Per completare l’operazione sul sito, ad esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: la Machine la esegue nel proprio browser. Qualsiasi operazione che vada oltre la tua richiesta attende la tua conferma. Consulta [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, ma solo quando c’è un motivo concreto. Nella scheda scegli chi includere da un breve elenco di persone con cui comunichi direttamente in entrambe le direzioni da mesi. Per rimuovere qualcuno, seleziona ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che la persona ti ha raccontato, anche nel riepilogo della sua scheda, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità riguarda una data futura, come un trasloco il mese prossimo, la routine la ricontrolla poco dopo quella data, insieme ai messaggi più recenti della persona. Viene creata un’unica attività con il motivo e un breve messaggio preparato nel canale in cui comunicate di solito, nella lingua della persona. Il messaggio parte solo quando lo invii tu. Se non c’è niente da dire, non viene creata alcuna attività.

La routine invia al massimo due promemoria a settimana, uno al mese per persona, e non ne invia a chi hai sentito di recente. Se selezioni **Non serve** su un promemoria, la routine aspetta più a lungo prima di proporti di nuovo quella persona, e allunga l’attesa ogni volta.

Non invia mai notifiche e resta personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai su dati di lavoro (ciò che è arrivato sui tuoi account di lavoro o una promessa o un fatto legati al lavoro) e, se possibile, prepara i messaggi in una conversazione personale.

**Occasioni di seconda mano** controlla le ricerche sui siti di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver selezionato **Aggiungi**. Se vuoi, aggiungi filtri usando parole tue, come «meno di 300, entro 30 km, senza “per ricambi”». Ogni ricerca è una routine separata, quindi aggiungila di nuovo per crearne un’altra.

Ogni 3 ore, la Machine apre la ricerca nel proprio browser e cerca annunci che non ha ancora visto. Prezzo, distanza e parole da escludere vengono controllati prima, con semplice codice.

Ogni nuovo annuncio che supera i filtri viene aperto. La tua IA ne valuta le condizioni dalla foto e dalla descrizione, e valuta il venditore in base alle recensioni, alla valutazione e all’età dell’account. I risultati migliori vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della Machine.

Mentre l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone offerte vanno a ruba. Segna l’attività come completata per iniziarne una nuova al prossimo risultato. Se un’esecuzione non trova niente di interessante, non cambia nulla.

La routine è pensata per essere leggera e rispettosa: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo per robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser della Machine. Accedi o completa il controllo da lì. La volta successiva, la routine riproverà a leggere la pagina. La Machine non effettua mai l’accesso né supera i controlli al posto tuo. Non contatta mai i venditori, non fa offerte e non acquista nulla.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. **Cambia quando** permette di impostare un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli acquisti ricorrenti, come caffè, cibo per animali o vitamine. Quando è probabile che tu debba riacquistare un prodotto, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se la Machine riesce a verificare la corrispondenza. Altrimenti apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. La Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso prodotto, a intervalli regolari. Perciò un acquisto singolo o un intervallo insolito non crea un’attività. Al momento la routine legge gli ordini dei negozi che usano Shopify. La tua IA legge solo le nuove email di conferma d’ordine di questi negozi, ponendo una breve domanda per esecuzione. Queste attività non inviano mai notifiche. Se ordini di nuovo il prodotto, l’attività aperta viene chiusa.

Finché la routine di un modello mantiene il testo originale, viene eseguita con il proprio codice, senza usare il tuo piano IA. Pulizia spam, per esempio, individua prima con il codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi il nome, la routine mantiene queste caratteristiche. Una volta modificato il testo, viene eseguita come qualsiasi routine, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, il risultato contiene al massimo una bozza, non un’attività per ogni persona. In **Modifica**, seleziona **Torna al modello** per ripristinare il testo originale.

## Cosa fa una routine

All’orario previsto, la tua Machine legge ciò che le serve, come messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con una spiegazione) o **Non ha funzionato** (con una spiegazione). Un’esecuzione che termina senza risultato viene considerata non riuscita, mai completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, usando indirizzi normali e siti conosciuti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare la posta e solo dopo la tua conferma nell’attività corrispondente.

Se il lavoro di una routine prevede la pubblicazione di un post o l’invio di un messaggio, la routine esegue tutto fino a quel passaggio e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione effettiva, la bozza appare come attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. Seleziona **Dalla tua routine** sotto il nome per aprire la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se la Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene creata nell’area dell’account da cui partirà l’azione, per esempio Lavoro per l’account X della tua azienda, così non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base a ciò che fa la routine. Le skill pertinenti vengono lette per intero. Il risultato le elenca sotto **Usate:**. Una skill non può far inviare o modificare nulla a una routine.

Le routine si trovano sotto **Le tue routine**, al di sotto dei suggerimenti. I risultati lunghi vengono ridotti a un’anteprima. Seleziona **Mostra altro** o tocca l’anteprima per aprire il risultato completo.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può preparare autonomamente una procedura per ripetere le stesse operazioni di lettura, come controllare determinate email o modifiche in GitHub. Le esecuzioni successive usano prima quella procedura, scritta in semplice codice. L’IA si limita a selezionare ciò che conta e a scriverlo, usando meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione procede da sola e la sistema. La trovi in **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, non recupera tutte le esecuzioni saltate: ne esegue una sola, quella più recente. Ogni data viene elaborata una volta sola, anche dopo il riavvio.

Le routine vengono eseguite una alla volta e attendono se l’utilizzo del tuo piano IA è limitato, come tutti i processi in background. **Esegui ora** la avvia subito. Quando il risultato è pronto, compare sulla scheda.

## Modifica o interrompi una routine

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le sue istruzioni, senza modificare la frequenza o i risultati precedenti. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer, puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine rimane invariata finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non selezioni **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, al di sotto delle tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Ferma una routine per aggiungerne un’altra.

Se usi **Chiedi modifiche** nell’attività di una routine o scrivi nella relativa chat, e la tua richiesta deve valere per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**, sia nell’attività sia nella chat, sotto la risposta. Mostra le modifiche alle istruzioni della routine, che cambiano solo quando selezioni **Cambiala**. Se selezioni **Lasciala così**, le istruzioni restano invariate. Una correzione valida solo per quella bozza non propone questa opzione.

## Avanzate: passaggi di script

Non serve scrivere uno script: spiega con parole tue cosa deve fare la routine e la tua Machine penserà al resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Seleziona **Avanzate: passaggi di script** nel menu ⋯. **Modifica** mostra i passaggi solo quando la routine ne contiene almeno uno. **Recupera dati** esegue prima un comando, nella relativa cartella (oppure nella cartella principale se non ne specifichi una), per un massimo di secondi pari al limite impostato. Il risultato del comando viene passato all’esecuzione. Se non specifichi istruzioni, il risultato del comando diventa il risultato dell’esecuzione.

**Verifica** riceve il risultato dell’esecuzione come input. Se il comando termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito dal controllo. Un errore nel comando Recupera dati viene mostrato allo stesso modo.

I comandi devono essere su una sola riga e vengono eseguiti senza una shell: non puoi usare pipe o variabili. I passaggi di script sono a tuo carico e vengono impostati solo sulla tua dashboard. Le esecuzioni di prova e quelle avviate con **Provalo** eseguono anche Recupera dati e lo indicano. Non inviano né salvano nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dai job di OpenClaw

Se in passato hai creato job pianificati in OpenClaw, la tua Machine li legge senza modificarli e propone come routine quelli più adatti, sotto **Suggerito**. Ogni job viene eseguito una volta, così puoi vedere un risultato reale.

La routine mantiene le tue correzioni al job, ma esclude ciò che ha inviato o pubblicato. Se un job eseguiva uno script o leggeva dati raccolti da un job di script, lo script viene aggiunto come Recupera dati. **Aggiungi** lo trasforma in una routine. Se selezioni **No, grazie**, la routine non ti chiederà più cosa fare con quel job. Un job che ti ricordava di fare qualcosa viene invece proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi routine usando **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se selezioni **Disattiva**. Puoi riattivarlo in OpenClaw. Se selezioni **Tienilo**, entrambi continuano a essere eseguiti.

## Da quello che fai

Anche senza OpenClaw, la tua Machine nota le attività di lavoro che ripeti e le propone come routine sotto **Suggerito**. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter e email di aggiornamento che ricevi ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una per una sempre alla stessa persona, come quelle della scuola o delle attività extrascolastiche inviate al partner: un riepilogo settimanale evita di inoltrarle;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesta 4 volte di seguito» o «6 email inoltrate a Sam in 3 settimane», e viene eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo del team, un briefing prima di una chiamata settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono proposte solo attività specifiche per te e chiaramente utili: un riepilogo di notizie riguarda solo le tue newsletter, mai notizie generiche. Se non trova niente di adatto, non viene mostrato alcun suggerimento.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Se selezioni **No, grazie**, quel suggerimento non verrà più riproposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono fermate».
