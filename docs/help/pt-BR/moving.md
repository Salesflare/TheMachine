---
title: Mudar para outro computador
area: getting-started
summary: Exporte tudo o que sua Machine sabe em um único arquivo criptografado e importe em outra Machine, hospedada ou sua.
covers: moving
code: machine/export/moving.py, cli.py, machine/app/export.py
site: Export everything, Download
order: 5
translated: 9881819b47fd63c2
---
Tudo o que sua Machine aprende pertence a você: mensagens, tarefas, rascunhos, o Graph, memórias e habilidades. Leve tudo para outra Machine ou guarde uma cópia.

## Exportar

No seu próprio computador:

1. Em **Configurações** › **Geral** › **Exportar**, clique em **Exportar** ao lado de **Tudo**.
2. Se quiser, escolha uma frase secreta. Sem ela, você recebe um código de exportação dividido em nove grupos de quatro caracteres. Anote o código, pois você vai precisar dele para importar.
3. Se quiser, ative **Incluir chaves e tokens** (é preciso definir uma frase secreta) para não precisar conectar suas fontes novamente.
4. Clique em **Iniciar exportação** e depois em **Baixar**. O arquivo é excluído após 24 horas ou imediatamente se você clicar em **Excluir**.

Em uma Machine hospedada, as etapas são as mesmas. Enquanto ela estiver pausada ou encerrada, use **Exportar tudo** na página da sua conta e depois clique em **Baixar**.

O arquivo é sempre criptografado. Em seguida, Configurações mostra o que está incluído e o que não está. É preciso fazer login novamente nas contas do Google e da Microsoft conectadas pelo nosso login hospedado.

## Importar

1. Em **Configurações** › **Geral** › **Exportar**, clique em **Escolher arquivo** ao lado de Importar e selecione o arquivo de exportação.
2. Digite a frase secreta ou o código de exportação e clique em **Abrir**. A The Machine verifica o arquivo inteiro primeiro.
3. Em uma Machine hospedada, clique em **Importar agora**. No seu próprio computador, clique em **Substituir por esta exportação** e depois em **Substituir**. Em alguns minutos, a Machine reinicia com os dados importados e Configurações mostra **Importada**.

Sem chaves e tokens, entre novamente na sua IA. A importação informa qual modelo você usava e quais servidores de ferramentas tinha. Em uma Machine sem OpenClaw, ao entrar, você começa com esse mesmo modelo se ele estiver incluído no seu plano ou na sua chave.

Exportações antigas ainda podem ser abertas com o código ou a frase secreta originais. A importação substitui o que essa Machine tem agora, depois de guardar uma cópia. Nada é enviado automaticamente: os envios na fila aguardam você, e os follow-ups automáticos e as sequências do LinkedIn continuam em pausa até você retomar.

Se Configurações não conseguir reiniciar a The Machine no seu computador, ela mostrará os comandos para executar.

Em um computador novo, [instale a The Machine](self-hosted-setup.md) primeiro. Depois, cancele seu plano hospedado se não precisar mais dele: consulte [Cancelar ou excluir](cancel-and-delete.md).
