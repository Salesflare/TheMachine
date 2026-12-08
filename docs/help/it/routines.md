---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola a intervalli regolari, come un riepilogo del lunedì sulle trattative aperte. La routine si limita a leggere.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: cd4980d1ae0b0c1e
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non specifichi un orario, la routine viene eseguita alle 8:00. L’orario si basa su quello della tua Machine. La prima volta che viene eseguita, riceve un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di conservarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la mantiene attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Modelli

In fondo a Routine, sotto **Modelli**, tocca **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Abbonamenti e prove una volta al mese). La scheda mostra le parole usate, come per qualsiasi routine. Con **Modifica** puoi cambiarle o modificare il nome.

Se ricevi molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana da almeno 5 mittenti), sopra le tue attività compare un messaggio con il numero di newsletter ricevute e cosa farebbe la routine, con le opzioni **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando, in una settimana, hai spostato manualmente almeno 5 email nello spam. **Attiva** la aggiunge come fa **Aggiungi** qui. Se scegli **No, grazie**, non ti verrà più proposta. Lo stesso vale per un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter ricevute nell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per annullare l’iscrizione, la routine usa il link dedicato nell’email oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, la tua Machine si disiscrive dalla pagina della lista nel proprio browser. Se per accedere serve un login, una verifica captcha o una scelta, dovrai occupartene tu: la riga ti spiega il motivo e include **Apri la pagina di disiscrizione**.

Vuoi evitare di ricevere attività da una lista, ma continuare a ricevere le sue email? Nella chat di una delle email, scrivi «Non serve creare attività per le email di questa lista».

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non offre una procedura di disiscrizione, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta le email nella cartella Posta indesiderata, mentre Gmail le segna come spam. La routine controlla ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** mostra un link per segnarle come spam in Gmail e la tua Machine memorizza il mittente come spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un «Re:» viene considerato parte di una conversazione solo in una discussione a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, come Google Group, vengono associate a chi le ha scritte, mai al gruppo.

Se hai scelto **Non è spam** per un mittente, non ti verrà chiesto di nuovo in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella di posta, riesce a inviare di nuovo un’email a quella casella, finirà nell’attività successiva con l’etichetta **Già segnato come spam** e l’opzione **Spam** già selezionata. Basta un tocco per confermare.

**Spam** sposta solo quella email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono analizzate ogni volta da zero. Anche le email che hai spostato manualmente nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o rispondi di sì in [Talk](talk-live.md). Tocca il mittente per leggere l’email: resterà non letta e non verrà modificato nulla. In Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta. Non ti verrà chiesto di nuovo dei mittenti per cui hai già deciso. Se in un giorno non ci sono newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività risulta completata e include l’opzione **Segna come completato**.

**Riepilogo giornaliero** seleziona, una volta al giorno, le poche newsletter che vale la pena leggere e le raccoglie in un’unica attività. Per ciascuna spiega in una riga perché potrebbe interessarti. Toccala per leggere l’email oppure usa **Apri nella tua posta**. La routine considera solo le newsletter: mai le email di altre persone, le ricevute o i mittenti da cui ti sei disiscritto, e mai le email che hai già letto. Se non trova nulla di interessante, non crea un’attività.

La routine impara cosa ti interessa in base alle email che apri, aggiungi ai preferiti o archivi come non lette, e alle opzioni **Altri così** e **Meno così** disponibili per ciascun suggerimento. Gli argomenti selezionati sono indicati nella scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × oppure aggiungine uno. Quelli tratteggiati sono stati individuati automaticamente. Ogni nuovo riepilogo sostituisce quello ancora aperto. La routine non invia mai notifiche.

La routine legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno su questi contenuti, entro un limite giornaliero, per contenere i costi. Con **Cambia quando** puoi impostare l’orario. Se modifichi il testo della routine, questa verrà eseguita come qualsiasi altra routine, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni quel giorno: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ciascuna prepara un breve messaggio di auguri nel canale che usi di solito per parlarci, per esempio nella chat WhatsApp o nella discussione email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday per una persona nel Graph. Se non è ancora stato trovato nessun compleanno, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa**: la tua Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e quali corrispondono a persone nel tuo Graph in base a nome e cognome. Se più persone hanno lo stesso nome, vengono ignorate e incluse nell’elenco.

I compleanni vengono salvati solo se tocchi **Salva**. Vengono aggiunti alla pagina di ogni persona, insieme alla foto del profilo Facebook se non ne ha ancora una. I compleanni o le foto che hai già impostato restano invariati, e una foto già presente non viene mai sostituita. Facebook non viene modificato.

La pagina non viene letta di nuovo automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. In caso contrario, tocca **Accedi a Facebook** nell’attività ed effettua l’accesso. Una volta dentro, la pagina viene letta automaticamente. La tua Machine non effettua mai l’accesso al posto tuo.

Gli amici che non sono nel tuo Graph vengono conteggiati e vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti insieme, anche dopo aver toccato Salva. Per ciascuno vengono aggiunti il nome e il compleanno, senza condividerli con un Fleet di lavoro. Vengono ignorati i nomi già presenti nel tuo Graph o appartenuti a persone che hai eliminato definitivamente. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività puoi rimuovere esattamente le persone aggiunte, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** controlla una volta al mese le ricevute, le fatture e le email di rinnovo, e raccoglie gli abbonamenti in un’unica attività. Per ciascuno indica il costo, la data del prossimo addebito e un avviso se una prova sta per terminare o il prezzo è aumentato. Vengono elencati solo gli abbonamenti identificati con certezza. Se non ne trova, non viene creata alcuna attività.

Per ciascun abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo di un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure una bozza di email con la richiesta di annullamento. L’email viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività se una prova o un rinnovo comporta un addebito entro 7 giorni.

Se vuoi che l’annullamento venga effettuato sul sito, per esempio per passare a un piano gratuito, chiedilo nella chat dell’attività. La tua richiesta vale come autorizzazione: la tua Machine la esegue nel proprio browser. Qualsiasi azione che vada oltre ciò che hai chiesto resta in attesa di una tua conferma. Consulta [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona a te vicina, solo quando c’è un motivo concreto. Nella scheda scegli le persone da includere da un breve elenco di chi contatti personalmente da mesi, in entrambe le direzioni. Per rimuovere una persona, tocca ×.

Il promemoria compare solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico di cui parlare: una novità che la persona ti ha raccontato, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una novità riguarda una data futura, come un trasloco il mese prossimo, viene ricontrollata subito dopo quella data, insieme agli ultimi messaggi. Viene creata un’unica attività con il motivo e una breve bozza di messaggio nel canale che usi di solito per parlarci, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata alcuna attività.

La routine invia al massimo due promemoria a settimana e uno al mese per persona. Non ne invia a chi hai sentito di recente. Se scegli **Non serve** per un promemoria, la routine aspetta più a lungo prima di ricontattarti e allunga l’attesa ogni volta.

La routine non invia mai notifiche e resta Personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai su contenuti di lavoro (quelli che arrivano ai tuoi account di lavoro o promesse e fatti sul lavoro) e, se possibile, prepara la bozza in una conversazione personale.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, senza “da riparare”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per avviare un’altra.

Ogni 3 ore la tua Machine apre la ricerca nel proprio browser e cerca gli annunci che non ha ancora visto. Per prima cosa, un semplice script controlla il prezzo, la distanza e le parole da escludere.

Ogni nuovo annuncio che supera i filtri viene aperto e la tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, ciascuno con foto, titolo, prezzo e una valutazione in una riga. Tocca un annuncio per aprirlo nel browser della tua Machine.

Finché l’attività è aperta, i nuovi annunci vengono aggiunti in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni migliori vanno a ruba. Quando la segni come completata, la prossima occasione crea una nuova attività. Se un controllo non trova nulla di interessante, non cambia nulla.

La routine resta discreta e limita i costi: legge i risultati della ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA e una foto. La prima volta controlla gli annunci più recenti e considera già visti tutti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra una verifica antirobot o impedisce la lettura, un’attività te lo segnala e include **Apri** per visualizzare la pagina nel browser della tua Machine. Accedi o supera la verifica tu stesso; la volta successiva, la routine riproverà a leggere la pagina. La tua Machine non effettua mai l’accesso né risolve verifiche al posto tuo e non contatta mai i venditori, non fa offerte e non compra nulla.

Con **Modifica ricerca** nella scheda della routine puoi impostare un nuovo indirizzo o modificare i filtri. Con **Cambia quando** puoi scegliere una frequenza diversa, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua i prodotti che acquisti regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di riordinarne uno, crea un’attività con il prodotto, il negozio, l’ultimo prezzo pagato e la data dell’ultimo acquisto. Tocca **Apri nel negozio** per visitare la pagina del prodotto e acquistarlo tu. La routine non acquista nulla al posto tuo.

Per creare un’attività servono almeno tre ordini dello stesso prodotto a intervalli regolari. Un acquisto una tantum o un intervallo insolito non generano un’attività. Per ora la routine legge i negozi che usano Shopify. A ogni esecuzione, la tua IA legge solo le nuove email d’ordine di quei negozi, con un’unica breve domanda. Queste attività non inviano notifiche. Un nuovo ordine dello stesso prodotto chiude l’attività aperta.

Finché una routine modello mantiene il testo originale, viene eseguita con un proprio script, senza usare il tuo piano IA. Per esempio, Pulizia spam elenca con uno script le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede alla tua IA informazioni solo su una o due persone selezionate. Se cambi il nome, il funzionamento non cambia. Se modifichi il testo della routine, verrà eseguita come qualsiasi altra routine, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e al massimo una bozza, non un’attività per ogni persona. In **Modifica**, tocca **Torna al modello** per ripristinare il testo originale.

## Cosa fa una routine

All’orario impostato, la tua Machine legge ciò che serve, come i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con il motivo oppure **Non ha funzionato** con il motivo. Un’esecuzione che termina senza un risultato viene considerata non riuscita, mai completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, indirizzi di pagine normali e siti noti. Non aprono mai un indirizzo inventato per includere ciò che hanno letto. Solo un modello può modificare le email, e solo ciò che confermi nella relativa attività.

Se il compito di una routine prevede di pubblicare un post o inviare un messaggio, la routine esegue tutto fino a quel passaggio e mostra una bozza, per esempio **Da pubblicare su X:**. Dopo un’esecuzione effettiva, la bozza diventa un’attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome descrive l’argomento e il canale di destinazione. Tocca **Dalla tua routine**, sotto il nome, per aprire la routine. Il pulsante indica il passaggio da eseguire, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se la tua Machine non può farlo al posto tuo, il pulsante apre la pagina in cui puoi procedere.

L’attività viene creata nell’area dell’account da cui partirà l’invio, per esempio Lavoro per l’account X della tua azienda, così non ti verrà chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, scelte in base a ciò che fa la routine. Le skill pertinenti vengono lette per intero. I risultati le elencano sotto **Usate:**. Una skill non può far sì che una routine invii o modifichi qualcosa.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. Tocca **Mostra altro** o il risultato per aprirlo.

Ogni esecuzione tiene conto del risultato precedente, così può indicare cosa è cambiato.

Dopo un’esecuzione riuscita, la tua Machine può creare da sola una procedura per le letture da ripetere ogni volta, per esempio quali email o modifiche a GitHub controllare. Le esecuzioni successive usano prima questa procedura, che è un semplice script, poi l’IA seleziona ciò che conta e lo riassume usando meno token. La procedura si limita a leggere. Se smette di funzionare, la routine legge autonomamente i dati e la corregge. La procedura compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta la più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e aspettano se il tuo piano IA ha poche risorse disponibili, come tutti i processi in background. Con **Esegui ora** la routine parte subito. Quando il risultato è pronto, compare sulla scheda.

## Modificare o interrompere una routine

Trovi queste opzioni nel menu ⋯ della routine. Con **Modifica** puoi cambiare il nome e le attività. La frequenza e i risultati precedenti restano invariati. Con **Cambia quando** puoi impostare una nuova frequenza a parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Da computer, puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta la routine con le nuove indicazioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

Con **Metti in pausa** la routine smette di essere eseguita finché non tocchi **Riprendi** sulla sua scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere al massimo 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se usi **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e il messaggio riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Ti mostra quali parti del testo della routine verranno modificate. La routine cambia solo quando tocchi **Cambiala**. Con **Lasciala così** non cambia nulla. Se la correzione riguarda solo quella bozza, non viene proposta alcuna modifica alla routine.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi a parole tue cosa deve fare la routine e la tua Machine si occupa del resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯ scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne ha già. **Recupera dati** esegue prima un comando nella cartella indicata, oppure nella cartella home se il campo è vuoto, per non più di un numero di secondi specificato. Ciò che stampa viene passato all’esecuzione. Se non hai inserito altre indicazioni, il risultato dell’esecuzione è ciò che stampa il comando.

**Verifica** riceve il risultato dell’esecuzione come input. Se il comando termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito dalla verifica. Lo stesso vale se non riesce un comando Recupera dati.

Ogni comando deve stare su una riga ed essere eseguito senza shell: niente pipe o variabili. Gli script sono tuoi e vengono impostati solo nel tuo pannello. Anche un’esecuzione di prova o **Provalo** esegue Recupera dati e lo segnala, ma non invia né conserva nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge senza modificarli e propone come routine quelli compatibili, sotto **Suggerito**. Ogni routine è stata eseguita una volta, così puoi vedere un risultato reale.

La tua Machine conserva le correzioni apportate al job ed esclude ciò che ha inviato o pubblicato. Se un job eseguiva uno script o leggeva dati raccolti da uno script, lo script viene aggiunto come Recupera dati. **Aggiungi** lo trasforma in una routine. Con **No, grazie** non ti verrà più chiesto di quel job. Se un job ti ricordava di fare qualcosa, su Attività compare invece la proposta di creare un’attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come faresti con qualsiasi routine. Usa **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia con le indicazioni attuali, così puoi vedere i risultati più recenti, per esempio dopo un fine settimana tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Puoi avere al massimo tre suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. Con **Tienilo**, restano attivi entrambi.

## In base alle tue attività

La tua Machine individua anche le attività che svolgi regolarmente e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga le richieste di assistenza aperte» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, per esempio email della scuola e delle attività extrascolastiche al tuo partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesto 4 volte di seguito» oppure «Inoltrate 6 email a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Pensa a un riepilogo del team, a una sintesi prima della riunione settimanale, a un riepilogo delle richieste di assistenza o dello sviluppo, a un aggiornamento sui tuoi numeri o a un riepilogo delle newsletter che ricevi.

Vengono proposte solo routine specifiche per te e chiaramente utili, per esempio un riepilogo delle notizie basato solo sulle tue newsletter, mai un riepilogo generico. Se non trova nulla di adatto, non viene mostrato alcun suggerimento.

La tua Machine controlla al massimo una volta al giorno e propone al massimo una nuova routine a settimana, senza inviare notifiche. Con **No, grazie**, non ti verrà più proposto quel suggerimento. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi regolarmente viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Un’[attività ricorrente](recurring.md) ti ricorda di fare qualcosa. Una routine è un’attività che la tua Machine svolge da sola e ti mostra. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
