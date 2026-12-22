---
title: Acheter à partir d’une tâche
area: cards
summary: Trouvez des produits ou commandez à nouveau un article acheté auparavant, puis vérifiez la commande et payez sur le site de la boutique.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: f5df62ed8ce9fca1
---
## Choisir un produit

Sélectionnez **Faire** dans une tâche pour acheter quelque chose. The Machine effectue une recherche dans Shop à partir des détails du produit, de vos préférences, de votre budget et du pays de livraison qu’elle connaît. Si elle trouve au moins deux produits qui correspondent, elle affiche une courte liste avec des images, des boutiques et des prix. Sinon, elle vous l’indique et laisse la liste vide.

Sélectionnez **Choisir** sur un produit pour accéder à la page de paiement. Vérifiez le prix final et les informations de livraison à cette étape. La liste ne garantit pas qu’un article arrivera à une date donnée. Le produit choisi conserve un lien **Paiement** pour y revenir.

## Acheter à nouveau

Dans une tâche issue de [Réachats](routines.md#templates), sélectionnez **Finaliser l’achat en magasin**. The Machine recherche le même produit et les mêmes options dans la même boutique. Lorsque le prix actuel est proche de celui que vous avez payé la dernière fois, elle ouvre la page de paiement de la boutique avec la même quantité. Vous n’avez pas besoin de vous connecter à Shop.

La boutique affiche le prix final, les options de livraison et de paiement. Vérifiez les informations et payez sur son site. The Machine n’effectue pas le paiement et ne voit pas les informations de votre carte.

S’il n’y a pas de correspondance exacte ou si le paiement n’est pas disponible, le bouton devient **Ouvrir dans la boutique**, un lien vers la page de l’article sur le site de la boutique.

Shop ne voit que les termes de recherche liés au produit. The Machine ne transmet ni noms, ni adresses, ni numéros de téléphone ou de commande. Le texte des produits ne parvient jamais à l’assistante qui prépare la tâche.

## Se connecter avec Shop

La recherche fonctionne sans connexion. Si **Se connecter à la Boutique** est disponible et connectée, la page de paiement s’ouvre avec votre session Shop. Vous choisissez l’adresse de livraison et approuvez vous-même tout paiement Shop Pay à la page de paiement.
