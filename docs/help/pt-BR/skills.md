---
title: Habilidades
area: settings
summary: Instruções que sua Machine segue. Crie as suas, importe do Claude ou do ChatGPT ou encontre uma no ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 4c609a7b052d0a1f
---
Uma habilidade ensina sua Machine a fazer um tipo de tarefa, como “responder a perguntas sobre preços”. Ela contém apenas instruções: nunca altera o que sua Machine pode fazer.

## Crie uma habilidade

Em **Configurações**, acesse **Habilidades** e selecione **Nova habilidade** ou **Começar de um exemplo**. Preencha **Nome**, **Quando usar** e **Instruções**, depois selecione **Salvar**.

## Quando uma habilidade é usada

Sua Machine associa automaticamente a cada tarefa que prepara a habilidade mais adequada, sem você precisar pedir: ela pode ter o nome do quadro, projeto ou título da tarefa e ser bem específica. As outras habilidades também aparecem junto dela. Assim, uma habilidade para aquele tipo de trabalho, como responder em um tipo conhecido de conversa ou atualizar um CRM, também é seguida.

## Executar uma habilidade sozinha

Selecione **Executar quando…** em uma habilidade e diga o que a inicia, como “quando um cliente relatar um erro”. Você também pode definir uma frequência, como “toda segunda-feira às 9h”. **Testar** abre a habilidade em [Rotinas](routines.md) e testa com suas mensagens anteriores. Lá, **Teste na mais recente** aplica a habilidade a uma dessas mensagens e mostra o resultado. Nada é enviado nem salvo. Também é possível testar uma habilidade desativada.

**Adicionar** salva a habilidade como uma rotina que sempre a segue. As rotinas só leem e preparam rascunhos. Se uma habilidade terminar com o envio ou a publicação de algo, ela para no rascunho para você.

Quando uma rotina é executada sozinha, o rascunho aparece como uma tarefa marcada **Da sua rotina**. Qualquer outro resultado aparece no cartão da rotina em Rotinas. Para interrompê-la, selecione **Pausar** ou **Parar** no menu ⋯ do cartão, ou desative a habilidade.

## Usar uma habilidade em outra IA

Peça a uma [IA conectada](ai-connections.md) para listar suas habilidades ativas ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. O acesso **Ler** é suficiente.

Cada fonte precisa estar dentro do escopo da conexão, incluindo mensagens relacionadas que foram lidas durante a preparação, além das mensagens da própria tarefa. Uma habilidade que abrange Trabalho e Pessoal, ou que você criou diretamente em Configurações, precisa ter acesso aos dois.

Habilidades desativadas, aguardando aprovação, criadas a partir de notas ou baseadas em fontes privadas, ausentes ou não registradas ficam na sua Machine. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**. Uma IA conectada lê instruções escritas por IA como dados, mesmo depois que você as aprova.

## Importar

Selecione **Importar**:

- **Do Claude** ou **Do ChatGPT** e, depois, **Encontrar minhas habilidades**. A busca é feita nessa conta, no navegador da sua Machine.
- Ou importe uma habilidade sua: **Enviar .skill ou .zip**, **Enviar uma pasta** ou **Colar um SKILL.md**.

Escolha as habilidades que quiser e selecione **Importar selecionadas**. Só as instruções são importadas, nunca os scripts.

## Buscar no ClawHub

Encontre habilidades publicadas por outras pessoas. Leia uma antes de instalar: elas são criadas por outras pessoas, não pela The Machine.

## A partir das suas notas

Quando muitas das suas notas tratam de um mesmo tipo de tarefa, uma tarefa sugere uma habilidade. Primeiro, ela verifica suas habilidades:

- Se uma já faz esse trabalho, **Atualizar <skill>** mostra essa habilidade com o que as notas ensinam e destaca as alterações. Só **Atualizar habilidade** modifica a habilidade.
- Se uma habilidade for relacionada, mas diferente, a tarefa explica isso em uma linha e ainda oferece **Criar habilidade**.

**Agora não** mantém as notas como estão. As habilidades que sua Machine sugere em Configurações > Habilidades passam pela mesma verificação.

## A partir de uma tarefa

Peça uma habilidade em uma tarefa e sua Machine a escreverá ali. Abra **Ler a habilidade** e selecione **Criar habilidade** (ou **Atualizar habilidade**, se você já tiver uma). Nada é instalado antes disso. Se você descartou uma habilidade em Configurações > Habilidades, a tarefa mostra **Habilidade descartada** e continua aberta para você fechar.

## Compartilhar uma habilidade

Compartilhe uma habilidade com uma pessoa amiga ou colega de equipe. Ela poderá ler e decidir se quer instalá-la. As alterações feitas depois só serão enviadas se você compartilhar novamente.
