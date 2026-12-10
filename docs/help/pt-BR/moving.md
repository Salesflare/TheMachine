---
title: Transferir para outro computador
area: getting-started
summary: Exporte tudo o que sua Machine sabe em um único arquivo criptografado e importe em outra Machine, hospedada ou sua própria.
covers: moving
code: moving.py, cli.py, machine/app/export.py
site: Export everything, Delete it now, Download
order: 5
translated: a9df0f9bde9829fa
---
Tudo o que sua Machine aprende pertence a você: mensagens, tarefas, rascunhos, o Graph, memórias e habilidades. Leve tudo para outra Machine ou guarde uma cópia.

## Exportar

No seu próprio computador:

1. Em **Configurações** › **Geral** › **Exportar**, clique em **Exportar** ao lado de Tudo.
2. Se quiser, escolha uma senha. Se não escolher, você receberá um código de exportação dividido em nove grupos de quatro caracteres. Anote o código, você vai precisar dele para importar.
3. Se quiser, ative **Incluir chaves e tokens** (é preciso definir uma senha), assim você não precisa conectar suas fontes novamente.
4. Clique em **Iniciar exportação** e depois em **Baixar**. O arquivo é excluído após 24 horas ou imediatamente se você clicar em **Excluir**.

Em uma Machine hospedada, **Exportar** ao lado de Tudo abre a página da sua conta. Clique em **Exportar tudo** e depois em **Baixar**. Sua Machine exclui o arquivo após 24 horas ou imediatamente se você clicar em **Excluir agora**.

O arquivo é sempre criptografado. Depois, Configurações mostra o que está incluído e o que não está. Você precisará entrar novamente nas contas do Google e da Microsoft conectadas pelo nosso serviço de login hospedado.

## Importar

1. Em **Configurações** › **Geral** › **Exportar**, clique em **Escolher arquivo** ao lado de Importar e selecione o arquivo de exportação.
2. Digite a senha ou o código de exportação e clique em **Abrir**. A Machine verifica o arquivo inteiro antes de continuar.
3. Em uma Machine hospedada, clique em **Importar agora**. No seu próprio computador, clique em **Substituir por esta exportação** e depois em **Substituir**. A Machine reinicia com a exportação em alguns minutos e Configurações mostra **Importada**.

Exportações antigas ainda podem ser abertas com o código ou a senha originais. A importação substitui o que está nessa Machine, depois de salvar uma cópia. Nada é enviado automaticamente: os envios na fila aguardam você.

Se Configurações não conseguir reiniciar a The Machine no seu computador, ela mostrará os comandos para executar.

Em um computador novo, [instale a The Machine](self-hosted-setup.md) primeiro. Depois, cancele seu plano hospedado se não precisar mais dele: consulte [Cancelar ou excluir](cancel-and-delete.md).
