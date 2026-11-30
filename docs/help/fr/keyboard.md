---
title: Clavier et palette de commandes
area: getting-started
summary: Accédez à tout le tableau de bord depuis le clavier : palette, raccourcis de navigation, déplacement entre les tâches et raccourcis pour une tâche.
covers: keyboard
code: dashboard.html
order: 5
translated: fae291fe140daea7
---
## La palette

Appuyez sur `⌘K` sur Mac, sur `Ctrl K` sur Windows et Linux, ou sur `/` pour ouvrir **Recherche et commandes**. Saisissez une partie d’un nom : une action, une page, une tâche, une personne, une organisation, un projet ou un message. Utilisez les flèches et Entrée, ou Échap pour fermer. Les commandes récentes s’affichent en premier. **Voir tous les résultats** affiche tous les messages correspondants.

Sur téléphone, appuyez sur l’icône de recherche dans la barre supérieure.

## Poser une question

Saisissez une question, par exemple « qu’est-ce que Kim a dit au sujet du projet pilote ? ». Une réponse courte, tirée de vos e-mails et messages, s’affiche au-dessus des résultats, avec un lien vers chaque message utilisé. La réponse est dans la langue de votre question et s’appuie uniquement sur la zone affichée (Tout, Travail ou Personnel). Un nom ou quelques mots-clés lancent simplement une recherche.

Posez une question sur une personne et une période, par exemple « qu’est-ce que Kim a dit la semaine dernière ? ». The Machine ne lit alors que les messages envoyés par cette personne ou échangés avec elle pendant ces jours-là, dans votre fuseau horaire. Si cette personne n’a rien envoyé pendant cette période, The Machine vous le dit et affiche son dernier message avec sa date.

Posez une question sur l’une de vos boîtes mail ou de vos messageries, par exemple « quoi de neuf dans ma messagerie personnelle ? », indiquez son adresse ou demandez « qu’est-ce que Kim a envoyé sur WhatsApp ? ». The Machine ne lit alors que les messages de ce compte, en commençant par les plus récents si vous ne précisez rien d’autre. Elle connaît l’état de cette connexion, par exemple si elle nécessite votre aide dans Connexions, la date de sa dernière lecture et si cette lecture est allée jusqu’au bout. Elle ne la relit pas.

Demandez ce qui vient d’arriver, par exemple « un e-mail est arrivé il y a 8 minutes dans ma boîte pro ». The Machine lit alors tout ce qui y est arrivé depuis environ ce moment, quels que soient les mots que vous employez. Elle trouve un message dès qu’il est lu, avant qu’il soit examiné. Les noms correspondent même sans accents ni traits d’union : « Soren Kjaer » trouve Søren Kjær.

Si aucun message ne concerne votre sujet dans cette boîte, The Machine cherche aussi dans le reste de la zone affichée et vous indique où elle a trouvé l’information.

Si une adresse n’est pas connectée, The Machine vous le dit : ajoutez-la dans Connexions. Une boîte personnelle ne s’affiche pas lorsque Travail est sélectionné, et inversement.

The Machine consulte aussi ce qu’elle a déjà conservé sur le sujet : les promesses (ouvertes ou clôturées au cours des 30 derniers jours), ce qu’elle a appris, le résumé de la personne, du projet ou de l’organisation mentionné, ainsi que les notes de réunion. Chaque élément utilisé dans la réponse apparaît en dessous, sous son type (par exemple Promesse, Apprentissage, Résumé ou Notes de réunion), et s’ouvre à l’endroit où il se trouve. Seuls les éléments correspondants sont consultés, dans la zone affichée.

Demandez comment les choses se sont passées, par exemple « combien avons-nous payé Initech en juin ? » ou « avant le renouvellement ». The Machine consulte aussi les informations apprises qui ne sont plus valables, avec la date à laquelle elle les a apprises et celle où elles ont changé. Si elles ont changé plusieurs fois, les versions qu’elle connaissait pendant cette période apparaissent en premier. Ces dates indiquent quand The Machine l’a remarqué, pas nécessairement quand l’information est devenue ou a cessé d’être vraie. Les informations que vous avez supprimées ne réapparaissent pas.

Si la réponse ne se trouve pas ici, ou ne répond qu’en partie à votre question, The Machine effectue une seule recherche dans vos boîtes mail de la zone affichée, y compris dans les anciens e-mails. Elle répond à partir des résultats et ajoute un lien vers chacun d’eux. Cette recherche ne concerne que Gmail et Outlook, jamais une Fleet. Les anciens e-mails trouvés servent de contexte, jamais de nouvelle tâche ni de promesse. The Machine vous indique si elle n’a pas pu rechercher dans une boîte mail.

Si plusieurs personnes portent ce nom, The Machine vous précise de qui il s’agit. Si une autre personne portant ce nom a écrit au cours des 3 dernières heures, la réponse tient compte des messages des deux personnes. Les autres messages consultés apparaissent sous Messages. La question suggérée dans une recherche vide ne porte que sur les personnes pour lesquelles des messages existent. La réponse n’envoie rien et ne crée aucune tâche. Elle nécessite un modèle (Paramètres, Modèle).

Si aucune réponse n’est disponible, The Machine vous en indique la raison : votre modèle met du temps à répondre (réessayez dans une minute), il est inaccessible (vérifiez-le dans Paramètres, Modèle) ou vous avez posé beaucoup de questions en une heure.

## Raccourcis

Appuyez sur `?` pour afficher **Raccourcis clavier**, la liste complète des raccourcis pour votre ordinateur.

- Accéder à une page : `G`, puis `T` pour les tâches, `C` pour Agenda, `R` pour les routines, `P` pour les personnes, `O` pour les organisations, `J` pour les projets, `F` pour Fleet, `L` pour l’apprentissage, `N` pour Connexions, `,` pour Paramètres. `G` puis `E` ouvre les résultats de recherche des messages.
- `N` crée une tâche. `T` lance Talk ou y met fin si la session est en cours. `J` et `K` (ou `↓` et `↑`) permettent de parcourir une liste. Appuyez sur Entrée pour ouvrir un élément.
- Dans une tâche : `E` la renomme, `S` la met en attente, `D` la marque comme faite, `R` permet d’écrire dans son chat.
- Dans Agenda : `T` affiche aujourd’hui, `J` et `K` (ou `→` et `←`) passent à la semaine ou au mois suivant ou précédent. `A`, `W` et `M` affichent respectivement Agenda, Semaine et Mois.
- Sur ordinateur, `⌘B` sur Mac ou `Ctrl B` sur Windows et Linux replie la barre latérale en affichant les icônes, ou la déplie.

Les raccourcis ne fonctionnent pas lorsque vous saisissez du texte dans un champ.

## Se déplacer

- Lorsque vous ouvrez une page au clavier, le premier élément est sélectionné.
- `J` ou `↓` passe à la tâche suivante, `K` ou `↑` à la précédente. Le début d’une liste repliée est aussi un arrêt : appuyez sur Entrée ou `→` pour l’ouvrir, puis sur `←` pour la replier.
- Appuyez sur Entrée sur une tâche pour ouvrir son chat, prêt à recevoir votre message. Échap permet de quitter le champ. Appuyez à nouveau sur Échap pour fermer le chat et revenir à la tâche. Si le champ est vide, un seul appui sur Échap suffit à le fermer.
- Échap ferme aussi une fenêtre de dialogue, la palette et la liste des raccourcis, puis rétablit la sélection à son emplacement précédent.
- Tab permet de passer d’un bouton à l’autre. L’élément sélectionné est entouré d’un cadre.

## Les raccourcis n’envoient rien

Aucun raccourci ni aucune entrée de la palette n’envoie, n’approuve ni ne publie quoi que ce soit. Les entrées comme « Examiner l’e-mail » ouvrent uniquement le brouillon. Vous pouvez le lire, le modifier et l’envoyer avec le bouton correspondant. La seule exception est [Parcourir](cards.md) : dans cette section, Entrée envoie le brouillon affiché en entier.
