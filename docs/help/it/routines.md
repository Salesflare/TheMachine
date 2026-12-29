---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: fa6e650f133e1c9e
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario è quello impostato sulla tua Machine. Alla prima esecuzione viene assegnato un nome breve.

Con **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi, con **Aggiungi**, la routine viene attivata e si ripete secondo la frequenza scelta; con **Cambia** puoi provare altre parole o un nome nuovo, mentre con **Annulla** la elimini.

## Chiederne una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Talk](talk-live.md), basta chiedere: «possiamo ripeterlo ogni settimana?», «tieni d’occhio questa cosa», «fallo ogni primo lunedì fino al 15 giugno». La routine viene attivata subito, senza un’esecuzione di prova, e la chat ne mostra il nome, la frequenza e la prossima esecuzione, con **Apri** e **Cambia**.

Una routine richiesta per un’attività si basa su quell’attività: a ogni esecuzione legge il risultato dell’attività e a chi hai già scritto, così nessuno riceve due volte lo stesso messaggio. L’attività mostra «Si ripete ogni mercoledì», anche quando è completata. Tocca la frase per aprire la routine.

Quando un’esecuzione deve preparare dei messaggi, fino a tre vengono raccolti in un’attività, pronti da leggere e **Invia**. Non parte niente da solo. Se il risultato non include un messaggio, ricevi una notifica; se non ci sono novità, la routine non ti disturba.

Puoi chiedere informazioni sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «spostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è programmato, è così: The Machine controlla la risposta rispetto alle tue routine prima di mostrartela.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla se ci sono già segnalazioni su GitHub e prepara un messaggio di risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

L’esecuzione di prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero attivata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi alcune centinaia di messaggi e indica fino a quando è riuscita a risalire; se i messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando. Con **Verifica con la cronologia** sulla scheda puoi ripetere il controllo. Sulla scheda compaiono **Quando** e la descrizione di cosa succede, al posto della frequenza.

Con **Prova sul caso più recente** la routine viene eseguita davvero sul messaggio più recente trovato e mostra il risultato, compreso cosa ha letto e cosa ha ignorato. Non invia né salva nulla. **Prova sul caso successivo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skill. Sulla scheda compare il nome della skill.

La routine controlla email e chat, a meno che tu non indichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quei mittenti. Indica un’azienda, Lavoro o Personale per limitare la ricerca a quell’ambito.

Controlla solo i messaggi arrivati dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi che arrivano inizialmente quando colleghi un account, sui tuoi messaggi o su contenuti creati da The Machine, come le bozze di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno attivata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha appreso lì. Le bozze vengono messe in un’attività, come per qualsiasi altra routine.

Prima vengono applicati i controlli più semplici: tipo di messaggio, mittente e ambito. Solo quando le tue parole richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una stessa conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack vale come una conversazione; un canale viene suddiviso in thread. Una nuova risposta del cliente in una conversazione su Intercom vale come un nuovo messaggio, che viene letto dal modello più piccolo.

Se un’esecuzione è ancora in attesa, include i nuovi messaggi arrivati nella stessa conversazione. Se arrivano messaggi in più conversazioni contemporaneamente, ognuna avvia una propria esecuzione, una dopo l’altra.

La scheda indica quante esecuzioni al giorno può avviare: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando ha esaurito le esecuzioni della giornata, la scheda mostra «In pausa per oggi» e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Anche con Nessun limite, restano validi il limite giornaliero di messaggi controllati dal modello più piccolo e il tuo budget di utilizzo. Si applica anche il budget giornaliero di utilizzo della singola routine: quando si esaurisce, la routine viene messa in pausa fino al giorno dopo.

Con **Cambia quando** puoi passare da una frequenza a una regola del tipo «ogni volta che…». **Metti in pausa** interrompe i controlli. Dopo **Riprendi**, la routine riparte dai messaggi che arrivano da quel momento in poi.

## Modelli

In fondo a Routine, nella sezione **Modelli**, con **Aggiungi** attivi una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni come per qualsiasi routine; con **Modifica** puoi cambiarle o modificarne il nome.

In fase di test, quindi potresti non vederle ancora: su una nuova Machine, Compleanni, Abbonamenti e prove e Scoperte possono essere già attive. Ognuna si attiva da sola quando trova qualcosa di cui occuparsi: un compleanno, addebiti nelle email più vecchie oppure qualcosa da cercare, se è disponibile un’IA che può fare ricerche sul web.

Sulla scheda di una routine attivata automaticamente compare **The Machine l’ha attivata per te**. La prima attività include **Disattiva**. Una routine che hai già avuto, messo in pausa o fermato non si riattiva mai da sola.

Se hai collegato GitHub o Stripe, l’elenco inizia con un esempio di routine attivata da un evento:

- «Ogni volta che un controllo non riesce su main in GitHub, dimmi cosa si è rotto e perché»
- «Ogni volta che un pagamento Stripe non riesce, prepara una email cordiale per il cliente»

Con **Aggiungi** viene prima mostrato il risultato della verifica con la cronologia. Tocca **Aggiungi** anche lì per salvare la routine. Le informazioni che ti fornisce sono sulla scheda e in una notifica; le bozze vengono messe in un’attività. L’esempio scompare quando una tua routine viene eseguita su quel servizio.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le attività compare una riga con il numero di newsletter e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente almeno 5 email nello spam. **Attiva** la aggiunge come farebbe **Aggiungi** qui. Con **No, grazie** non verrà più proposta; non verrà riproposto neanche un modello che avevi già.

**Pulizia newsletter** crea un’attività per ogni ambito (lavoro e personale) con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link diretto nell’email oppure, se l’invio è attivo, invia un’email di disiscrizione dal tuo indirizzo. Altrimenti The Machine si disiscrive dalla pagina della lista usando il proprio browser. Dovrai occuparti tu di eventuali accessi, captcha o scelte sulla pagina: la riga spiega il motivo e include **Apri la pagina di disiscrizione**.

Vuoi evitare che una lista crei attività, ma continuare a riceverne le email? Nella chat di una newsletter della lista, scrivi «Non serve creare un’attività per nulla di questa lista».

Le ricevute, gli ordini e le notifiche di pagamento vengono ignorati. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono attribuite a chi le ha scritte e non ti disiscrivono mai dal gruppo. Se il mittente non ha una propria opzione di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** controlla ogni ora se nella posta ci sono email di mittenti sconosciuti che hanno superato il filtro antispam. Quelle che sembrano spam aspettano in un’unica attività. Scegli **Spam** o **Non è spam**: Outlook sposta lo spam nella Posta indesiderata, Gmail lo contrassegna come spam. Le nuove email si aggiungono alla stessa attività finché è aperta. Per un mittente che hai già contrassegnato come spam, **Spam** è già selezionato.

Lo spostamento automatico dello spam è in fase di test, quindi potresti non averlo ancora. Se è attivo, lo spam evidente viene spostato nella cartella spam senza chiederti conferma (Posta indesiderata in Outlook): offerte inviate a tutti, truffe, tentativi di phishing, fatture false e email di mittenti che hai già contrassegnato come spam in quella casella. Non viene eliminato nulla. Le email di persone che conosci non vengono mai spostate, né quelle ricevute tramite una lista o un gruppo.

Le email che potrebbero interessarti aspettano nell’attività, ciascuna con una breve spiegazione: qualcosa nel tuo settore, un articolo di stampa, un evento o un messaggio scritto apposta per te da una persona reale.

La scheda della routine mostra, in **Spostato nello spam**, le email spostate negli ultimi 30 giorni, dalla più recente: mittente, oggetto e motivo. Con **Non è spam** l’email torna nella posta in arrivo e il mittente non verrà più spostato. Lo stesso succede se la sposti fuori dallo spam nella tua casella. Dopo aver selezionato **Non è spam**, la routine ti chiede di nuovo informazioni su quel tipo di email per una settimana.

Vengono spostate al massimo 25 email al giorno; le altre finiscono nell’attività. Non ricevi notifiche: il riepilogo del mattino indica in una riga quante email sono state spostate.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, le email non possono essere spostate nello spam. In quel caso, l’attività mostra le email: **Spam** apre un link per contrassegnarle in Gmail e The Machine non ti chiede più di quel mittente. Se non hai collegato un account di posta, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. Un «Re:» viene considerato una conversazione solo se hai scritto in quel thread. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, mai al gruppo.

Non ti verrà più chiesto né verranno spostate altre email nella stessa casella dei mittenti per cui hai selezionato **Non è spam**. Anche le email che hai spostato manualmente nello spam aiutano la routine a riconoscere messaggi simili.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite gruppi o liste di distribuzione vengono valutate da zero ogni volta.

Le email di un’attività di pulizia non cambiano finché non confermi nell’attività o non dici di sì in [Talk](talk-live.md). Tocca un mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Aprendo una newsletter, le immagini vengono caricate. Da Pulizia spam le immagini esterne non vengono caricate, quindi il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare dei mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

### Pulizia della posta in arrivo

È in fase di test, quindi potresti non vederla ancora. Sostituisce Pulizia newsletter e Pulizia spam: una sola routine e un’attività per tutte le tue caselle. L’attività è in Personale e ogni riga indica **Lavoro** o **Personale**.

La scheda ha quattro opzioni: **Segna come spam**, **Annulla l’iscrizione alle newsletter**, **Archivia ciò che non richiede attenzione** e **Leggi, riepiloga e poi archivia**. Quando la aggiungi, sono attive tutte tranne l’ultima. Se una casella è in sola lettura, l’opzione lo indica: devi contrassegnare tu lo spam e non viene archiviato nulla.

Ogni riga viene inclusa nella pulizia, a meno che tu non prema **Tieni**. La riga spiega perché è stata inclusa, per esempio «Mai aperta, 12 questo mese». Per una newsletter che apri spesso, **Tieni** è già selezionato. Tocca una riga per leggere l’email. Per lo spam, le immagini web restano disattivate.

Se **Segna come spam** è attivo, lo spam evidente può essere spostato automaticamente nella cartella spam, come con Pulizia spam. La scheda elenca ogni email per 30 giorni, con **Non è spam** per ripristinarla. Nell’attività compare solo lo spam su cui non è sicura.

Il resto resta in attesa finché non premi **Pulisci**. Con **Annulla** ripristini tutto per un giorno, tranne le disiscrizioni, che sono definitive. Le nuove email trovate si aggiungono alla stessa attività finché è aperta. L’attività mostra fino a 25 righe; le altre arrivano in seguito.

**Archivia ciò che non richiede attenzione** propone newsletter ed email automatiche che hai lasciato non lette per 3 giorni, da mittenti che apri raramente. Non include mai email di persone che conosci o contrassegnate con una stella. Esclude anche tutto ciò che sembra una fattura, un avviso di sicurezza, una prenotazione o una domanda.

**Leggi, riepiloga e poi archivia** è pensato per le newsletter che leggi, ma che non hai ancora avuto modo di aprire: al massimo 8 al giorno, ognuna riassunta in due righe nell’attività.

Una conversazione con qualcosa ancora in sospeso resta nella posta in arrivo: un’altra attività, una promessa, una risposta da inviare o un messaggio più recente che non hai ancora visto. Prima di archiviare, controlla di nuovo; la riga indica che la conversazione è rimasta nella posta in arrivo.

Se scegli **Tieni** per lo spam o una newsletter, quel mittente non verrà più proposto. Per l’archiviazione, questo vale dopo tre volte.

Se usavi Pulizia newsletter o Pulizia spam, vengono trasferite automaticamente, mantenendo attive solo le rispettive opzioni. Le decisioni sui mittenti restano valide e una routine in pausa resta in pausa. Se avevi modificato le istruzioni di una routine, questa resta invariata e sulla sua scheda trovi **Sposta in Pulizia della posta in arrivo**.

Quando hai deciso cosa fare per tutti i mittenti, l’attività risulta completata e mostra **Segna come completata**.

**Riepilogo giornaliero** raccoglie in un’unica attività, una volta al giorno, le poche parti delle newsletter che vale la pena leggere. Per ognuna spiega in una riga perché è importante per te. Tocca una notizia per leggere l’email o usa **Apri nella tua posta**. Solo newsletter: mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai contenuti che hai già letto. Se non c’è nulla di interessante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, contrassegni con una stella o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** su ogni suggerimento. Gli argomenti che seleziona si trovano sulla scheda della routine, in **Più su** e **Meno su**. Rimuovi un argomento con × o aggiungine uno tu. Quelli tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda su quei contenuti, entro un limite giornaliero per contenere i costi. Con **Cambia quando** imposti l’orario. Quando modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona cara il cui compleanno è oggi: le persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nel canale in cui parlate di solito, come la chat WhatsApp o il thread email, nella sua lingua. Il messaggio parte solo quando lo invii. Chi ha già ricevuto i tuoi auguri oggi non genera un’attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi compleanno di Google e il calendario Compleanni, che viene letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in autonomia e da un campo data chiamato Birthday per una persona nel Graph. Se non è ancora stato trovato alcun compleanno, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa**: The Machine apre Facebook nel proprio browser, scorre la pagina finché non vengono caricati tutti i mesi e legge il nome e la data di nascita di ogni amico. Mostra quanti ne ha trovati e chi corrisponde a persone nel tuo Graph, confrontando nome e cognome. I nomi associati a più di una persona vengono ignorati e indicati nell’elenco.

Solo con **Salva** i compleanni vengono aggiunti alla pagina di ogni persona, insieme alla foto profilo Facebook se la persona non ne ha già una. I compleanni e le foto che aggiungi tu restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non lo ha fatto, tocca **Accedi a Facebook** nell’attività e accedi; una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. Con **Aggiungi … come contatti personali** puoi aggiungerli tutti insieme, anche dopo aver toccato Salva: ognuno avrà nome e compleanno e non verrà mai condiviso con una Fleet di lavoro. I nomi già presenti nel tuo Graph, o di persone che avevi eliminato in modo permanente, vengono ignorati. I promemoria dei compleanni arrivano solo per le persone a cui scrivi.

Con **Annulla** nell’attività vengono rimosse proprio quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso se sta per finire una prova o se il prezzo aumenta. Mostra solo quelli di cui è sicura. Se non trova nulla, non viene creata un’attività. Se hai attivato [Scartoffie](admin.md), gli abbonamenti compaiono anche nel relativo elenco.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Gli abbonamenti che tieni non verranno più mostrati, a meno che il prezzo non cambi. Con **Disdici** trovi la pagina di disdetta o una bozza per chiedere la cancellazione, che verrà inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività quando un periodo di prova o un rinnovo viene addebitato entro 7 giorni.

Per gestire l’abbonamento sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine esegue la procedura nel proprio browser e aspetta la tua conferma per qualsiasi cosa non inclusa nella richiesta (vedi [Fallo](do-it.md)).

**Restare in contatto** ti invita ogni tanto a scrivere a una persona cara, ma solo quando c’è un motivo concreto. Sulla scheda, scegli le persone da una breve lista di contatti con cui scambi messaggi da mesi, in entrambe le direzioni. Oppure tocca **Qualcun altro** per cercare nel Graph un’altra persona per nome o indirizzo. Premi Invio per aggiungere il primo risultato e Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Rimuovi una persona con ×.

L’invito compare solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora da mantenere o un messaggio a cui non hai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data insieme agli ultimi messaggi. L’attività include il motivo e un breve messaggio nella lingua della persona, preparato nel canale in cui parlate di solito. Il messaggio parte solo quando lo invii. Se non c’è nulla da dire, non viene creata un’attività.

Vengono inviati al massimo due inviti a settimana, uno per persona al mese, e nessuno a una persona con cui hai parlato di recente. Se selezioni **Non serve** su un invito, la routine aspetta più a lungo prima di proporti quella persona, e ogni volta aspetta ancora di più.

La routine non invia notifiche e resta nell’ambito personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (ciò che è arrivato sui tuoi account di lavoro o una promessa o un fatto legati al lavoro) e, se puoi, prepara il messaggio in una conversazione personale.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che preferisci, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, come «sotto i 300, entro 30 km, niente “da riparare”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore, la routine apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Il prezzo, la distanza e le parole da escludere vengono controllati prima, con codice semplice.

Ogni nuovo annuncio che supera i filtri viene aperto. La tua IA ne valuta le condizioni in base alla foto e alla descrizione, e valuta il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un giudizio in una riga. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi annunci si aggiungono in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni interessanti durano poco. Quando la segni come completata, il prossimo annuncio crea una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia niente.

La routine rispetta i limiti per contenere i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per volta con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno, considerando tutte le tue ricerche. Per ogni controllo pone alla tua IA una sola domanda breve e allega una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti tutti gli altri, così le esecuzioni successive mostrano solo le novità.

Se il sito chiede di accedere, mostra un controllo antispam o impedisce la lettura, l’attività te lo segnala con **Apri**, per visualizzarlo nel browser di The Machine. Accedi o supera il controllo tu, nel browser; la prossima esecuzione riproverà a leggere la pagina. The Machine non accede né supera i controlli al posto tuo e non contatta mai i venditori, non fa offerte e non acquista.

Con **Modifica ricerca** sulla scheda della routine puoi inserire un nuovo indirizzo o modificare i filtri; con **Cambia quando** puoi scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli acquisti che fai regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che un articolo serva di nuovo, crea un’attività con l’articolo, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

Con **Paga sul sito** si apre [la pagina di pagamento del negozio](shop.md) con lo stesso articolo e la stessa quantità, quando The Machine può verificare che corrispondano. Altrimenti si apre la pagina dell’articolo. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo a intervalli regolari, quindi un acquisto singolo o un intervallo insolito non crea un’attività. Per ora la routine legge gli ordini dei negozi che usano Shopify. La tua IA legge solo le nuove email degli ordini di quei negozi, con una breve domanda per esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso articolo chiude l’attività aperta.

**Unire i puntini** mette a confronto i thread recenti una volta a settimana, per individuare attività che emergono solo collegando thread diversi. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi che collega e una bozza o un piano pronto. Lavoro e Personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività riguarda già l’argomento, non viene creata un’attività. I thread già collegati non vengono collegati di nuovo. Se non trova nulla di chiaro, la routine mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi in una settimana pone alla tua IA solo alcune brevi domande. **Esegui ora** avvia subito la routine. Con **Provalo** in **Modifica** puoi vedere cosa creerebbe senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri), anche tra servizi diversi: un messaggio WhatsApp può cambiare il senso di un’email di qualche mese prima. Lavoro e Personale non vengono mai confrontati. La funzione non è ancora disponibile per tutti: compare in Modelli solo sulle Machine su cui è stata attivata.

Una funzione che hai lanciato potrebbe aver superato un’obiezione di un potenziale cliente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che avevi spiegato potrebbe basarsi su un presupposto ormai superato.

L’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo», e include entrambi i messaggi e una bozza o un confronto.

Anche un nuovo lavoro di una persona conta, se LinkedIn segnala che è passata a un’altra azienda e le sue parole precedenti danno un motivo per scriverle ora, per esempio «il mio responsabile non ha approvato il budget». Al massimo viene proposta una persona a settimana, con un breve messaggio già pronto. Il solo cambio di lavoro non crea un’attività. La funzione è disponibile solo dove viene letto Restare in contatto di [LinkedIn](linkedin.md#job-changes-and-birthdays).

Non viene inviato nulla automaticamente. I messaggi di aggiornamento, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. Se selezioni **Non serve**, la routine esclude quel thread precedente, anche se arriva un altro aggiornamento. Controlla un campione, al massimo quattro attività a settimana, quindi potrebbe non trovare tutte le corrispondenze. Con **Ferma** interrompi i controlli.

**Scoperte** cerca sul web, una volta a settimana, informazioni che potrebbero cambiare il tuo modo di agire: un finanziamento o una scadenza utile per il tuo lavoro, una norma che riguarda un progetto, uno strumento migliore per un problema segnalato nelle tue attività. La ricerca si basa sui tuoi progetti, sulle attività che lasci aperte per giorni, su ciò che la routine ha imparato su di te e sugli interessi del tuo riepilogo. Spesso non trova nulla, e in quel caso non viene creata un’attività.

Lavoro e Personale vengono controllati separatamente. Ogni risultato è un’attività discreta nell’ambito corrispondente, con una breve spiegazione e i link alle fonti. Non cerca due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Con **Non serve** e una motivazione puoi indirizzare la ricerca; due attività sullo stesso argomento la interrompono. Con **Fallo** su un risultato, la routine si limita a leggere e preparare bozze: per registrarsi o inviare qualcosa aspetta il tuo consenso.

Le ricerche contengono solo parole semplici in inglese, parole tratte dagli argomenti del tuo riepilogo e l’anno corrente o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi indirizzano la ricerca, ma la routine continua a usare il proprio codice e non modificano mai cosa può includere una ricerca.

Se non può fare ricerche, la scheda lo spiega e indica cosa attivare: un’IA che può cercare sul web oppure **Cerca i contatti di lavoro** in **Impostazioni**, nella sezione Sicurezza. Quest’ultima opzione è disattivata con [Prudente](security-levels.md).

Le ricerche passano dal servizio di ricerca web già disponibile sulla tua Machine: il tuo account ChatGPT o Claude oppure un provider di ricerca che hai configurato in OpenClaw, se disponibile. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

L’IA inclusa e una chiave API non possono eseguire ricerche. In quel caso non viene cercato nulla, non viene usata l’IA e il risultato spiega cosa serve per attivare la funzione.

Finché una routine di un modello conserva le istruzioni del modello, viene eseguita con il proprio codice, senza usare il tuo piano IA (Pulizia spam elenca prima in codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ce ne sono; Restare in contatto chiede informazioni solo su una o due persone selezionate). Se cambi il nome, le istruzioni restano invariate. Quando modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email; una Pulizia spam modificata non sposta nulla da sola. Compleanni, se modificata, mostra il risultato e al massimo una bozza, non un’attività per persona. Con **Torna al modello** in **Modifica** ripristini le istruzioni originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge le informazioni necessarie, come messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato è indicato come **Pronta**, **Niente di nuovo** (con una spiegazione) o **Non ha funzionato** (con una spiegazione). Un’esecuzione che termina senza un risultato è considerata non riuscita, mai completata.

Le routine leggono soltanto: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate in ciò che leggono o in una ricerca, gli indirizzi semplici delle pagine e i siti conosciuti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare la posta: le modifiche che confermi nella relativa attività e lo spam evidente, se è attivo lo spostamento automatico.

Quando il compito di una routine prevede di pubblicare o inviare un messaggio, la routine arriva fino a quel passaggio e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione reale, la bozza viene aggiunta a un’attività da approvare; un’esecuzione di prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio da eseguire, per esempio **Prepara il post**: prepara il contenuto ma non lo pubblica. Puoi pubblicarlo dal risultato; se The Machine non può farlo al posto tuo, il pulsante apre la pagina giusta.

L’attività viene assegnata all’ambito dell’account da cui partirà, per esempio Lavoro per l’account X della tua azienda, quindi non ti chiede mai di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine: vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Utilizzato:**. Una skill non può mai far inviare messaggi o modificare contenuti a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo eventuali suggerimenti. I risultati lunghi vengono compressi in un’anteprima breve. Con **Mostra altro**, o toccando l’anteprima, puoi aprirli.

Ogni esecuzione conosce il risultato precedente, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può preparare una ricetta per le letture che si ripetono, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima usando codice semplice; poi l’IA seleziona ciò che conta e lo riassume, usando meno token. La ricetta si limita a leggere; se smette di funzionare, la routine legge da sola e la corregge. La ricetta compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o occupata, le esecuzioni perse non si accumulano: ne viene eseguita una sola, la più recente. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

La routine inizia entro circa un minuto dall’orario impostato. Se due routine devono essere eseguite alla stessa ora, partono una dopo l’altra. Come per tutti i processi in background, aspettano se l’utilizzo del tuo piano IA è basso.

Su un computer di piccole dimensioni con OpenClaw, una routine può attendere fino a mezz’ora che finisca un controllo dei tuoi messaggi.

Con **Esegui ora** la routine parte subito, prima delle esecuzioni programmate; il risultato appare sulla scheda quando è pronto. Se si blocca o non può partire quel giorno, viene segnalata come non riuscita e la prossima esecuzione riprova.

Se un’esecuzione viene interrotta, per un riavvio, una perdita di connessione o un servizio IA troppo occupato, la tua Machine prova a ripeterla nella stessa giornata: dopo 1, 10, 30 e 120 minuti, e al raggiungimento del limite del tuo piano IA, quando si libera spazio. La scheda indica quando. Rimane comunque l’unica esecuzione della giornata, quindi non ricevi mai due risultati. Non vuoi aspettare? Premi **Esegui ora**.

Se continua a non funzionare o il giorno è finito, la scheda spiega il motivo. Con **Esegui ora** puoi riprovare; per una routine attivata da un evento, tocca **Esegui di nuovo**.

## Modificare o interrompere una routine

Trovi queste opzioni nel menu ⋯ della routine. Con **Modifica** cambi il nome e le istruzioni; la frequenza e i risultati ottenuti restano invariati. Con **Cambia quando** imposti una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**; su un computer, anche Esc o un clic all’esterno annullano le modifiche.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e ne mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine; le esecuzioni saltate durante la pausa non vengono recuperate. Con **Ferma** interrompi una routine definitivamente.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se in un’attività della routine tocchi **Chiedi modifiche** o scrivi nella chat, e la tua richiesta vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**, sia nell’attività sia nella chat, sotto la risposta. Vengono mostrate le modifiche alle istruzioni della routine, che cambierà solo quando tocchi **Cambiala**. Con **Lasciala così** non viene modificata. Se la modifica riguarda solo quella bozza, non viene mostrata alcuna opzione.

## Avanzate: passaggi di script

Non serve scrivere script: spiega con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo quando la routine ne contiene. **Recupera dati** esegue prima un comando nella cartella specificata (la cartella iniziale se non ne indichi una), per il numero di secondi indicato. Il risultato del comando viene fornito alla routine. Se non specifichi altre istruzioni, il risultato del comando diventa il risultato dell’esecuzione.

Dopo due esecuzioni fallite allo stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella o non è accessibile, oppure se manca una pagina di ricerca. Se è così, te lo segnala una volta e aspetta. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Una routine che hai messo in pausa resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non sospendono una routine. **Provalo** non conta tra le due esecuzioni fallite.

**Verifica** riceve il risultato dell’esecuzione come input. Se restituisce un errore, l’esecuzione mostra **Non ha funzionato** con il messaggio della verifica. Lo stesso vale se non riesce il comando Recupera dati.

Ogni comando deve stare su una sola riga e viene eseguito senza shell: non usare pipe o variabili. Gli script sono tuoi e vengono impostati solo sulla tua dashboard. Anche un’esecuzione di prova e **Provalo** eseguono Recupera dati e lo indicano; non inviano né salvano comunque nulla. Una routine non invia mai nulla, quindi i passaggi di script devono limitarsi a leggere.

## Dai job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge (non li modifica mai) e propone quelli adatti come routine, sotto **Suggerito**. Ognuno è già stato eseguito una volta, quindi puoi vedere un risultato reale.

Le correzioni che hai apportato al job vengono mantenute, mentre ciò che il job ha inviato o pubblicato viene escluso. Se il job ha eseguito uno script o ha letto dati raccolti da uno script, lo script viene incluso come Recupera dati. Con **Aggiungi** lo trasformi in una routine; con **No, grazie** la routine non ti chiederà più di quel job. Se il job ti ricordava di fare qualcosa, in To-do viene proposta invece un’attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi altra routine con **Modifica** e **Cambia quando** nel menu ⋯. Con **Esegui di nuovo** lo esegui subito con le istruzioni attuali per vedere risultati più recenti, per esempio dopo un weekend tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Se in passato la chat di un’attività ha creato un job di questo tipo, viene proposto anche sotto **Suggerito**, con un link all’attività. In questo caso, con **Aggiungi** il vecchio job viene disattivato nello stesso momento, così non viene eseguito due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**; puoi riattivarlo in OpenClaw. Con **Tienilo** entrambi continuano a essere eseguiti.

## In base alle tue attività

La tua Machine rileva anche le attività che svolgi regolarmente e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una per volta alla stessa persona, come le email della scuola e delle attività extrascolastiche che inoltri al partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesta 4 volte di seguito» o «6 email inoltrate a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo del team, un promemoria prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

La routine propone solo attività specifiche per te e chiaramente utili: un riepilogo di notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non mostra suggerimenti.

Controlla le tue attività al massimo una volta al giorno e propone al massimo una nuova routine a settimana, senza notifiche. Con **No, grazie** non te la ripropone. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, quindi Lavoro e Personale non vengono mescolati. Tutto resta sulla tua Machine. Se chiudi un’attività regolarmente, viene proposta invece come attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) viene riproposta. Se lo fa la tua Machine, si tratta di una routine, anche quando devi ancora approvare ciò che ha preparato. Se la richiesta arriva in chat, la routine sceglie l’opzione giusta. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono arenate».
