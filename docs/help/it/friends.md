---
title: Amici e Network
area: fleet
summary: Aggiungi amici tramite nome utente, trova persone che conosci e che hanno una Machine e abbina una Machine sul tuo computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, machine/fleet/meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 91652e76e1d13cf1
---
## Amici

Aggiungi una persona inserendo il suo nome utente esatto, nella scheda **Fleet**, sotto Amici. Gli amici possono chiedere chi conosce una persona, ricevere informazioni utili per gli incontri e presentazioni tramite conoscenze, e vedere quando sei occupato, solo gli orari, mai i dettagli. I giorni per cui un calendario non fornisce informazioni risultano sconosciuti, mai liberi. Puoi rimuovere o bloccare un amico in qualsiasi momento.

## Trova le persone che conosci

In **Fleet**, sotto **Network**:

- «Controlla quali dei miei contatti hanno una Machine» suggerisce persone che conosci.
- «Permetti a chi ha la mia email di trovarmi» consente alle persone di trovarti.

Entrambe le opzioni sono attive per impostazione predefinita e disattivate al livello di sicurezza Prudente. Puoi disattivarle in qualsiasi momento. La tua scelta viene mantenuta. Le persone possono trovarti tramite l’email usata per accedere, sempre attiva, e gli indirizzi che hai collegato. Ognuno ha il proprio interruttore sotto **Trovabile da**, tranne gli indirizzi condivisi come info@, che restano disattivati finché non li attivi.

Quando attivi questa opzione, le persone che conosci compaiono subito come attività e ne compaiono altre man mano che si iscrivono. Per ciascuna puoi scegliere **Amico** e **Famiglia** (**Collega** per un collega), **Non ora** o **Non suggerire mai** dal menu ⋯. Dopo aver stretto amicizia, quella persona non viene più suggerita. **Lascia il Network** ti rimuove dal Network.

Le persone trovate mostrano **Ha una Machine** nell’elenco Persone. La ricerca controlla gli indirizzi presenti nei tuoi messaggi e quelli che hai aggiunto a una persona con **Modifica**. Se qualcuno si è iscritto con un altro indirizzo, aggiungilo al suo profilo. Nella pagina di una persona trovata, **Aggiungi come amico** invia la stessa richiesta di **Collega** (**Aggiungi come famiglia** si trova nel menu ⋯).

Per chi non ha una Machine, trovi **Invita su The Machine**. Si apre l’email che riceverà, in **Inviare questa email?**, la stessa prevista per qualsiasi attività, che puoi modificare. L’email non parte finché non premi **Invia ora**. Se chiudi la finestra, l’invito resta tra le attività. Se non hai una casella da cui inviare email, puoi scegliere **Copia** o **Apri nella tua email**.

Puoi usare anche i numeri di telefono: quelli delle chat WhatsApp con le persone a cui hai scritto o che hai incontrato, e quelli che hai aggiunto con **Modifica**. Il tuo numero WhatsApp collegato e i numeri indicati in Informazioni su di te ti rendono trovabile. Ognuno ha il proprio interruttore sotto **Trovabile da**. Un numero permette di trovare qualcuno solo se anche quella persona ha cercato te oppure se siete amici, così nessuno può provare dei numeri per vedere chi ha una Machine.

## Pianifica con altre Machine

Quando una persona con una Machine scrive «vediamoci la settimana prossima», la tua Machine chiede alla sua quali orari sono liberi e trova un momento adatto a entrambi, nel tuo orario di lavoro. Ricevete entrambi un’attività, ad esempio «Incontra Alex Example», con l’orario sotto. Tocca **Prenota**, **Altro orario** o **Non serve**. L’invito parte solo dopo che entrambi avete toccato **Prenota**.

Vengono condivise solo le fasce orarie libere o occupate, con crittografia end-to-end, per un massimo di 14 giorni e con intervalli di 15 minuti. Gli eventi privati risultano occupati. Una Machine può chiedere queste informazioni solo se vi siete scambiati email in entrambe le direzioni. Imposta l’opzione in **Cosa possono chiedere altre Machine alla mia**: **Libero/occupato per pianificare** o **Disattivata**, insieme alla durata delle riunioni, ai margini tra un incontro e l’altro e agli orari preferiti. Ogni richiesta compare in Movimenti (Activity), sotto Calendario.

Un orario risulta libero solo se lo indica il tuo calendario. La tua Machine non propone orari se non hai collegato un calendario, se non è stato possibile leggerlo da un giorno o se si tratta di date a più di 30 giorni. Gli eventi di un’intera giornata risultano occupati se contrassegnati come Occupato e non vengono mai considerati tali se contrassegnati come Libero. Un evento di un’intera giornata aggiunto da un’attività è Libero, a meno che tu non sia fuori o non sia già occupato in quei giorni. In tal caso, prima di aggiungerlo viene indicato come «occupato».

Se l’altra persona non ha una Machine o non risponde, la bozza dell’email include un link per scegliere uno dei tuoi orari liberi. La scelta diventa un’attività con **Prenota**. Non viene prenotato nulla finché non lo tocchi.

Un accesso con Google che [consente solo di leggere il tuo calendario](google-calendar.md#what-it-can-do) non permette di prenotare. In questo caso, la tua Machine non chiede disponibilità alla Machine dell’altra persona: il link viene inserito nella bozza dell’email. Quando l’altra persona sceglie un orario e tocca **Prenota**, ricevi un’email con l’orario, da controllare e inviare.

Il link mostra solo gli orari liberi, secondo le stesse regole, e nessun’altra informazione su di te. Scade quando l’incontro viene prenotato o dopo 14 giorni. Nell’email compare come «Scegli un orario». In fondo alla pagina compare «La Machine di Alex ha trovato questi orari. Prendi la tua.», insieme al tuo nome. Puoi disattivare questa opzione con **Piè di pagina nei link di prenotazione**. Ogni link e ogni scelta compaiono in Movimenti (Activity).

## Una Machine sul tuo computer

Per aggiungere al Network una Machine che gestisci tu:

1. Nella dashboard della tua Machine, apri **Impostazioni** e premi **Unisciti al Network**.
2. Nella pagina che si apre, accedi o crea un account, quindi conferma. La tua Machine rileva l’abbinamento automaticamente, senza riavviarsi.

Se il Network non riconosce più una Machine che avevi già abbinato, apri **Fleet** e premi **Abbina di nuovo**. Accedi e conferma nella pagina che si apre.

Puoi continuare a usare il metodo con codice: premi **Abbina una Machine self-hosted** nella pagina del tuo account su app.themachine.computer, poi esegui `assistant fleet-pair` con il codice sul tuo computer e riavvia. Il codice può essere usato una sola volta ed è valido per 15 minuti.

Puoi avere fino a 5 Machine per account. Puoi scollegarle da lì.
