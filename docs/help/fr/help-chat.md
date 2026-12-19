---
title: Demander de l’aide
area: getting-started
summary: Découvrez le fonctionnement de The Machine. Les réponses s’appuient sur ces pages d’aide et contiennent des liens.
covers: help-chat
code: help_chat.py, dashboard.html
order: 6
translated: 0dc36be9f9245e79
---
Touchez **Aide** en bas de la barre latérale, au-dessus de **Paramètres**, puis posez votre question avec vos propres mots, par exemple : « Comment mettre une tâche en attente ? » Appuyez sur Entrée pour envoyer votre question et sur Maj+Entrée pour ajouter une ligne. L’aide répond dans la langue de votre application ou dans celle de votre message. Les liens vers les pages d’aide s’ouvrent directement dans le panneau, dans cette langue. **Aide sur cette page**, sous la zone de message, ouvre la page d’aide correspondant à ce qui s’affiche à l’écran.

## D’où viennent les réponses

L’aide consulte les pages qui correspondent à votre question, puis le code de l’application pour les sujets que ces pages ne couvrent pas. Si les résultats ne portent pas sur le bon sujet, elle relance la recherche avec d’autres mots. Chaque réponse contient des liens vers les pages consultées.

Elle utilise le modèle de votre Machine dans un chat court et distinct. Sous la zone de message, vous pouvez choisir un autre modèle ou un niveau de réflexion pour ce chat d’aide (voir [Modèle](model.md)). Seuls votre question et les pages correspondantes sont transmis : aucun de vos messages, aucune information sur les personnes ni aucun paramètre.

Les réponses s’adaptent à votre niveau : elles utilisent des mots simples pour la plupart des gens et donnent plus de détails lorsque vos questions sont techniques. L’aide estime votre niveau à partir de votre configuration, de votre rôle et de votre façon de poser vos questions. Seule cette estimation est transmise.

L’aide vous indique d’abord ce que The Machine sait déjà faire et ne suggère une compétence que si aucune fonctionnalité intégrée ne convient. Voir [Personnalisez votre Machine](personalize.md).

## Ce que l’équipe voit

Pour améliorer l’aide, votre Machine compte quelques mots indiquant le sujet de chaque question, comme « mettre une tâche en attente ». Elle ne transmet jamais votre question ni la réponse, et n’inclut aucun nom, aucune adresse ni aucun chiffre : uniquement des mots tirés de ces pages d’aide. Une fois par jour, ces décomptes sont envoyés à **L’équipe The Machine**, sans lien avec votre compte.

Pour arrêter cet envoi, désactivez **Partager ce qu’on demande à l’aide** dans **Paramètres**, sous **Sécurité**, dans la section **L’équipe The Machine**, ou choisissez le niveau de sécurité **Prudent** ([niveaux de sécurité](security-levels.md)). Cette fonction nécessite [The Machine Network](/network). Les données qui n’ont pas encore été envoyées sont supprimées.

## Ce que l’aide ne peut pas faire

L’aide répond à vos questions. Elle ne peut pas voir vos données et ne modifie rien : elle vous indique où appuyer.

Si votre description évoque un problème plutôt qu’une demande d’instructions, la réponse se termine par **Signaler ce bug**. Cette option ouvre **Signaler un bug** avec un résumé de ce que vous avez fait, de ce que vous attendiez et de ce qui s’est passé. Le signalement au support est coché. Vous pouvez tout modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer**.

**Signaler un bug** est aussi un onglet à part entière dans le même panneau. Voir [Contacter le support](get-support.md#report-a-bug).
