---
title: Invia più tardi
area: cards
summary: Premi **Invia più tardi** accanto a **Invia ora** per programmare un’email o un messaggio. Lo approvi subito e scegli quando inviarlo. Se ti scrivono prima, torna in attesa della tua approvazione.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: 3e17c1f6bcb517e7
---
## Programmare un messaggio

Nella finestra in cui controlli un messaggio, premi **Invia più tardi** accanto a **Invia ora**. Scegli **Tra 2 ore**, **Domani**, **Lunedì** o **Scegli una data**, poi **Salva l’orario**. Il messaggio viene inviato esattamente come l’hai visto, all’orario scelto nel tuo fuso orario. In una finestra di risposta, premi la freccia accanto al pulsante di invio.

Una risposta programmata dalla [conversazione di un’attività](cards.md) viene conteggiata per quell’attività solo quando viene inviata.

Funziona con email, Slack, WhatsApp, Telegram, Signal, iMessage, Teams e Intercom. Non funziona con LinkedIn e X, perché la tua Machine non può controllare se è arrivato un nuovo messaggio subito prima dell’invio, né con le risposte nei documenti.

La trovi anche in **Nuova email**. Se controlli più messaggi insieme, vengono inviati tutti all’orario scelto.

## Mentre è in attesa

L’attività compare in **Torna più tardi** e nel [Calendario](calendar.md) del giorno scelto, con il messaggio e l’orario di invio: «Invio gio 26 nov, 09:30». **Invia ora** lo invia subito, **Cambia orario** ti permette di sceglierne un altro e **Annulla** lo salva di nuovo come bozza. La stessa informazione compare nella chat.

Se modifichi la bozza, completi l’attività, la scarti o la ripristini, il messaggio non parte: serve di nuovo la tua approvazione. Se invece l’attività viene completata prima in un altro modo, per esempio perché un collega la prende in carico in Intercom o la contrassegni come completata in un’app di attività, la chat dell’attività indica che il messaggio non è stato inviato.

Se un’attività ha due bozze, la tua Machine può inviarne una e tenere l’altra per dopo. Se la tua Machine sta ancora controllando se un tentativo precedente è andato a buon fine, **Invia più tardi** te lo segnala e non programma nulla.

## Se ti scrivono prima

Se la persona ti scrive prima dell’invio, la tua Machine non invia il messaggio. L’attività torna con il suo messaggio, per esempio «Non inviato: Sam Lee ha scritto per primo», e ricevi la notifica che riceveresti per un’attività posticipata. Per le email, si considerano i messaggi provenienti da qualsiasi indirizzo associato a quella persona che la tua Machine conosce, in qualsiasi casella collegata. Vale anche se risponde un’altra persona nella conversazione.

Una risposta automatica, per esempio un messaggio di assenza, non blocca l’invio. E non lo blocca nemmeno un tuo messaggio.

Subito prima dell’invio, la tua Machine controlla di nuovo la conversazione. Se non ci riesce, l’attività mostra «Non è ancora stato possibile controllare se è arrivato un nuovo messaggio» e la Machine riprova per un’ora. Poi ti chiede cosa fare invece di inviare il messaggio.

Su WhatsApp, la tua Machine controlla i messaggi ricevuti finora sul tuo account WhatsApp collegato. Le caselle email con **Leggere le email** disattivato non vengono controllate: i messaggi che programmi da lì vengono inviati all’orario scelto.

## Se la Machine è spenta

Se in quel momento la tua Machine è spenta, in modalità di sospensione o disconnessa, il messaggio viene inviato quando torna disponibile, con un ritardo massimo di un’ora. Se il ritardo supera un’ora, l’attività torna con il messaggio «Non inviato: il ritardo ha superato un’ora» e decidi tu cosa fare.

Quando passi a un altro computer, i messaggi programmati ti chiedono di nuovo l’approvazione. Scopri di più in [Passare a un altro computer](moving.md).

## Chi può programmare i messaggi

Solo tu, dalla dashboard o dall’app. La tua Machine, la sua chat, le IA che hai collegato e le altre Machine non possono programmare messaggi. In [Movimenti](activity.md) puoi vedere quando un messaggio è stato programmato, modificato, annullato, inviato o non inviato.
