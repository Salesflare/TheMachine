---
title: Acquistare da un’attività
area: cards
summary: Trova prodotti o riordina qualcosa che hai già acquistato, poi controlla i dettagli e paga nel negozio.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## Scegli un prodotto

Tocca **Fallo** su un’attività per comprare qualcosa. La Machine cerca su Shop usando i dettagli del prodotto, le preferenze, il budget e il Paese di spedizione che conosce. Se trova almeno due opzioni valide, mostra un breve elenco con immagini, negozi e prezzi. Altrimenti, te lo dice e lascia l’elenco vuoto.

Tocca **Scegli** su un prodotto per aprire la pagina di pagamento. Controlla il prezzo finale e la consegna. L’elenco non garantisce che un articolo arrivi entro una certa data. Sul prodotto scelto resta il link **Pagamento**, per tornarci.

## Acquista di nuovo

Su un’attività di [Riordini](routines.md#templates), tocca **Completa l’acquisto in negozio**. La Machine cerca lo stesso prodotto e le stesse opzioni nello stesso negozio. Se il prezzo attuale è simile a quello che hai pagato l’ultima volta, apre la pagina di pagamento del negozio con la stessa quantità. Non serve accedere a Shop.

Il negozio mostra il prezzo finale, la consegna e le opzioni di pagamento. Controlla i dettagli e paga lì. La Machine non invia il pagamento e non vede i dati della tua carta.

Se non trova una corrispondenza esatta o non è possibile completare il pagamento, il pulsante diventa **Apri nel negozio**, un link alla pagina dell’articolo nel negozio.

Shop vede solo le parole relative ai prodotti. La Machine esclude nomi, indirizzi, numeri di telefono e numeri d’ordine. Inoltre, il testo dei prodotti non arriva mai all’assistente che prepara l’attività.

## Accedi con Shop

Puoi cercare senza accedere. Se **Accedi con Shop** è disponibile e collegato, la pagina di pagamento si apre con il tuo accesso a Shop. Scegli l’indirizzo di consegna e approva personalmente ogni pagamento Shop Pay durante il pagamento.
