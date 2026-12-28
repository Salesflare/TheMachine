---
title: Experimentos
area: cards
summary: Teste o que faz você aparecer mais nas respostas de IA. A The Machine encontra os tópicos e escreve as páginas. Você inicia cada teste, e ela conta com transparência o que aconteceu.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
translated: c2e117f1fb039430
---
Um objetivo pode executar experimentos: pequenos testes para descobrir o que faz diferença. Por enquanto, isso funciona para um tipo de objetivo: aparecer com mais frequência nas respostas de assistentes de IA como ChatGPT, com [Rankshift](rankshift.md) ou [Trakkr](trakkr.md) conectados.

Os experimentos estão sendo testados primeiro em algumas Machines, então talvez você ainda não veja esse recurso.

## Ativar

Em **Aprendizado**, abra **O que aprendi**. Em **Objetivos**, toque em **Editar** ao lado de um objetivo, marque **Executar experimentos** e salve. **IA que ela pode usar** define quanto do seu modelo de IA ela pode usar por semana: **Um pouco**, **Normal** ou **Muito**.

Mais ou menos uma vez por semana, ela analisa seus números para encontrar tópicos em que seus concorrentes aparecem, mas você quase não aparece. Quando um teste pode trazer informações úteis, uma tarefa inclui as páginas que ela escreveu, usando apenas o conteúdo do seu próprio site.

## Iniciar um teste

A tarefa mostra o teste completo: o que mudaria, o que ela observou e como o resultado será avaliado. Os tópicos que recebem uma página são escolhidos por sorteio, e os demais ficam como estão para servir de comparação.

1. Abra cada página, toque em **Copiar** e cole o conteúdo no seu site. Os títulos e os trechos em negrito também são copiados.
2. Toque em **Está no ar**. Isso apenas inicia a medição. A The Machine não publica as páginas por você.

## Se seu site está no GitHub

Com o GitHub conectado e Claude configurado como sua IA no seu próprio computador Linux, ao tocar em **Editar** no objetivo, você também informa o **Repositório do GitHub do site**. Os novos testes então incluem a alteração no código do seu site, pronta para merge.

Só podem ser alterados arquivos de páginas, como textos, estilos e modelos. Pacotes, scripts e configurações nunca são alterados. Arquivos que armazenam chaves não são lidos.

**Código para** na tarefa mostra cada linha. **Fazer merge e iniciar** cria um pull request com exatamente esse código e faz o merge quando as verificações forem aprovadas, conforme as configurações do seu repositório. Se for necessária uma revisão, a tarefa aguarda. Se o repositório usar uma fila de merge, você mesmo faz o merge do pull request. Se uma verificação falhar, nada é integrado e uma tarefa explica o motivo.

O código é aplicado à versão mais recente do seu site. Se algum dos mesmos arquivos tiver sido alterado, renomeado ou excluído desde então, nada é integrado e uma nova proposta é criada. No caso raro de isso acontecer bem na hora do merge, uma tarefa avisa, e a medição não começa.

O merge também publica a alteração, se o seu repositório fizer isso. A medição começa quando o GitHub informa que seu site foi atualizado ou quando você toca em **Está no ar**.

## Deixar um teste de lado

**Sugerir outro** deixa o teste de lado e apresenta outro. **Não precisa** deixa o teste de lado de vez: ele não volta a aparecer até que o objetivo ou os números mudem de verdade. Uma proposta que você não decidir fica disponível por duas semanas.

Cada teste iniciado aparece em [Atividade](activity.md) e gera uma notificação, para você saber se alguém iniciou um teste sem você.

## Resultados

Depois de seis semanas, uma tarefa informa se o teste funcionou, não ajudou ou se não foi possível chegar a uma conclusão. As duas primeiras semanas não contam, porque a página precisa ser encontrada primeiro. O teste termina antes se os tópicos com uma página nova caírem claramente. **O que aprendi** no objetivo guarda todos os resultados, e a próxima proposta leva esses resultados em conta.

Se houver poucos tópicos, ela pode sugerir um teste menor. Esse teste pode indicar que seus tópicos subiram mais do que os outros, mas nunca que isso aconteceu por causa das páginas.

## Quando não há testes

O objetivo explica o motivo: nenhum serviço conectado faz essa medição, há pouco histórico, você acompanha poucas perguntas ou a Machine não sabe qual é o site da sua marca. Nesse caso, adicione o endereço ao objetivo. Se houver poucas perguntas, **Perguntas para acompanhar primeiro** mostra quais adicionar no Rankshift ou no Trakkr.

## Pausar ou parar

**Pausar** no objetivo impede o início de novos testes, mas os que já estão em andamento continuam sendo medidos. **Parar** encerra um teste. Se uma alteração estiver sendo integrada naquele exato momento, a tarefa avisa, pois já não será possível interrompê-la. Desmarque **Executar experimentos** em **Editar** para encerrar todos os testes. Essa também é a forma de desativar o recurso em um objetivo que ainda não pode executar testes: não há nada para pausar.

## O que não é possível fazer

Um experimento não pode enviar nem gastar nada. Ele só integra o código que você aprovou, e nenhuma outra IA ou agente pode iniciar um teste pela The Machine. No seu próprio computador, há uma limitação: uma tarefa normal de [Fazer](do-it.md) ou um repasse para um agente de programação é executado como você. Por isso, esse agente poderia clicar por você, assim como já poderia alterar seus arquivos. A notificação serve para avisar você disso.
