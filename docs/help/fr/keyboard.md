---
title: Clavier et palette de commandes
area: getting-started
summary: Accédez à tout le tableau de bord au clavier : palette, raccourcis de navigation, déplacement entre les tâches et raccourcis sur une tâche.
covers: keyboard
code: dashboard.html
order: 5
translated: 8d2c542e045ec9f0
---
## La palette

Appuyez sur `⌘K` sur Mac, sur `Ctrl K` sur Windows et Linux, ou sur `/` pour ouvrir **Recherche et commandes**. Saisissez une partie d’un nom : une action, une page, une tâche, une personne, une organisation, un projet ou un message. Si l’historique de navigation est connecté, les pages que vous avez consultées et vos recherches s’affichent sous Historique de navigation. Utilisez les flèches et Entrée, ou Échap pour fermer. Les commandes récentes s’affichent en premier, et **Voir tous les résultats** affiche tous les messages correspondants.

Sur téléphone, appuyez sur l’icône de recherche dans la barre supérieure.

## Poser une question

Saisissez une question, par exemple « qu’a dit Kim à propos du projet pilote ? », et une courte réponse tirée de vos e-mails et messages s’affiche au-dessus des résultats, avec un lien vers chaque message utilisé. La réponse est dans la langue de votre question et s’appuie uniquement sur la section affichée (Tout, Travail ou Personnel). Un nom ou quelques mots-clés lancent simplement une recherche.

Si votre saisie ressemble à une question, le premier résultat est **Demander** : suivi de votre question. Appuyez sur Entrée ou sélectionnez-le pour obtenir une réponse tout de suite. Les autres résultats s’affichent en dessous.

Posez une question sur une personne et une période, par exemple « qu’a dit Kim la semaine dernière ? ». The Machine ne lit que les messages envoyés par cette personne ou échangés avec elle ces jours-là, dans votre fuseau horaire. Si cette personne n’a rien envoyé pendant cette période, The Machine vous le dit et affiche son dernier message avec sa date.

Vous pouvez aussi indiquer ce que représente une personne pour vous, par exemple « qu’a demandé mon comptable ? » ou « qu’a dit notre banque ? », dans n’importe quelle langue. The Machine la trouve grâce à **Ce que cette personne est pour vous** sur sa page dans le [Graph](graph.md). Si cette description correspond à une personne, The Machine répond à son sujet en indiquant son nom. Si elle correspond à deux ou trois personnes, The Machine répond pour chacune en indiquant son nom. Si elle correspond à plus de trois personnes, The Machine vous demande laquelle vous voulez dire.

Posez une question sur l’une de vos boîtes mail ou l’un de vos comptes de chat, par exemple « quoi de neuf dans ma boîte personnelle ? », indiquez son adresse ou demandez « qu’a envoyé Kim sur WhatsApp ? ». The Machine ne lit que les messages de ce compte, et les plus récents si vous ne précisez rien d’autre. Elle connaît l’état de cette connexion, par exemple si elle nécessite votre aide dans Connexions, la date de sa dernière lecture et si celle-ci est allée jusqu’au bout. Elle ne relit pas les messages.

Demandez ce qui vient d’arriver, par exemple « un e-mail est arrivé il y a 8 minutes dans ma boîte professionnelle ». The Machine lit tous les messages arrivés dans cette boîte depuis environ ce moment-là, quelle que soit la formulation. Elle trouve un message dès qu’il est lu, avant son examen. Les noms sont reconnus sans tenir compte des accents ni des traits d’union : « Soren Kjaer » trouve Søren Kjær.

Si aucun résultat ne concerne votre sujet, The Machine cherche aussi dans le reste de la section affichée et vous indique où elle a trouvé l’information.

Si l’historique de navigation est connecté, vous pouvez poser une question sur vos recherches, par exemple « qu’ai-je recherché sur Google cette semaine ? ». The Machine ne lit que vos recherches de ces jours-là, chacune accompagnée des pages ouvertes juste après, puis répond en indiquant les sujets consultés. Demandez quelles pages vous avez lues pour qu’elle les retrouve. Une page ouverte plusieurs fois ne compte qu’une fois, ici comme dans la recherche.

Si vous demandez une adresse qui n’est pas connectée, The Machine vous le dit et vous invite à l’ajouter dans Connexions. Une boîte mail personnelle ne s’affiche pas si la section Travail est sélectionnée, et inversement.

The Machine consulte aussi les informations qu’elle conserve déjà sur le sujet : les promesses (en cours ou clôturées au cours des 30 derniers jours), ce qu’elle a appris, le résumé de la personne, du projet ou de l’organisation concernée, les notes de réunion, les documents et les anciens résultats de l’IA.

Chaque élément utilisé pour répondre s’affiche en dessous, sous son type (par exemple Promesse, Information apprise, Résumé ou Résultat de l’IA), et s’ouvre à l’endroit où il se trouve. The Machine ne lit que les éléments correspondants dans la section affichée.

Demandez comment était une situation, par exemple « combien avons-nous payé Initech en juin ? » ou « avant le renouvellement ». The Machine consulte aussi les informations apprises qui ne sont plus valables, avec la date à laquelle elle les a apprises et celle à laquelle elles ont changé. Si elles ont changé plusieurs fois, les versions connues pendant la période demandée s’affichent en premier. Ces dates correspondent aux moments où The Machine l’a remarqué, pas nécessairement à ceux où l’information est devenue ou a cessé d’être vraie. Les informations que vous avez supprimées ne réapparaissent jamais.

Si les informations disponibles ne répondent pas à votre question, ou seulement en partie, The Machine lance une seule recherche dans vos boîtes mail de la section affichée, y compris les anciens e-mails, puis répond à partir des résultats avec un lien vers chacun d’eux. Cette recherche concerne uniquement Gmail et Outlook, jamais une Fleet. Les anciens e-mails trouvés servent de contexte, mais ne créent jamais de nouvelle tâche ni de promesse. Si une boîte mail n’a pas pu être consultée, The Machine vous le dit.

Si plusieurs personnes portent ce nom, The Machine précise de laquelle elle parle. Si une autre de ces personnes a écrit au cours des 3 dernières heures, The Machine vous montre ce que les deux ont écrit. Les autres messages consultés s’affichent sous Messages. La question suggérée pour une recherche vide ne concerne qu’une personne pour laquelle des messages existent. La réponse n’envoie rien et n’ajoute aucune tâche. Elle nécessite un modèle (Paramètres, Modèle).

Si aucune réponse ne s’affiche, The Machine vous en indique la raison : votre modèle répond trop lentement pour le moment (réessayez dans une minute), il est inaccessible (vérifiez-le dans Paramètres, Modèle), ou vous avez posé beaucoup de questions en une heure.

## Raccourcis

Appuyez sur `?` pour afficher **Raccourcis clavier**, la liste complète pour votre ordinateur.

- Accéder à une page : `G`, puis `T` pour les tâches, `C` pour l’Agenda, `R` pour les routines, `P` pour les personnes, `O` pour les organisations, `J` pour les projets, `F` pour Fleet, `L` pour l’apprentissage, `N` pour les Connexions et `,` pour les Paramètres. `G` puis `E` ouvrent les résultats de recherche de messages.
- `N` ajoute une tâche. `O` lance [Passer en revue](cards.md). `T` lance Talk ou y met fin s’il est en cours. `J` et `K` (ou `↓` et `↑`) permettent de parcourir une liste. Appuyez sur Entrée pour ouvrir un élément.
- Sur une tâche : `E` la renomme, `S` la met en attente, `D` la marque comme faite et `R` permet d’écrire dans son chat.
- Dans l’Agenda : `T` affiche aujourd’hui, `J` et `K` (ou `→` et `←`) passent à la semaine ou au mois suivant ou précédent. `A`, `W` et `M` affichent respectivement l’Agenda, la semaine et le mois.
- Sur un ordinateur, `⌘B` sur Mac ou `Ctrl B` sur Windows et Linux réduit la barre latérale à ses icônes, ou la rétablit.

Les raccourcis ne fonctionnent pas quand vous saisissez du texte dans un champ.

## Se déplacer

- Quand vous arrivez sur une page au clavier, le premier élément est sélectionné.
- `J` ou `↓` passe à la tâche suivante, `K` ou `↑` à la précédente. Le début d’une liste réduite est aussi un arrêt : appuyez sur Entrée ou `→` pour l’ouvrir, puis sur `←` pour la réduire de nouveau.
- Appuyez sur Entrée sur une tâche pour ouvrir son chat, prêt à recevoir votre message. Échap quitte le champ de saisie. Appuyez de nouveau sur Échap pour fermer le chat et revenir à la tâche. Si le champ est vide, une seule pression sur Échap suffit à le fermer.
- Échap ferme aussi une boîte de dialogue, la palette et la liste des raccourcis, puis rétablit la sélection à son emplacement précédent.
- Tab permet de passer d’un bouton à l’autre. Un anneau indique l’élément sélectionné.

## Aucune action n’est envoyée par une touche

Aucune touche ni option de la palette n’envoie, n’approuve ni ne publie quoi que ce soit. Des options comme « Examiner l’e-mail » ouvrent simplement le brouillon. Vous pouvez le lire, le modifier et l’envoyer avec son propre bouton. Les exceptions affichent d’abord le brouillon complet : dans [Passer en revue](cards.md), Entrée l’envoie. Dans la boîte de dialogue d’envoi, Ctrl+Entrée (⌘Entrée sur Mac) active **Envoyer maintenant**, même pendant que vous saisissez le message.
