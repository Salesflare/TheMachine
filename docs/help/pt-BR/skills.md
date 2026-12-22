---
title: Habilidades
area: getting-started
summary: Instruções que sua Machine segue. Crie as suas, importe do Claude ou do ChatGPT ou encontre uma no ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: 664eb2f74e585a9b
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como "responder a perguntas sobre preços". Ela contém apenas instruções: nunca muda o que sua Machine tem permissão para fazer.

## Criar uma habilidade

Em **Aprendizado**, **Habilidades**, toque em **Nova habilidade** ou **Começar de um exemplo**. Preencha **Nome**, **Quando usar** e **Instruções**, depois toque em **Salvar**.

## Quando uma habilidade é usada

Sua Machine associa cada tarefa que prepara à habilidade mais adequada, sem você precisar pedir: uma habilidade com o mesmo nome do quadro, projeto ou título da tarefa, por extenso. As outras habilidades também são consideradas, então uma que se aplique àquele tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também será seguida.

## Executar uma habilidade sozinha

Escolha **Executar quando…** em uma habilidade e diga o que deve iniciar a execução, como "quando um cliente relatar um bug". Você também pode definir uma frequência, como "toda segunda-feira às 9h". **Testar** abre a habilidade em [Rotinas](routines.md) e faz um teste com suas mensagens anteriores. Lá, **Teste na mais recente** aplica a habilidade a uma delas e mostra o resultado. Nada é enviado nem salvo. Também é possível testar uma habilidade desativada.

**Adicionar** salva a habilidade como uma rotina que sempre a segue. As rotinas só leem e preparam rascunhos: se uma habilidade incluir o envio ou a publicação de algo, a rotina para no rascunho para você.

Quando uma rotina é executada sozinha, o rascunho aparece como uma tarefa marcada **Da sua rotina**. Qualquer outro resultado aparece no cartão da rotina. Para interrompê-la, escolha **Pausar** ou **Parar** no menu ⋯ do cartão ou desative a habilidade. Depois de duas falhas, a rotina aguarda a habilidade. Ao ativá-la novamente, essa espera é cancelada. Uma rotina pausada continua pausada.

## Usar uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. A permissão **Ler** é suficiente.

Todas as fontes precisam estar dentro do escopo da conexão, inclusive as mensagens relacionadas que foram lidas durante a preparação, além das mensagens da própria tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você mesmo criou, precisa ter acesso aos dois.

Habilidades desativadas, aguardando aprovação, criadas com base em notas ou baseadas em fontes privadas, ausentes ou não registradas continuam na sua Machine. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois que você as aprova.

## Importar

Toque em **Importar**:

- Toque em **Do Claude** ou **Do ChatGPT** e depois em **Encontrar minhas habilidades**. A busca é feita nessa conta, pelo navegador da sua Machine.
- Ou importe uma habilidade: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Selecione as habilidades que quiser e toque em **Importar selecionadas**. Apenas as instruções são importadas, nunca os scripts.

## Buscar no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma habilidade antes de instalá-la: ela foi criada por outras pessoas, não pela The Machine.

## A partir das suas notas

Quando muitas das suas notas forem sobre um tipo de tarefa, uma tarefa vai sugerir uma habilidade. Primeiro, ela verifica suas habilidades:

- Se uma delas já fizer esse trabalho, **Atualizar <skill>** mostra a habilidade e o que as notas ensinam, com as mudanças destacadas. Só **Atualizar habilidade** altera a habilidade.
- Se uma habilidade for relacionada, mas diferente, a tarefa explica como em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades sugeridas pela sua Machine em Aprendizado > Habilidades passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa e sua Machine vai criá-la ali. Abra **Ler a habilidade** e toque em **Criar habilidade** (ou em **Atualizar habilidade** se você já tiver uma). Nada é instalado antes disso. Se você a descartou em Aprendizado > Habilidades, a tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhar uma habilidade

Compartilhe uma habilidade com um amigo ou colega de equipe. A pessoa pode ler e decidir se quer instalá-la. Se você editar a habilidade depois, as mudanças só chegam até ela se você compartilhar novamente.
