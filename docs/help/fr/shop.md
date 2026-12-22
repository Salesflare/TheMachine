---
title: Acheter depuis une tâche
area: cards
summary: Trouvez des produits ou recommandez un article acheté précédemment, puis vérifiez votre commande et payez dans la boutique.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## Choisir un produit

Appuyez sur **Faire** dans une tâche pour acheter un article. The Machine recherche des produits sur Shop en fonction des détails du produit, de vos préférences, de votre budget et du pays de livraison qu’elle connaît. Si elle trouve au moins deux bonnes correspondances, elle affiche une courte liste avec des images, des boutiques et des prix. Sinon, elle vous le signale et laisse la liste vide.

Appuyez sur **Choisir** pour ouvrir le paiement du produit. Vérifiez le prix final et la livraison à cette étape. La liste ne garantit pas que l’article arrivera à une date précise. Le produit choisi conserve un lien **Paiement** pour y revenir.

## Racheter un produit

Dans une tâche de [Commandes récurrentes](routines.md#templates), appuyez sur **Finaliser l’achat en magasin**. The Machine recherche le même produit et les mêmes options dans la même boutique. Si le prix actuel est proche de celui payé la dernière fois, elle ouvre la page de paiement de la boutique avec la même quantité. Vous n’avez pas besoin de vous connecter à Shop.

La boutique affiche le prix final, la livraison et les modes de paiement. Vérifiez les informations et payez sur place. The Machine ne valide pas le paiement et ne voit pas les coordonnées de votre carte.

S’il n’y a pas de correspondance exacte ou si le paiement n’est pas disponible, le bouton devient **Ouvrir dans la boutique**, un lien vers la page de l’article dans la boutique.

Shop ne voit que les mots décrivant les produits. The Machine exclut les noms, adresses, numéros de téléphone et numéros de commande. Le texte des produits ne parvient jamais à l’assistante qui prépare la tâche.

## Se connecter avec Shop

La recherche fonctionne sans connexion. Si **Se connecter à la Boutique** est disponible et connecté, le paiement s’ouvre avec votre connexion Shop. Vous choisissez l’adresse de livraison et approuvez vous-même tout paiement Shop Pay lors du paiement.
