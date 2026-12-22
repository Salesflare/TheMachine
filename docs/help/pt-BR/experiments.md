---
title: Experimentos
area: cards
summary: Teste o que faz você aparecer mais nas respostas de IA. A Machine encontra os temas e escreve as páginas. Você inicia cada teste, e ela conta com honestidade o resultado.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 88d588fcb945aa4b
---
Um objetivo pode executar experimentos: pequenos testes para descobrir o que ajuda a alcançá-lo. Hoje, isso funciona para um tipo de objetivo: ser mencionada com mais frequência nas respostas de assistentes de IA como ChatGPT, com [Rankshift](rankshift.md) ou [Trakkr](trakkr.md) conectados.

Os experimentos estão sendo testados primeiro em algumas Machines, então talvez você ainda não veja esse recurso.

## Ativar

Em **Aprendido**, abra **Objetivos**, toque em **Editar** em um objetivo, marque **Executar experimentos** e salve. **IA que ela pode usar** define quanto do seu modelo de IA ela pode usar por semana: **Um pouco**, **Normal** ou **Muito**.

Mais ou menos uma vez por semana, ela analisa suas métricas para encontrar temas em que os concorrentes são mencionados, mas você quase não aparece. Quando um teste pode trazer informações úteis, uma tarefa inclui as páginas que ela escreveu, usando apenas o que está no seu próprio site.

## Iniciar um teste

A tarefa mostra o teste completo: o que mudaria, o que ela observou e como o resultado será avaliado. Os temas que receberão uma página são escolhidos por sorteio, e os outros ficam como estão para servir de comparação.

1. Abra cada página, toque em **Copiar** e cole no seu site. Os títulos e o texto em negrito também serão copiados.
2. Toque em **Está no ar**. Isso apenas inicia a medição. A Machine não publica nem envia nada.

**Sugerir outro** deixa essa proposta de lado e mostra outra. **Não precisa** descarta a proposta de vez: o mesmo teste não volta até que o objetivo ou as métricas mudem de verdade. Uma proposta que você não aceita desaparece depois de duas semanas.

Cada início aparece em [Atividade](activity.md) e gera um aviso, para você perceber se algum teste foi iniciado sem a sua participação.

## Resultado

Depois de seis semanas, uma tarefa informa se o teste funcionou, não ajudou ou se não foi possível chegar a uma conclusão. As duas primeiras semanas não contam, porque a página precisa ser encontrada. O teste termina antes se os temas que receberam uma página nova caírem claramente. **O que aprendi** no objetivo guarda todos os resultados, e a próxima proposta leva esses resultados em conta.

Se houver poucos temas, ela pode oferecer um teste menor. Nesse caso, é possível dizer que seus temas tiveram um aumento maior que os outros, mas não que as páginas causaram isso.

## Quando não há teste

O objetivo explica o motivo: nenhuma conexão acompanha esses dados, há pouco histórico, você acompanha poucas perguntas ou ela não sabe qual é o site da sua marca. Nesse caso, adicione o endereço ao objetivo. Se houver poucas perguntas, **Perguntas para acompanhar primeiro** mostra quais perguntas adicionar no Rankshift ou no Trakkr.

## Pausar ou parar

**Pausar** no objetivo impede que novos testes comecem, mas os que já estão em andamento continuam sendo medidos. **Parar** encerra um teste. Desmarque **Executar experimentos** em **Editar** para encerrar todos. Essa também é a forma de desativar o recurso em um objetivo que ainda não pode executar testes: nesse caso, não há nada para pausar.

## O que não pode fazer

Um experimento não pode enviar, publicar, mesclar ou gastar nada, e nenhum outro modelo de IA ou agente pode iniciar um pela The Machine. No seu próprio computador, há uma exceção: uma execução normal de **[Fazer](do-it.md)** ou um repasse para um agente de programação é executado como se fosse você, então pode clicar por você, assim como já pode alterar seus arquivos. O aviso existe por esse motivo.
