---
title: Invia più tardi
area: cards
summary: Premi **Invia più tardi** accanto a **Invia ora** per programmare l’invio di un’email o di un messaggio. Lo approvi subito e scegli quando inviarlo. Se l’altra persona ti scrive per prima, il messaggio resta in attesa della tua approvazione.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: d4634c11f9165ca8
---
## Programmare un messaggio

Nella finestra in cui controlli un messaggio, premi **Invia più tardi** accanto a **Invia ora**. Scegli **Tra 2 ore**, **Domani**, **Lunedì** o **Scegli una data**, poi premi **Salva l’orario**. Il messaggio verrà inviato esattamente come l’hai visto, all’orario scelto nel tuo fuso orario. Nella finestra di risposta, premi la freccia accanto al pulsante di invio.

Puoi farlo per email, Slack, WhatsApp, Telegram, Signal, Teams e Intercom. Non per LinkedIn e X, perché la tua Machine non può controllare se è arrivato un nuovo messaggio subito prima dell’invio, né per una risposta in un documento.

L’opzione è disponibile anche in **Nuova email**. Se controlli più messaggi insieme, verranno inviati tutti all’orario scelto.

## Mentre è in attesa

L’attività compare in **Torna più tardi** e nel giorno scelto nel [Calendario](calendar.md), insieme al messaggio e all’orario di invio: «Invio gio 26 nov, 09:30». **Invia ora** lo invia subito, **Cambia orario** ti permette di scegliere un altro orario e **Annulla** lo trasforma di nuovo in una bozza. Trovi le stesse informazioni nella chat.

Se modifichi la bozza, completi l’attività, la contrassegni come non necessaria o la ripristini, il messaggio non parte: dovrai approvarlo di nuovo.

## Se l’altra persona ti scrive per prima

Se l’altra persona ti scrive prima dell’invio, la tua Machine non invia il messaggio. L’attività ricompare insieme al suo messaggio, per esempio: «Non inviato: Sam Lee ha scritto per primo». Ricevi anche la notifica prevista per un’attività posticipata. Per le email, vale qualsiasi indirizzo che la tua Machine associ a quella persona, in qualsiasi casella di posta collegata. Vale anche se risponde un’altra persona nella conversazione.

Una risposta automatica, per esempio un messaggio di assenza, non blocca l’invio. Non lo blocca nemmeno un tuo messaggio.

Subito prima dell’invio, la tua Machine controlla di nuovo la conversazione. Se non ci riesce, l’attività mostra «Impossibile controllare se è arrivato un nuovo messaggio». Riprova per un’ora. Poi chiede a te invece di inviare il messaggio.

Su WhatsApp controlla i messaggi ricevuti fino a quel momento dal tuo account WhatsApp collegato.

## Se la tua Machine è spenta

Se la tua Machine è spenta, in sospensione o ha terminato la sessione all’orario previsto, il messaggio verrà inviato quando sarà di nuovo disponibile, con un ritardo massimo di un’ora. Se il ritardo supera un’ora, l’attività ricompare con il messaggio «Non inviato: il ritardo ha superato un’ora» e decidi tu cosa fare.

Quando passi a un altro computer, i messaggi programmati richiedono di nuovo la tua approvazione. Scopri di più su [Come trasferire la tua Machine](moving.md).

## Chi può programmare un messaggio

Puoi farlo solo tu, dalla dashboard o dall’app. La tua Machine, la sua chat, un’IA collegata e le altre Machine non possono programmare messaggi. In [Movimenti](activity.md) trovi quando un messaggio è stato programmato, modificato, annullato, inviato o non inviato.
