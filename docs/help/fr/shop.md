---
title: Acheter depuis une tâche
area: cards
summary: Trouvez des produits ou recommandez un article déjà acheté, puis vérifiez la commande et payez sur le site du magasin.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, reorder_app.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 74a0f0e536d75b47
---
## Choisir un produit

Appuyez sur **Faire** dans une tâche pour acheter un article. The Machine recherche des produits dans Shop en fonction des détails du produit, de vos préférences, de votre budget et du pays de livraison qu’elle connaît. Si elle trouve au moins deux bonnes correspondances, elle affiche une courte liste avec des images, des boutiques et des prix. Sinon, elle vous le signale et laisse la liste vide.

Appuyez sur **Choisir** sur un produit pour ouvrir son paiement. Vérifiez le prix final et la livraison à cette étape. La liste ne garantit pas qu’un article arrivera à une date précise. Le produit choisi conserve un lien **Paiement** pour y revenir.

## Racheter un article

Dans une tâche de [Réapprovisionnements](routines.md#templates), appuyez sur **Finaliser l’achat en magasin**. The Machine recherche le même produit et les mêmes options dans la même boutique. Si le prix actuel est proche de celui que vous avez payé la dernière fois, elle ouvre la page de paiement de la boutique avec la même quantité. Vous n’avez pas besoin de vous connecter à Shop.

La boutique affiche le prix final, la livraison et les moyens de paiement. Vérifiez les informations et payez sur son site. The Machine n’effectue pas le paiement et ne voit pas les données de votre carte.

Si elle ne trouve pas de correspondance exacte ou si le paiement n’est pas disponible, le bouton devient **Ouvrir dans la boutique**, un lien vers la page de l’article sur le site de la boutique.

Shop ne voit que les termes relatifs aux produits. The Machine exclut les noms, les adresses, les numéros de téléphone et les numéros de commande. Le texte des produits n’est jamais transmis à l’assistante qui prépare la tâche.

## Se connecter à Shop

La recherche fonctionne sans connexion. Si l’option **Se connecter à la Boutique** est disponible et connectée, la page de paiement s’ouvre avec votre compte Shop. Vous choisissez l’adresse de livraison et approuvez vous-même tout paiement Shop Pay lors du paiement.
