---
title: Experimentos
area: cards
summary: Teste o que faz sua marca aparecer mais nas respostas de IA. A Machine encontra os tópicos e escreve as páginas. Você inicia cada teste, e ela conta com sinceridade o que aconteceu.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 93c57416947f94d6
---
Um objetivo pode executar experimentos: pequenos testes para descobrir o que faz diferença. Por enquanto, isso funciona para um tipo de objetivo: aparecer com mais frequência nas respostas de assistentes de IA como ChatGPT, com [Rankshift](rankshift.md) ou [Trakkr](trakkr.md) conectado.

Os experimentos estão sendo testados primeiro em algumas Machines, então talvez você ainda não veja esse recurso.

## Ativar

Em **Aprendido**, acesse **Objetivos**, selecione **Editar** em um objetivo, marque **Executar experimentos** e salve. **IA que ela pode usar** define quanto da sua IA ela pode usar por semana: **Um pouco**, **Normal** ou **Muito**.

Mais ou menos uma vez por semana, ela analisa seus números e procura tópicos em que seus concorrentes aparecem, mas você quase não. Quando um teste pode trazer informações úteis, você recebe uma tarefa com as páginas que ela escreveu, usando apenas o que está no seu próprio site.

## Iniciar um teste

A tarefa mostra o teste completo: o que mudaria, o que foi observado e como o resultado será avaliado. Os tópicos que vão receber uma página são escolhidos por sorteio. Os outros ficam como estão para servir de comparação.

1. Abra cada página, selecione **Copiar** e cole o conteúdo no seu site. Os títulos e o texto em negrito também serão copiados.
2. Selecione **Está no ar**. Isso apenas inicia a medição. A Machine não publica as páginas por você.

## Quando seu site está no GitHub

Com o GitHub conectado e Claude definido como sua IA no seu próprio computador Linux, ao selecionar **Editar** no objetivo, você também informa o **Repositório do GitHub do site**. Os novos testes passam a incluir a alteração no código do seu site, pronta para ser mesclada.

Só arquivos de página podem ser alterados, como textos, estilos e modelos. Pacotes, scripts e configurações nunca são alterados. Arquivos que contêm chaves não são lidos.

**Código para** na tarefa mostra cada linha. **Fazer merge e iniciar** cria um pull request com exatamente esse código e faz o merge quando as verificações são aprovadas, conforme as configurações do seu repositório. Se for necessária uma revisão, o processo aguarda. Se o repositório usar uma fila de merge, você precisa fazer o merge do pull request. Se uma verificação falhar, nada é mesclado e uma tarefa explica o motivo.

O código é aplicado à versão mais recente do seu site. Se algum dos mesmos arquivos tiver sido alterado, renomeado ou excluído desde então, nada será mesclado e uma nova proposta será criada. No raro caso de isso acontecer no exato momento do merge, uma tarefa avisa, e nada é medido.

O merge também publica a alteração, se o seu repositório fizer isso. A medição começa quando o GitHub informa que seu site foi atualizado ou quando você seleciona **Está no ar**.

## Deixar uma proposta de lado

**Sugerir outro** deixa a proposta de lado para dar lugar a outra. **Não precisa** descarta a proposta de vez: o mesmo teste não volta até que o objetivo ou os números mudem de verdade. Uma proposta que você não decidir fica disponível por duas semanas.

Cada teste iniciado aparece em [Atividade](activity.md) e gera uma notificação, para que você perceba se alguém iniciar um teste sem você.

## Resultados

Depois de seis semanas, uma tarefa informa se o teste funcionou, não ajudou ou se não foi possível chegar a uma conclusão. As duas primeiras semanas não contam, porque a página precisa ser encontrada primeiro. O teste termina antes se os tópicos com uma nova página caírem claramente. **O que aprendi** no objetivo guarda todos os resultados, e a próxima proposta leva esses resultados em conta.

Se houver poucos tópicos, ela pode sugerir um teste menor. Nesse caso, o resultado pode indicar que seus tópicos subiram mais do que os outros, mas não que as páginas foram responsáveis por isso.

## Quando não há testes

O objetivo informa o motivo: nenhum serviço conectado mede os resultados, há pouco histórico, você acompanha poucas perguntas ou ela não sabe qual é o site da sua marca. Nesse caso, adicione o endereço ao objetivo. Se houver poucas perguntas, **Perguntas para acompanhar primeiro** mostra o que você pode adicionar no Rankshift ou no Trakkr.

## Pausar ou parar

**Pausar** no objetivo impede o início de novos testes, mas os que já estão em andamento continuam sendo medidos. **Parar** encerra um teste. Se uma alteração estiver sendo mesclada naquele exato momento, uma mensagem avisa, porque não será mais possível interrompê-la. Desmarque **Executar experimentos** em **Editar** para encerrar todos os testes. Essa também é a forma de desativar o recurso em um objetivo que ainda não pode executar testes: não há nada para pausar.

## O que não é possível fazer

Um experimento não pode enviar nem gastar nada. Ele só mescla o código que você aprovou, e nenhuma outra IA ou agente pode iniciá-lo pela The Machine. Há um limite quando você usa seu próprio computador: uma solicitação normal de [Fazer](do-it.md) ou um repasse para um agente de programação é executado como se fosse você. Por isso, o agente poderia iniciar um teste por você, assim como já poderia alterar seus arquivos. A notificação serve para avisar você.
