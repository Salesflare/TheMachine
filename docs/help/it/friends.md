---
title: Amici e Network
area: fleet
summary: Aggiungi amici con il loro nome utente esatto, trova persone che conosci e che hanno una Machine e abbina una Machine sul tuo computer.
covers: friends
code: friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 4f82081fc7f80489
---
## Amici

Aggiungi una persona inserendo il suo nome utente esatto, nella scheda **Fleet**, sotto Amici. Gli amici possono chiedere chi conosce una persona, avere informazioni utili per gli incontri e presentazioni tramite contatti in comune, e vedere quando hai impegni (solo gli orari, mai i dettagli). I giorni che il calendario non indica risultano sconosciuti, mai liberi. Puoi rimuovere o bloccare un amico in qualsiasi momento.

## Trova persone che conosci

In **Fleet**, sotto **Network**:

- «Controlla quali dei miei contatti hanno una Machine» suggerisce persone che conosci.
- «Consenti a chi ha la mia email di trovarmi» permette alle persone di trovarti.

Entrambe le opzioni sono attive per impostazione predefinita e disattivate al livello di sicurezza Careful. Puoi disattivare ciascuna opzione in qualsiasi momento: la tua scelta viene mantenuta. Le persone possono trovarti tramite l’email con cui accedi (sempre attiva) e gli indirizzi che hai collegato, ciascuno con il proprio interruttore sotto **Trovabile da**. Gli indirizzi condivisi, come info@, restano disattivati finché non li attivi.

Quando attivi l’opzione, le persone che conosci compaiono subito come attività e poi man mano che si iscrivono. Per ciascuna puoi scegliere **Amico** e **Famiglia** (**Collega** per un collega), **Non ora** e **Non suggerire mai** nel menu ⋯. Una volta diventati amici, non ti verranno più suggeriti. **Lascia il Network** ti rimuove dal Network.

Le persone che trova hanno l’indicazione **Ha una Machine** nell’elenco Persone. Controlla gli indirizzi nei tuoi messaggi e quelli che hai aggiunto a una persona con **Modifica**. Se qualcuno si è registrato con un altro indirizzo, aggiungilo al suo contatto. Nella pagina di una persona trovata, **Aggiungi come amico** invia la stessa richiesta di Collega (**Aggiungi come famiglia** è nel menu ⋯).

Per chi non ha una Machine, puoi scegliere **Invita su The Machine**: si apre l’email che riceverà, nella schermata **Inviare questa email?**. È la stessa email usata per qualsiasi attività e puoi modificarla. Non viene inviata finché non premi **Invia ora**. Se chiudi la schermata, l’invito resta tra le attività. Se non hai una casella da cui inviare, puoi scegliere **Copia** o **Apri nella tua email**.

Contano anche i numeri di telefono: quelli delle chat WhatsApp con le persone a cui hai scritto o che hai incontrato, e quelli che hai aggiunto con **Modifica**. Il tuo numero WhatsApp collegato e i numeri in Informazioni su di te ti rendono trovabile, ciascuno con il proprio interruttore sotto **Trovabile da**. Un numero permette di trovare qualcuno solo se anche quella persona ti ha cercato o se siete amici, così nessuno può provare numeri per scoprire chi ha una Machine.

## Pianificare con altre Machine

Quando una persona con una Machine scrive «vediamoci la prossima settimana», la tua Machine chiede alla sua quando sei libero e trova un orario che vada bene a entrambi, nel tuo orario di lavoro. Ricevete entrambi un’attività, ad esempio «Incontra Alex Example», con l’orario indicato sotto. Tocca **Prenota**, **Altro orario** o **Non serve**. L’invito viene inviato solo dopo che entrambi avete toccato Prenota.

Viene condivisa solo la disponibilità, senza dettagli, con crittografia end-to-end, per un massimo di 14 giorni e con intervalli di 15 minuti. Gli eventi privati risultano come impegni. Una Machine può chiedere la disponibilità solo se vi siete scritti entrambi via email. Imposta l’opzione sotto **Cosa possono chiedere altre Machine alla mia**: **Libero/occupato per pianificare** oppure **Disattivata**, insieme alla durata degli incontri, all’intervallo tra un incontro e l’altro e agli orari preferiti. Ogni richiesta compare in Attività, sotto Calendario.

Un orario risulta libero solo se lo indica il calendario. La tua Machine non propone orari se non hai collegato un calendario, se non è riuscita a leggerlo per un giorno o se la data è oltre 30 giorni nel futuro. Gli eventi di un’intera giornata contano come impegni se sono contrassegnati come Occupato, mentre quelli contrassegnati come Libero non contano mai. Un evento di un’intera giornata aggiunto da un’attività è Libero, a meno che tu non sia in ferie o abbia già impegni in quei giorni: in quel caso, prima di aggiungerlo viene indicato come «occupato».

Se l’altra persona non ha una Machine o non risponde, la bozza dell’email contiene un link che le permette di scegliere uno dei tuoi orari liberi. La scelta diventa un’attività con **Prenota**. Non viene prenotato nulla finché non tocchi il pulsante.

Il link mostra solo gli orari liberi, secondo le stesse regole, e nessun’altra informazione su di te. Scade quando l’incontro viene prenotato o dopo 14 giorni. Nell’email appare come «Scegli un orario». In fondo, la pagina dice «La Machine di Alex ha trovato questi orari. Attiva la tua Machine.», con il tuo nome. Puoi disattivare questa frase con **Piè di pagina nei link di prenotazione**. Ogni link e ogni scelta compaiono in Attività.

## Una Machine sul tuo computer

Per aggiungere al Network una Machine che gestisci tu:

1. Nella dashboard della tua Machine, apri **Impostazioni** e premi **Unisciti al Network**.
2. Nella pagina che si apre, accedi (o crea un account) e conferma. La tua Machine rileva la modifica automaticamente, senza riavviarsi.

Se il Network non riconosce più una Machine che avevi già abbinato, apri **Fleet** e premi **Abbina di nuovo**. Accedi e conferma nella pagina che si apre.

Puoi anche usare il metodo con codice: nella pagina del tuo account su app.themachine.computer premi **Abbina una Machine self-hosted**, poi esegui `assistant fleet-pair` con il codice sul tuo computer e riavvia. Il codice può essere usato una sola volta ed è valido per 15 minuti.

Puoi avere fino a 5 Machine per account. Puoi disconnetterle da lì.
